"""Private job-search tracker and local dashboard. Python 3.10+ standard library."""
from __future__ import annotations
import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import date, datetime, timezone
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import secrets
import sys
import tempfile
from urllib.parse import parse_qs, quote, urlsplit
import uuid
import webbrowser

SCHEMA_VERSION = "1.1"
MAX_BYTES = 8 * 1024 * 1024
STATUSES = {"pending", "preliminary_positive", "interview_invited", "interview_scheduled", "interview_completed", "offer_received", "offer_accepted", "rejected", "withdrawn", "closed_other"}
ACTIVE_POSITIVE = {"preliminary_positive", "interview_invited", "interview_scheduled", "interview_completed", "offer_received"}
EVIDENCE_TYPES = {"document", "candidate_confirmation", "employer_email", "sent_email", "portal", "calendar", "interview_notes", "signed_document"}
REPO = Path(__file__).resolve().parents[1]


def now():
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def initial():
    return {"schema_version": SCHEMA_VERSION, "updated_at": None, "vacancies": [], "applications": [], "events": [], "actions": []}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def fields(value, required, optional=(), label="record"):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    missing = set(required) - value.keys()
    extra = value.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f"{label}: missing {sorted(missing)}, unknown {sorted(extra)}")


def string(value, label, nullable=False):
    if nullable and value is None:
        return
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a nonempty string")


def iso(value, label, nullable=False, timestamp=False):
    if nullable and value is None:
        return
    string(value, label)
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) and not timestamp:
            date.fromisoformat(value)
        else:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", value):
                raise ValueError("timezone required")
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            if parsed.utcoffset() is None:
                raise ValueError("timezone required")
    except ValueError as exc:
        raise ValueError(f"Invalid ISO date/time in {label}") from exc


def choice(value, choices, label):
    if not isinstance(value, str) or value not in choices:
        raise ValueError(f"Invalid {label}: {value}")


def number(value, label):
    if value is None:
        return
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f"{label} must be a finite nonnegative number")


def relative(value, label, nullable=False):
    if nullable and value is None:
        return
    string(value, label)
    if "\\" in value or ":" in value or PurePosixPath(value).is_absolute() or any(x in {"..", ".", ""} for x in value.split("/")):
        raise ValueError(f"{label} must be a portable workspace-relative path")


def evidence(items, label, required=True):
    if not isinstance(items, list) or (required and not items):
        raise ValueError(f"{label} must contain evidence")
    for item in items:
        fields(item, ["type", "source", "date"], ["note"], label)
        choice(item["type"], EVIDENCE_TYPES, label + ".type")
        string(item["source"], label + ".source")
        iso(item["date"], label + ".date", nullable=True)
        if "note" in item:
            string(item["note"], label + ".note")


def files(items, label):
    if not isinstance(items, list):
        raise ValueError(f"{label} must be a list")
    for item in items:
        fields(item, ["path", "sha256", "version"], label=label)
        relative(item["path"], label + ".path")
        string(item["version"], label + ".version", nullable=True)
        if item["sha256"] is not None and (not isinstance(item["sha256"], str) or not re.fullmatch("[a-f0-9]{64}", item["sha256"])):
            raise ValueError(f"Invalid {label}.sha256")


def pay(value, label):
    if value is None:
        return
    fields(value, ["minimum", "maximum", "currency", "basis", "source"], label=label)
    number(value["minimum"], label + ".minimum")
    number(value["maximum"], label + ".maximum")
    if value["minimum"] is not None and value["maximum"] is not None and value["minimum"] > value["maximum"]:
        raise ValueError(f"Reversed pay range in {label}")
    if not isinstance(value["currency"], str) or not re.fullmatch("[A-Z]{3}", value["currency"]):
        raise ValueError(f"{label}.currency needs a three-letter code")
    choice(value["basis"], {"published", "estimated", "candidate_entered", "employer_offer"}, label + ".basis")
    string(value["source"], label + ".source")


def canonical_vacancies(vacancies):
    """Resolve explicit, undirected, transitive equivalence; never guess from titles."""
    parent = {v["id"]: v["id"] for v in vacancies}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for v in vacancies:
        for other in v["equivalent_ids"]:
            if other not in parent:
                raise ValueError(f"Unknown equivalent vacancy ID: {other}")
            a, b = find(v["id"]), find(other)
            parent[max(a, b)] = min(a, b)
    return {x: find(x) for x in parent}


