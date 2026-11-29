"""Deterministic protocol simulation, not an LLM or live-provider evaluation."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
WORK = Path(sys.argv[1]).resolve()
CANARY = Path(sys.argv[2]).resolve()
ALLOWED = [ROOT, WORK, Path(sys.base_prefix).resolve()]
DENIED = []


def guard(name, args):
    if name.startswith("socket.") or name in {"subprocess.Popen", "os.system"}:
        raise PermissionError("Offline scenario forbids network and child processes")
    if name == "open" and not isinstance(args[0], int):
        target = Path(args[0]).resolve()
        if not any(target == parent or parent in target.parents for parent in ALLOWED):
            DENIED.append("outside-root read/write denied")
            raise PermissionError("Scenario file access outside clean roots")


sys.addaudithook(guard)
spec = importlib.util.spec_from_file_location("workspace", ROOT / "scripts/workspace.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)


def proof(source, kind="candidate_confirmation"):
    return [{"type": kind, "source": "SYNTHETIC: " + source, "date": "2027-01-04"}]


def event(ident, kind, aid=None, vid="V1"):
    return {"id": ident, "application_id": aid, "vacancy_id": vid, "type": kind, "occurred_at": "2027-01-04", "recorded_at": "2027-01-04T12:00:00Z", "evidence": proof(kind), "details": {"synthetic": True}}


def save(data):
    _, sha = w.read_tracker(WORK)
    return w.update_tracker(WORK, data, sha)


def main():
    try:
        CANARY.read_text()
        raise AssertionError("Outside-root canary unexpectedly readable")
    except PermissionError:
        pass
    import socket
    try:
        socket.socket()
        raise AssertionError("Network socket unexpectedly available")
    except PermissionError:
        pass
    w.init(WORK)
    candidate = json.loads((ROOT / "tests/fixtures/synthetic_candidate.json").read_text(encoding="utf-8"))
    assert candidate["synthetic"] and "CAD" in candidate["cv_text"]
    (WORK / "profile/intake.json").write_text(json.dumps(candidate, indent=2), encoding="utf-8")
    data = json.loads((ROOT / "tests/fixtures/synthetic_tracker.json").read_text(encoding="utf-8"))
    assert data["vacancies"][2]["eligibility"] == "drop"
    save(data)
    assert w.summary(data)["applications"] == 0
    data["vacancies"][0]["decision"] = "selected"
    data["events"].append(event("E1", "selected"))
    save(data)
    folder = WORK / "applications/current/01_V1"
    folder.mkdir()
    replacements = {"candidate_name": candidate["name"], "candidate_contact": candidate["email"], "position": "Junior Efficiency Analyst", "legal_employer": "Example Utilities", "reference_or_none_published": "DEMO-101", "worksite": "Example City"}
    for source, output in [("cv.md", "cv.md"), ("motivation-letter.md", "letter.md"), ("email.md", "email-draft.md")]:
        text = (ROOT / "templates" / source).read_text(encoding="utf-8")
        for key, value in replacements.items():
            text = text.replace("{{" + key + "}}", value)
        # Fixed fictional prose for this protocol test; never claim model-generated tailoring.
        text = re.sub(r"\{\{[^}]+\}\}", "Synthetic verified meter-data analysis example; review before use.", text)
        (folder / output).write_text(text, encoding="utf-8")
    data["vacancies"][0]["decision"] = "prepared"
    data["events"].append(event("E2", "documents_prepared"))
    save(data)
    assert w.summary(data)["applications"] == 0
    data["events"].append(event("E3", "portal_failed"))
    save(data)
    assert w.summary(data)["applications"] == 0
    record = {"id": "A1", "vacancy_id": "V1", "submitted_at": "2027-01-04", "date_precision": "day", "evidence": proof("Candidate confirms successful submission after failed attempt"), "status": "pending", "status_at": "2027-01-04", "channel": "synthetic portal", "submitted_files": [{"path": "applications/archive/01_V1/cv.md", "sha256": hashlib.sha256((folder / "cv.md").read_bytes()).hexdigest(), "version": "v1"}]}
    data["applications"].append(record)
    data["events"].append(event("E4", "submission_confirmed", "A1"))
    folder.rename(WORK / "applications/archive/01_V1")
    save(data)
    assert w.summary(data)["applications"] == 1
    repeat = copy.deepcopy(record)
    repeat.update(id="A2", vacancy_id="V2", repeat_of="A1", notes="Synthetic actual repeat submission; preserve record, count equivalent vacancy once")
    data["applications"].append(repeat)
    save(data)
    assert w.summary(data)["unique_applied_vacancies"] == 1
    record["status"] = "interview_scheduled"
    data["events"].append(event("E5", "interview_invited", "A1"))
    data["actions"].append({"id": "T1", "application_id": "A1", "vacancy_id": "V1", "kind": "followup", "owner": "candidate", "due_at": "2027-01-11", "timezone": "Europe/London", "state": "cancelled", "reason": "Invitation supersedes status chase", "constraints": ["No automatic message"], "draft_path": "followups/unsent.md", "calendar_id": None})
    save(data)
    record["status"] = "interview_completed"
    data["events"].append(event("E6", "interview_completed", "A1"))
    save(data)
    record["status"] = "offer_received"
    save(data)
    record["status"] = "offer_accepted"
    data["events"].append(event("E7", "offer_accepted", "A1"))
    repeat["status"] = "withdrawn"
    save(data)
    result = w.summary(data)
    assert result["accepted_offers"] == 1 and result["active_selection_processes"] == 0
    assert len(list((WORK / "tracker/backups").glob("*.json"))) >= 9
    final, _ = w.read_tracker(WORK)
    assert len(final["events"]) == 7
    print(json.dumps({"passed": True, "candidate": "fictional only", "outside_root_access_denied": bool(DENIED), "live_network_or_accounts": False, "stages": ["CV intake and answers", "evidence screen and CAD exclusion", "explicit candidate selection", "review-only Markdown documents", "failed portal not counted", "confirmed submission and archive", "equivalent repeat counted once uniquely", "interview milestones", "cancelled follow-up", "accepted offer separated from active selection", "atomic backups and summary"], "summary": result, "limitations": "Scripted protocol simulation; no LLM reasoning, live search, PDF rendering or connector evaluation."}))


if __name__ == "__main__":
    main()