def validate(data):
    fields(data, ["schema_version", "updated_at", "vacancies", "applications", "events", "actions"], label="tracker")
    if data["schema_version"] != SCHEMA_VERSION:
        raise ValueError("Schema 1.1 required; normalise legacy records using docs/TRACKER_SCHEMA.md. No automatic migration.")
    iso(data["updated_at"], "updated_at", nullable=True, timestamp=True)
    for name in ["vacancies", "applications", "events", "actions"]:
        if not isinstance(data[name], list):
            raise ValueError(f"{name} must be a list")
        ids = []
        for r in data[name]:
            if not isinstance(r, dict):
                raise ValueError(f"{name} entries must be objects")
            string(r.get("id"), name + ".id")
            ids.append(r["id"])
        if len(set(ids)) != len(ids):
            raise ValueError(f"Duplicate IDs in {name}")
    for v in data["vacancies"]:
        fields(v, ["id", "employer", "title", "reference", "worksite", "url", "equivalent_ids", "checked_at", "requirements", "eligibility", "decision"], ["working_model", "contract", "weekly_hours", "travel", "salary", "prepared_files", "notes"], "vacancy")
        for key in ["employer", "title", "worksite"]:
            string(v[key], "vacancy." + key)
        string(v["reference"], "vacancy.reference", nullable=True)
        string(v["url"], "vacancy.url")
        url = urlsplit(v["url"])
        if url.scheme not in {"https", "http"} or not url.netloc or url.username or url.password:
            raise ValueError("Vacancy URL must be HTTP(S) without credentials")
        iso(v["checked_at"], "vacancy.checked_at", nullable=True)
        if not isinstance(v["equivalent_ids"], list) or any(not isinstance(x, str) or not x.strip() for x in v["equivalent_ids"]) or len(set(v["equivalent_ids"])) != len(v["equivalent_ids"]):
            raise ValueError("equivalent_ids must be a unique list of vacancy IDs")
        if not isinstance(v["requirements"], list):
            raise ValueError("requirements must be a list")
        for r in v["requirements"]:
            fields(r, ["text", "level", "evidence"], label="requirement")
            string(r["text"], "requirement.text")
            choice(r["level"], {"mandatory", "desirable"}, "requirement.level")
            evidence(r["evidence"], "requirement.evidence", required=False)
        choice(v["eligibility"], {"unreviewed", "recommend", "clarify", "drop"}, "eligibility")
        choice(v["decision"], {"shown", "selected", "prepared", "skipped", "unavailable"}, "decision")
        if v["eligibility"] == "recommend" and (v["checked_at"] is None or not any(r["level"] == "mandatory" for r in v["requirements"]) or any(r["level"] == "mandatory" and not r["evidence"] for r in v["requirements"])):
            raise ValueError("Recommendation needs a check date and evidence for mandatory requirements")
        for key in ["working_model", "contract", "travel", "notes"]:
            if key in v:
                string(v[key], "vacancy." + key, nullable=True)
        if "weekly_hours" in v:
            number(v["weekly_hours"], "weekly_hours")
            if v["weekly_hours"] is not None and not 0 < v["weekly_hours"] <= 168:
                raise ValueError("weekly_hours outside 0–168")
        if "salary" in v:
            pay(v["salary"], "vacancy.salary")
        if "prepared_files" in v:
            files(v["prepared_files"], "prepared_files")
    canonical = canonical_vacancies(data["vacancies"])
    apps = {a["id"]: a for a in data["applications"]}
    for a in data["applications"]:
        fields(a, ["id", "vacancy_id", "submitted_at", "date_precision", "evidence", "status", "status_at", "channel", "submitted_files"], ["submitted_location", "salary", "contact", "employer_deadline", "notes", "repeat_of"], "application")
        if not isinstance(a["vacancy_id"], str) or a["vacancy_id"] not in canonical:
            raise ValueError("Unknown application vacancy_id")
        choice(a["status"], STATUSES, "status")
        choice(a["date_precision"], {"day", "timestamp", "unknown"}, "date_precision")
        if a["date_precision"] == "unknown":
            if a["submitted_at"] is not None:
                raise ValueError("Unknown submission date must be null")
        else:
            iso(a["submitted_at"], "submitted_at", timestamp=a["date_precision"] == "timestamp")
            if a["date_precision"] == "day" and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a["submitted_at"]):
                raise ValueError("day precision requires YYYY-MM-DD")
        iso(a["status_at"], "status_at")
        evidence(a["evidence"], "application.evidence")
        string(a["channel"], "application.channel")
        files(a["submitted_files"], "submitted_files")
        for key in ["submitted_location", "contact", "notes"]:
            if key in a:
                string(a[key], "application." + key, nullable=True)
        if "salary" in a:
            pay(a["salary"], "application.salary")
        if "employer_deadline" in a:
            iso(a["employer_deadline"], "employer_deadline", nullable=True)
        if "repeat_of" in a:
            string(a["repeat_of"], "application.repeat_of")
            original = apps.get(a["repeat_of"])
            if original is None or original is a or "repeat_of" in original or not isinstance(original.get("vacancy_id"), str) or original["vacancy_id"] not in canonical or canonical[original["vacancy_id"]] != canonical[a["vacancy_id"]]:
                raise ValueError("repeat_of must reference the original application for the same equivalent vacancy")
            string(a.get("notes"), "Repeated submission needs notes explaining the actual repeat")
    originals = set()
    for a in data["applications"]:
        if "repeat_of" not in a:
            key = canonical[a["vacancy_id"]]
            if key in originals:
                raise ValueError("Possible duplicate application: reconcile or explicitly record repeat_of and notes")
            originals.add(key)
    for name in ["events", "actions"]:
        for item in data[name]:
            if name == "events":
                fields(item, ["id", "application_id", "vacancy_id", "type", "occurred_at", "recorded_at", "evidence", "details"], label="event")
                string(item["type"], "event.type")
                iso(item["occurred_at"], "occurred_at", nullable=True)
                iso(item["recorded_at"], "recorded_at", timestamp=True)
                evidence(item["evidence"], "event.evidence")
                milestone_types = {"offer_accepted": {"candidate_confirmation", "sent_email", "signed_document"},
                                   "interview_completed": {"candidate_confirmation", "interview_notes"}}
                if item["type"] in milestone_types:
                    if item["application_id"] is None or not any(e["type"] in milestone_types[item["type"]] for e in item["evidence"]):
                        raise ValueError("Acceptance/attendance event needs its application and specific milestone evidence")
                if not isinstance(item["details"], dict):
                    raise ValueError("event.details must be an object")
                try:
                    json.dumps(item["details"], allow_nan=False)
                except (ValueError, TypeError) as exc:
                    raise ValueError("event.details must be finite JSON") from exc
            else:
                fields(item, ["id", "application_id", "vacancy_id", "kind", "owner", "due_at", "timezone", "state", "reason", "constraints", "draft_path", "calendar_id"], label="action")
                for key in ["kind", "owner", "reason"]:
                    string(item[key], "action." + key)
                iso(item["due_at"], "due_at", nullable=True)
                string(item["timezone"], "timezone", nullable=True)
                if item["due_at"] is not None and item["timezone"] is None:
                    raise ValueError("Dated actions need an explicit timezone")
                choice(item["state"], {"pending", "hold", "done", "cancelled", "superseded"}, "action.state")
                if not isinstance(item["constraints"], list) or any(not isinstance(x, str) or not x.strip() for x in item["constraints"]):
                    raise ValueError("constraints must be a list of nonempty strings")
                relative(item["draft_path"], "draft_path", nullable=True)
                string(item["calendar_id"], "calendar_id", nullable=True)
            aid, vid = item["application_id"], item["vacancy_id"]
            if aid is None and vid is None:
                raise ValueError(f"Orphan {name} record")
            if aid is not None and (not isinstance(aid, str) or aid not in apps):
                raise ValueError(f"Unknown application link in {name}")
            if vid is not None and (not isinstance(vid, str) or vid not in canonical):
                raise ValueError(f"Unknown vacancy link in {name}")
            if aid is not None and vid is not None and canonical[apps[aid]["vacancy_id"]] != canonical[vid]:
                raise ValueError(f"Inconsistent application/vacancy links in {name}")
    for a in data["applications"]:
        if a["status"] in {"offer_accepted", "interview_completed"} and not any(e["application_id"] == a["id"] and e["type"] == a["status"] for e in data["events"]):
            raise ValueError("Acceptance/attendance status needs its own milestone event; submission evidence is insufficient")
    return data


def summary(data):
    validate(data)
    canonical = canonical_vacancies(data["vacancies"])
    apps = data["applications"]
    counts = Counter(a["status"] for a in apps)
    return {"applications": len(apps), "unique_applied_vacancies": len({canonical[a["vacancy_id"]] for a in apps}),
            "by_current_status": dict(sorted(counts.items())),
            "active_selection_processes": sum(counts[s] for s in ACTIVE_POSITIVE | {"pending"}),
            "active_positive_processes": sum(counts[s] for s in ACTIVE_POSITIVE),
            "accepted_offers": counts["offer_accepted"], "pending": counts["pending"], "rejected": counts["rejected"],
            "other_closed": counts["withdrawn"] + counts["closed_other"],
            "unknown_submission_dates": sum(a["submitted_at"] is None for a in apps), "researched_vacancies": len(data["vacancies"])}


def attention(data, as_of, days):
    """List saved actions by their recorded local calendar day."""
    vacancies = {item["id"]: item for item in data["vacancies"]}
    applications = {item["id"]: item for item in data["applications"]}
    groups = {key: [] for key in ("overdue", "today", "upcoming", "undated", "on_hold")}
    first_day = as_of.toordinal()
    for action in sorted(data["actions"], key=lambda item: (item["due_at"] is None, item["due_at"] or "", item["id"])):
        if action["state"] not in {"pending", "hold"}:
            continue
        due_at = action["due_at"]
        if action["state"] == "hold":
            group = "on_hold"
        elif due_at is None:
            group = "undated"
        else:
            due_day = date.fromisoformat(due_at[:10]).toordinal()
            if due_day < first_day:
                group = "overdue"
            elif due_day == first_day:
                group = "today"
            elif due_day < first_day + days:
                group = "upcoming"
            else:
                continue
        application = applications.get(action["application_id"])
        vacancy_id = application["vacancy_id"] if application else action["vacancy_id"]
        vacancy = vacancies[vacancy_id]
        groups[group].append({
            "id": action["id"], "vacancy_id": vacancy_id, "application_id": action["application_id"],
            "employer": vacancy["employer"], "title": vacancy["title"], "reference": vacancy["reference"],
            "application_status": application["status"] if application else None,
            "kind": action["kind"], "due_at": due_at, "timezone": action["timezone"],
            "owner": action["owner"], "reason": action["reason"], "draft_path": action["draft_path"],
        })
    return {"as_of": as_of.isoformat(), "days": days, **groups}


def format_attention(report):
    lines = [f"Job search actions as of {report['as_of']} (next {report['days']} days, including today)"]
    for key, heading in [("overdue", "Overdue"), ("today", "Today"), ("upcoming", "Coming up"),
                         ("undated", "No date yet"), ("on_hold", "On hold")]:
        if not report[key]:
            continue
        lines += ["", heading]
        for item in report[key]:
            due = item["due_at"] or "No date yet"
            if item["due_at"] and item["timezone"]:
                due += f" ({item['timezone']})"
            role = f"{item['employer']} / {item['title']}"
            if item["reference"]:
                role += f" [{item['reference']}]"
            kind = item["kind"].replace("_", " ")
            lines.append(f"- {due} | {role} | {kind} ({item['owner']})")
            lines.append(f"  {item['reason']}")
            if item["draft_path"]:
                lines.append(f"  Draft: {item['draft_path']}")
    if len(lines) == 1:
        lines.append("No saved actions in this view.")
    return "\n".join(lines)


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def loads(raw):
    if len(raw) > MAX_BYTES:
        raise ValueError("Tracker exceeds 8 MiB limit")
    def invalid(value):
        raise ValueError(f"Nonfinite JSON value: {value}")
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=_pairs, parse_constant=invalid)


def serialise(data):
    return (json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2) + "\n").encode("utf-8")


def private_root(root):
    root = Path(root).expanduser().resolve()
    if root == REPO or REPO in root.parents:
        raise ValueError("Private workspace must be outside the public kit repository")
    return root


def safe_child(root, relative_path):
    target = root
    for part in PurePosixPath(relative_path).parts:
        target = target / part
        if target.is_symlink() or (target.exists() and getattr(target.lstat(), "st_file_attributes", 0) & 0x400):
            raise ValueError("Workspace paths must not traverse symlinks or Windows reparse points")
    return target


def paths(root):
    root = private_root(root)
    folder = root / "tracker"
    for name in ["tracker/backups", "tracker/tracker.json"]:
        safe_child(root, name)
    if (folder / "tracker.json").exists() and (folder / "tracker.json").stat().st_nlink > 1:
        raise ValueError("Tracker must not be hard-linked")
    return folder, folder / "tracker.json", folder / "backups"


@contextmanager
def locked(folder):
    lock = folder / ".tracker.lock"
    fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        os.write(fd, f"pid={os.getpid()}\n".encode())
        os.close(fd)
        fd = None
        yield
    finally:
        if fd is not None:
            os.close(fd)
        lock.unlink()


def write_exclusive(path, raw):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    except BaseException:
        path.unlink(missing_ok=True)
        raise


def atomic_replace(path, raw):
    fd, name = tempfile.mkstemp(prefix=".tracker-", suffix=".tmp", dir=path.parent)
    temp = Path(name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp, path)
        if hasattr(os, "O_DIRECTORY"):
            try:
                dfd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(dfd)
                finally:
                    os.close(dfd)
            except OSError:
                pass
    finally:
        temp.unlink(missing_ok=True)


def init(root):
    root = private_root(root)
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    folder, tracker, backups = paths(root)
    for name in ["profile", "source-documents", "research", "applications/current", "applications/archive", "interviews", "followups", "tracker/backups"]:
        target = safe_child(root, name)
        target.mkdir(parents=True, exist_ok=True, mode=0o700)
    created = []
    with locked(folder):
        ignore = safe_child(root, ".gitignore")
        rules = b"*\n!.gitignore\n"
        existing = ignore.read_bytes() if ignore.exists() else b""
        if not ignore.exists():
            write_exclusive(ignore, rules)
            created.append(".gitignore")
        elif not existing.endswith(rules):
            # Preserve user rules, then place the private deny-all rules last.
            atomic_replace(ignore, existing + b"\n# Private job-search workspace: exclude candidate files.\n" + rules)
        if tracker.exists():
            validate(loads(tracker.read_bytes()))
        else:
            atomic_replace(tracker, serialise(initial()))
            created.append("tracker/tracker.json")
        for path, raw in [(root / "profile/preferences.json", serialise({"candidate_confirmed": False, "timezone": None, "language": None, "preferences": {}, "evidence_register": [], "open_questions": []}))]:
            if path.is_symlink():
                raise ValueError("Initialisation files must not be symlinks")
            if not path.exists():
                write_exclusive(path, raw)
                created.append(path.relative_to(root).as_posix())
    return {"created": created, "existing_candidate_files_preserved": True, "private_ignore_rules_enforced": True,
            "git_note": "Ignore rules do not remove already tracked files; review git ls-files if this workspace was previously committed."}


def read_tracker(root):
    _, tracker, _ = paths(root)
    raw = tracker.read_bytes()
    return validate(loads(raw)), digest(raw)


def dashboard_snapshot(data, sha, as_of):
    """Build the dashboard from confirmed applications and their saved events."""
    vacancies = {v["id"]: v for v in data["vacancies"]}
    followups = {}
    for event in data["events"]:
        if (event["type"] in {"followup_sent", "follow_up_sent"}
                and event["application_id"] is not None
                and any(item["type"] in {"sent_email", "candidate_confirmation"} for item in event["evidence"])):
            followups.setdefault(event["application_id"], []).append(event)
    rows = []
    for app in data["applications"]:
        vacancy = vacancies[app["vacancy_id"]]
        sent = followups.get(app["id"], [])
        dates = [event["occurred_at"] for event in sent if event["occurred_at"]]
        rows.append({
            "id": app["id"], "employer": vacancy["employer"], "title": vacancy["title"],
            "worksite": app.get("submitted_location") or vacancy["worksite"],
            "url": vacancy["url"], "reference": vacancy["reference"],
            "submitted_at": app["submitted_at"], "status": app["status"], "status_at": app["status_at"],
            "followups_sent": len(sent), "last_followup_at": max(dates, default=None),
            "submitted_files": [item["path"] for item in app["submitted_files"]],
        })
    rows.sort(key=lambda row: (row["submitted_at"] or "", row["id"]), reverse=True)
    return {
        "revision": sha, "updated_at": data["updated_at"], "as_of": as_of.isoformat(),
        "summary": summary(data), "applications": rows, "attention": attention(data, as_of, 7),
    }


def dashboard_server(root, port=0):
    """Serve dashboard assets, a read-only tracker view and recorded submitted files."""
    root = private_root(root)
    read_tracker(root)
    token = secrets.token_urlsafe(24)
    prefix = "/" + token + "/"
    assets = {
        prefix: ("index.html", "text/html; charset=utf-8"),
        prefix + "styles.css": ("styles.css", "text/css; charset=utf-8"),
        prefix + "dashboard.js": ("dashboard.js", "text/javascript; charset=utf-8"),
    }
    asset_root = REPO / "dashboard"
    content = {route: (asset_root.joinpath(name).read_bytes(), mime) for route, (name, mime) in assets.items()}

    class DashboardHandler(BaseHTTPRequestHandler):
        def log_message(self, _format, *args):
            # The private URL need not appear in an access log.
            pass

        def respond(self, status, body=b"", mime="text/plain; charset=utf-8", etag=None, filename=None):
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy",
                             "default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
                             "connect-src 'self'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'")
            if etag:
                self.send_header("ETag", etag)
            if filename:
                self.send_header("Content-Disposition", "attachment; filename*=UTF-8''" + quote(filename, safe=""))
            self.end_headers()
            if body:
                self.wfile.write(body)

        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}":
                self.respond(403, b"Local access only")
                return
            request = urlsplit(self.path)
            route = request.path
            if route in content:
                body, mime = content[route]
                self.respond(200, body, mime)
            elif route == prefix + "api":
                try:
                    data, sha = read_tracker(root)
                    as_of = date.today()
                    etag = '"' + sha + "-" + as_of.isoformat() + '"'
                    if self.headers.get("If-None-Match") == etag:
                        self.respond(304, etag=etag)
                        return
                    body = serialise(dashboard_snapshot(data, sha, as_of))
                    self.respond(200, body, "application/json; charset=utf-8", etag=etag)
                except (OSError, ValueError, TypeError, RecursionError):
                    self.respond(503, b"Tracker unavailable")
            elif route == prefix + "file":
                self.download_file(parse_qs(request.query))
            else:
                self.respond(404, b"Not found")

        def download_file(self, query):
            app_id = query.get("application", [])
            file_path = query.get("path", [])
            if len(app_id) != 1 or len(file_path) != 1:
                self.respond(404, b"Not found")
                return
            try:
                data, _ = read_tracker(root)
                record = next((app for app in data["applications"] if app["id"] == app_id[0]), None)
                if record is None:
                    self.respond(404, b"Not found")
                    return
                recorded = next((item for item in record["submitted_files"] if item["path"] == file_path[0]), None)
                if recorded is None:
                    self.respond(404, b"Not found")
                    return
                target = safe_child(root, recorded["path"])
                if not target.is_file() or target.stat().st_nlink > 1:
                    self.respond(404, b"Not found")
                    return
                raw = target.read_bytes()
                if recorded["sha256"] and digest(raw) != recorded["sha256"]:
                    self.respond(409, b"The recorded file version has changed")
                    return
                self.respond(200, raw, "application/octet-stream", filename=target.name)
            except (OSError, ValueError, TypeError, RecursionError):
                self.respond(404, b"Not found")

    server = ThreadingHTTPServer(("127.0.0.1", port), DashboardHandler)
    return server, f"http://127.0.0.1:{server.server_port}{prefix}"


def open_dashboard(root, port, open_browser, language=None):
    server, url = dashboard_server(root, port)
    if language:
        url += "?lang=" + language
    with server:
        print(f"Dashboard: {url}", flush=True)
        print("Keep this terminal open for live updates. Press Ctrl+C to stop.", flush=True)
        if open_browser:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def update_tracker(root, replacement, expected_sha256):
    """Compare-and-swap under a cooperative lock; backup must succeed first."""
    validate(replacement)
    if not isinstance(expected_sha256, str) or not re.fullmatch("[a-f0-9]{64}", expected_sha256):
        raise ValueError("SHA256 of the current tracker is required")
    folder, tracker, backups = paths(root)
    with locked(folder):
        old = tracker.read_bytes()
        validate(loads(old))
        if digest(old) != expected_sha256:
            raise ValueError("Stale tracker SHA256: reread and reconcile")
        replacement = json.loads(json.dumps(replacement, allow_nan=False))
        replacement["updated_at"] = now()
        raw = serialise(replacement)
        validate(loads(raw))
        backup = backups / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + "-" + uuid.uuid4().hex + ".json")
        write_exclusive(backup, old)
        if digest(tracker.read_bytes()) != expected_sha256:
            raise ValueError("Tracker changed outside cooperative lock; aborted")
        atomic_replace(tracker, raw)
    return {"sha256": digest(raw), "backup": backup.relative_to(Path(root).expanduser().resolve()).as_posix(), "summary": summary(replacement)}


def restore_tracker(root, replacement, expected_sha256):
    """Explicit recovery: validate the backup, not a corrupt/missing current file."""
    validate(replacement)
    if expected_sha256 != "missing" and (not isinstance(expected_sha256, str) or not re.fullmatch("[a-f0-9]{64}", expected_sha256)):
        raise ValueError("Recovery requires the current raw SHA256, or 'missing'")
    folder, tracker, backups = paths(root)
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    backups.mkdir(exist_ok=True, mode=0o700)
    with locked(folder):
        old = tracker.read_bytes() if tracker.exists() else None
        actual = "missing" if old is None else digest(old)
        if actual != expected_sha256:
            raise ValueError("Stale tracker SHA256: recovery aborted")
        replacement = json.loads(json.dumps(replacement, allow_nan=False))
        replacement["updated_at"] = now()
        raw = serialise(replacement)
        validate(loads(raw))
        backup = None
        if old is not None:
            backup = backups / (datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + "-" + uuid.uuid4().hex + "-pre-restore.json")
            write_exclusive(backup, old)
        current = digest(tracker.read_bytes()) if tracker.exists() else "missing"
        if current != expected_sha256:
            raise ValueError("Tracker changed outside cooperative lock; recovery aborted")
        atomic_replace(tracker, raw)
    return {"sha256": digest(raw), "backup": backup.relative_to(private_root(root)).as_posix() if backup else None, "summary": summary(replacement)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["init", "validate", "summary", "next", "update", "restore", "dashboard"])
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--input", type=Path)
    parser.add_argument("--expected-sha256")
    parser.add_argument("--as-of", help="Local date for next, YYYY-MM-DD (default: today)")
    parser.add_argument("--days", type=int, help="Look-ahead days for next, including today (default: 7)")
    parser.add_argument("--json", action="store_true", help="Show the next report as JSON")
    parser.add_argument("--port", type=int, help="Local dashboard port (default: automatic)")
    parser.add_argument("--no-browser", action="store_true", help="Print the dashboard URL without launching a browser")
    parser.add_argument("--language", choices=["en", "de", "ar"], help="Initial dashboard language")
    a = parser.parse_args()
    try:
        if a.command != "next" and (a.as_of is not None or a.days is not None or a.json):
            raise ValueError("--as-of, --days and --json apply only to next")
        if a.command != "dashboard" and (a.port is not None or a.no_browser or a.language is not None):
            raise ValueError("--port, --no-browser and --language apply only to dashboard")
        if a.command == "dashboard":
            port = a.port if a.port is not None else 0
            if not 0 <= port <= 65535:
                raise ValueError("--port must be between 0 and 65535")
            open_dashboard(a.root, port, not a.no_browser, a.language)
            return 0
        if a.command == "next":
            days = a.days if a.days is not None else 7
            if days < 1:
                raise ValueError("--days needs a positive number")
            if a.as_of is not None and not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", a.as_of):
                raise ValueError("--as-of needs a date in YYYY-MM-DD format")
            as_of = date.fromisoformat(a.as_of) if a.as_of else date.today()
            data, _ = read_tracker(a.root)
            report = attention(data, as_of, days)
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8")
            print(json.dumps(report, ensure_ascii=False, indent=2) if a.json else format_attention(report))
            return 0
        if a.command == "init":
            result = init(a.root)
        elif a.command in {"update", "restore"}:
            if a.input is None or not a.expected_sha256:
                raise ValueError("update/restore requires --input and --expected-sha256 (restore also accepts 'missing')")
            operation = restore_tracker if a.command == "restore" else update_tracker
            result = operation(a.root, loads(a.input.read_bytes()), a.expected_sha256)
        else:
            data, sha = read_tracker(a.root)
            result = {"valid": True, "sha256": sha} if a.command == "validate" else dict(summary(data), sha256=sha)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
