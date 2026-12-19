import copy
from datetime import date
from http.client import HTTPConnection
import importlib.util
import json
from pathlib import Path
import tempfile
from threading import Thread
import unittest
from unittest.mock import patch
from urllib.parse import urlencode, urlsplit

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("workspace", ROOT / "scripts/workspace.py")
w = importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)


def fixture():
    return json.loads((ROOT / "tests/fixtures/synthetic_tracker.json").read_text(encoding="utf-8"))


def proof(kind="candidate_confirmation"):
    return [{"type": kind, "source": "Synthetic candidate statement; not real application evidence", "date": "2027-01-04"}]


def application(ident="A1", vid="V1", status="pending", repeat_of=None):
    result = {"id": ident, "vacancy_id": vid, "submitted_at": "2027-01-04", "date_precision": "day", "evidence": proof(), "status": status, "status_at": "2027-01-04", "channel": "synthetic portal", "submitted_files": []}
    if repeat_of is not None:
        result.update(repeat_of=repeat_of, notes="Synthetic candidate explicitly confirms a second successful submission")
    return result


def event(ident="E1", aid="A1", vid=None, kind="submission_confirmed"):
    return {"id": ident, "application_id": aid, "vacancy_id": vid, "type": kind, "occurred_at": "2027-01-04", "recorded_at": "2027-01-04T12:00:00Z", "evidence": proof(), "details": {}}


def action(aid="A1", vid=None):
    return {"id": "T1", "application_id": aid, "vacancy_id": vid, "kind": "inbox_review", "owner": "candidate", "due_at": "2027-01-11", "timezone": "Europe/London", "state": "pending", "reason": "Review, not permission to send", "constraints": ["Respect employer deadline"], "draft_path": None, "calendar_id": None}


class SchemaTests(unittest.TestCase):
    def test_empty_tracker(self):
        self.assertEqual(w.summary(w.initial())["applications"], 0)

    def test_attention_groups_local_dates_and_excludes_closed_actions(self):
        data = fixture()
        data["applications"] = [application()]
        base = action()
        data["actions"] = [
            dict(base, id="past", due_at="2027-01-03T22:00:00-05:00"),
            dict(base, id="today", due_at="2027-01-04T00:10:00+02:00", timezone="Europe/Athens"),
            dict(base, id="last_day", due_at="2027-01-10", draft_path="followups/draft.md"),
            dict(base, id="too_far", due_at="2027-01-11"),
            dict(base, id="someday", due_at=None, timezone=None),
            dict(base, id="held", state="hold"),
            dict(base, id="done", state="done", due_at="2027-01-04"),
            dict(base, id="cancelled", state="cancelled", due_at="2027-01-04"),
            dict(base, id="superseded", state="superseded", due_at="2027-01-04"),
        ]
        report = w.attention(w.validate(data), date(2027, 1, 4), 7)
        expected = {"overdue": ["past"], "today": ["today"], "upcoming": ["last_day"],
                    "undated": ["someday"], "on_hold": ["held"]}
        for group, ids in expected.items():
            self.assertEqual([item["id"] for item in report[group]], ids)
        self.assertEqual(report["today"][0]["application_status"], "pending")
        self.assertEqual(report["today"][0]["employer"], "Example Utilities")
        self.assertEqual(report["upcoming"][0]["draft_path"], "followups/draft.md")

    def test_research_and_prepared_not_applications(self):
        data = fixture()
        data["vacancies"][0]["decision"] = "prepared"
        self.assertEqual(w.summary(data)["applications"], 0)

    def test_equivalence_is_transitive_and_bidirectional(self):
        data = fixture()
        data["vacancies"][1]["equivalent_ids"] = ["V3"]
        data["applications"] = [application(), application("A2", "V3", repeat_of="A1")]
        self.assertEqual(w.summary(data)["unique_applied_vacancies"], 1)
        data["vacancies"].reverse()
        self.assertEqual(w.summary(data)["unique_applied_vacancies"], 1)

    def test_equivalence_cycle(self):
        data = fixture()
        data["vacancies"][1]["equivalent_ids"] = ["V1"]
        self.assertEqual(w.canonical_vacancies(data["vacancies"])["V2"], "V1")

    def test_repeated_submissions_retained(self):
        data = fixture()
        data["applications"] = [application(), application("A2", "V2", repeat_of="A1")]
        self.assertEqual(w.summary(data)["applications"], 2)
        self.assertEqual(w.summary(data)["unique_applied_vacancies"], 1)

    def test_accepted_offers_not_active(self):
        data = fixture()
        data["applications"] = [application(status="offer_accepted"), application("A2", "V3", "interview_scheduled")]
        data["events"] = [event(kind="offer_accepted")]
        result = w.summary(data)
        self.assertEqual(result["accepted_offers"], 1)
        self.assertEqual(result["active_positive_processes"], 1)
        self.assertEqual(result["active_selection_processes"], 1)

    def test_orphan_event(self):
        data = fixture()
        data["events"] = [event(aid=None)]
        with self.assertRaisesRegex(ValueError, "Orphan"):
            w.validate(data)

    def test_unknown_event_application(self):
        data = fixture()
        data["events"] = [event()]
        with self.assertRaises(ValueError):
            w.validate(data)

    def test_vacancy_only_event_is_valid(self):
        data = fixture()
        data["events"] = [event(aid=None, vid="V1")]
        w.validate(data)

    def test_inconsistent_event_links(self):
        data = fixture()
        data["applications"] = [application()]
        data["events"] = [event(vid="V3")]
        with self.assertRaisesRegex(ValueError, "Inconsistent"):
            w.validate(data)

    def test_equivalent_event_links_valid(self):
        data = fixture()
        data["applications"] = [application()]
        data["events"] = [event(vid="V2")]
        w.validate(data)

    def test_orphan_action(self):
        data = fixture()
        data["actions"] = [action(aid=None)]
        with self.assertRaises(ValueError):
            w.validate(data)

    def test_unknown_equivalent_id(self):
        data = fixture()
        data["vacancies"][0]["equivalent_ids"] = ["MISSING"]
        with self.assertRaises(ValueError):
            w.validate(data)

    def test_missing_and_unknown_root_fields(self):
        for change in ["missing", "extra"]:
            data = fixture()
            if change == "missing":
                data.pop("updated_at")
            else:
                data["private_extra"] = True
            with self.subTest(change=change), self.assertRaises(ValueError):
                w.validate(data)

    def test_all_required_application_fields(self):
        for key in application():
            data = fixture()
            item = application()
            item.pop(key)
            data["applications"] = [item]
            with self.subTest(key=key), self.assertRaises(ValueError):
                w.validate(data)

    def test_duplicate_record_ids(self):
        data = fixture()
        data["applications"] = [application(), application()]
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            w.validate(data)

    def test_invalid_evidence_dates_and_status(self):
        for key, value in [("submitted_at", "2027-02-30"), ("status", "prepared"), ("evidence", []), ("date_precision", "month"), ("status_at", "yesterday")]:
            data = fixture()
            item = application()
            item[key] = value
            data["applications"] = [item]
            with self.subTest(key=key), self.assertRaises(ValueError):
                w.validate(data)

    def test_unknown_date_not_inferred(self):
        data = fixture()
        item = application()
        item.update(submitted_at=None, date_precision="unknown")
        data["applications"] = [item]
        self.assertEqual(w.summary(data)["unknown_submission_dates"], 1)

    def test_timestamp_requires_offset(self):
        data = fixture()
        item = application()
        item.update(submitted_at="2027-01-04T12:00:00", date_precision="timestamp")
        data["applications"] = [item]
        with self.assertRaises(ValueError):
            w.validate(data)
        item["submitted_at"] += "+00:00"
        w.validate(data)

    def test_no_calendar_only_attendance_or_acceptance(self):
        for status in ["interview_completed", "offer_accepted"]:
            data = fixture()
            item = application(status=status)
            item["evidence"] = proof("calendar")
            data["applications"] = [item]
            milestone = event(kind=status)
            milestone["evidence"] = proof("calendar")
            data["events"] = [milestone]
            with self.subTest(status=status), self.assertRaises(ValueError):
                w.validate(data)

    def test_new_ids_do_not_hide_duplicate_submissions(self):
        for vid in ["V1", "V2"]:
            data = fixture()
            data["applications"] = [application(), application("A2", vid)]
            with self.subTest(vid=vid), self.assertRaisesRegex(ValueError, "Possible duplicate"):
                w.validate(data)

    def test_explicit_repeat_can_share_day_or_unknown_date(self):
        for unknown in [False, True]:
            data = fixture()
            data["applications"] = [application(), application("A2", "V2", repeat_of="A1")]
            if unknown:
                for item in data["applications"]:
                    item.update(submitted_at=None, date_precision="unknown")
            data["applications"].reverse()
            with self.subTest(unknown=unknown):
                self.assertEqual(w.summary(data)["applications"], 2)
                self.assertEqual(w.summary(data)["unique_applied_vacancies"], 1)

    def test_repeat_requires_original_and_explanation(self):
        for original, notes in [("MISSING", "repeat"), ("A2", "repeat"), ("A1", None), ("A1", " ")]:
            data = fixture()
            repeat = application("A2", "V2", repeat_of=original)
            repeat["notes"] = notes
            data["applications"] = [application(), repeat]
            with self.subTest(original=original, notes=notes), self.assertRaises(ValueError):
                w.validate(data)

    def test_repeat_cannot_point_to_another_role_or_repeat(self):
        for vid, original in [("V3", "A1"), ("V2", "A2")]:
            data = fixture()
            data["applications"] = [application(), application("A2", "V2", repeat_of="A1"), application("A3", vid, repeat_of=original)]
            with self.subTest(vid=vid, original=original), self.assertRaises(ValueError):
                w.validate(data)

    def test_submission_evidence_never_establishes_milestones(self):
        for status in ["offer_accepted", "interview_completed"]:
            for kind in ["candidate_confirmation", "sent_email", "interview_notes", "signed_document"]:
                data = fixture()
                item = application(status=status)
                item["evidence"] = proof(kind)
                data["applications"] = [item]
                data["events"] = [event()]
                with self.subTest(status=status, kind=kind), self.assertRaisesRegex(ValueError, "milestone event"):
                    w.validate(data)

    def test_purpose_specific_milestones_allow_submission_receipts(self):
        for status in ["offer_accepted", "interview_completed"]:
            data = fixture()
            item = application(status=status)
            item["evidence"] = proof("portal")
            data["applications"] = [item]
            data["events"] = [event(kind=status)]
            with self.subTest(status=status):
                w.validate(data)

    def test_milestone_must_belong_to_correct_application(self):
        data = fixture()
        data["applications"] = [application(status="offer_accepted"), application("A2", "V3")]
        data["events"] = [event(aid="A2", kind="offer_accepted")]
        with self.assertRaisesRegex(ValueError, "milestone event"):
            w.validate(data)

    def test_vacancy_only_milestone_is_not_enough(self):
        data = fixture()
        data["events"] = [event(aid=None, vid="V1", kind="interview_completed")]
        with self.assertRaisesRegex(ValueError, "specific milestone evidence"):
            w.validate(data)

    def test_recommendation_needs_mandatory_evidence(self):
        data = fixture()
        data["vacancies"][2]["eligibility"] = "recommend"
        with self.assertRaises(ValueError):
            w.validate(data)

    def test_pay_hours_and_paths(self):
        changes = [{"weekly_hours": True}, {"weekly_hours": float("nan")}, {"weekly_hours": 169}, {"prepared_files": [{"path": "../escape.pdf", "sha256": None, "version": None}]}, {"url": "https://user:pass@example.test"}]
        for change in changes:
            data = fixture()
            data["vacancies"][0].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                w.validate(data)

    def test_json_duplicate_keys_nonfinite_and_size(self):
        for raw in [b'{"id":1,"id":2}', b'{"number":NaN}', b" " * (w.MAX_BYTES + 1)]:
            with self.assertRaises(ValueError):
                w.loads(raw)

    def test_legacy_schema_requires_review(self):
        data = w.initial()
        data["schema_version"] = "1.0"
        with self.assertRaisesRegex(ValueError, "No automatic migration"):
            w.validate(data)


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "private"
        w.init(self.root)

    def test_init_preserves_existing_data(self):
        preferences = self.root / "profile/preferences.json"
        preferences.write_text('{"user_modified":true}', encoding="utf-8")
        before = preferences.read_bytes()
        w.init(self.root)
        self.assertEqual(before, preferences.read_bytes())
        self.assertEqual((self.root / ".gitignore").read_text(), "*\n!.gitignore\n")

    def test_refuses_public_repository_root(self):
        with self.assertRaises(ValueError):
            w.init(ROOT / "candidate-data")

    def test_atomic_update_has_exact_backup(self):
        original = (self.root / "tracker/tracker.json").read_bytes()
        result = w.update_tracker(self.root, fixture(), w.digest(original))
        self.assertEqual((self.root / result["backup"]).read_bytes(), original)
        data, sha = w.read_tracker(self.root)
        self.assertEqual(sha, result["sha256"])
        self.assertIsNotNone(data["updated_at"])

    def test_stale_update_has_no_side_effects(self):
        original = (self.root / "tracker/tracker.json").read_bytes()
        with self.assertRaisesRegex(ValueError, "Stale"):
            w.update_tracker(self.root, fixture(), "0" * 64)
        self.assertEqual(original, (self.root / "tracker/tracker.json").read_bytes())
        self.assertFalse(list((self.root / "tracker/backups").iterdir()))

    def test_invalid_update_preserves_tracker(self):
        data, sha = w.read_tracker(self.root)
        data["bad"] = True
        with self.assertRaises(ValueError):
            w.update_tracker(self.root, data, sha)
        self.assertEqual(sha, w.read_tracker(self.root)[1])

    def test_backup_failure_preserves_tracker(self):
        _, sha = w.read_tracker(self.root)
        with patch.object(w, "write_exclusive", side_effect=OSError("synthetic backup failure")):
            with self.assertRaises(OSError):
                w.update_tracker(self.root, fixture(), sha)
        self.assertEqual(sha, w.read_tracker(self.root)[1])

    def test_replace_failure_preserves_tracker_and_backup(self):
        original = (self.root / "tracker/tracker.json").read_bytes()
        with patch.object(w.os, "replace", side_effect=OSError("synthetic replacement failure")):
            with self.assertRaises(OSError):
                w.update_tracker(self.root, fixture(), w.digest(original))
        self.assertEqual(original, (self.root / "tracker/tracker.json").read_bytes())
        self.assertEqual(len(list((self.root / "tracker/backups").iterdir())), 1)
        self.assertFalse(list((self.root / "tracker").glob(".tracker-*.tmp")))

    def test_existing_lock_is_never_broken(self):
        lock = self.root / "tracker/.tracker.lock"
        lock.write_text("synthetic lock", encoding="utf-8")
        _, sha = w.read_tracker(self.root)
        with self.assertRaises(FileExistsError):
            w.update_tracker(self.root, fixture(), sha)
        self.assertTrue(lock.exists())

    def test_restore_uses_normal_update_and_backs_up_current(self):
        original, sha = w.read_tracker(self.root)
        result = w.update_tracker(self.root, fixture(), sha)
        restored = w.update_tracker(self.root, original, result["sha256"])
        self.assertEqual(w.read_tracker(self.root)[0]["vacancies"], [])
        self.assertTrue((self.root / restored["backup"]).exists())

    def test_restore_corrupt_tracker_preserves_damaged_bytes(self):
        tracker = self.root / "tracker/tracker.json"
        corrupt = b'{"truncated":'
        tracker.write_bytes(corrupt)
        result = w.restore_tracker(self.root, fixture(), w.digest(corrupt))
        self.assertEqual((self.root / result["backup"]).read_bytes(), corrupt)
        self.assertEqual(w.read_tracker(self.root)[0]["vacancies"], fixture()["vacancies"])

    def test_restore_missing_tracker(self):
        tracker = self.root / "tracker/tracker.json"
        tracker.unlink()
        result = w.restore_tracker(self.root, fixture(), "missing")
        self.assertIsNone(result["backup"])
        self.assertEqual(w.read_tracker(self.root)[1], result["sha256"])

    def test_restore_requires_matching_current_state(self):
        original = (self.root / "tracker/tracker.json").read_bytes()
        for expected in ["missing", "0" * 64]:
            with self.subTest(expected=expected), self.assertRaisesRegex(ValueError, "Stale"):
                w.restore_tracker(self.root, fixture(), expected)
        self.assertEqual((self.root / "tracker/tracker.json").read_bytes(), original)
        self.assertFalse(list((self.root / "tracker/backups").iterdir()))

    def test_invalid_backup_cannot_replace_corrupt_tracker(self):
        tracker = self.root / "tracker/tracker.json"
        tracker.write_bytes(b"broken")
        with self.assertRaises(ValueError):
            w.restore_tracker(self.root, {"not": "a tracker"}, w.digest(b"broken"))
        self.assertEqual(tracker.read_bytes(), b"broken")

    def test_recovery_backup_failure_leaves_corrupt_tracker_untouched(self):
        tracker = self.root / "tracker/tracker.json"
        tracker.write_bytes(b"broken")
        with patch.object(w, "write_exclusive", side_effect=OSError("synthetic backup failure")):
            with self.assertRaises(OSError):
                w.restore_tracker(self.root, fixture(), w.digest(b"broken"))
        self.assertEqual(tracker.read_bytes(), b"broken")

    def test_recovery_replace_failure_preserves_current_and_backup(self):
        tracker = self.root / "tracker/tracker.json"
        tracker.write_bytes(b"broken")
        with patch.object(w.os, "replace", side_effect=OSError("synthetic replacement failure")):
            with self.assertRaises(OSError):
                w.restore_tracker(self.root, fixture(), w.digest(b"broken"))
        self.assertEqual(tracker.read_bytes(), b"broken")
        backups = list((self.root / "tracker/backups").iterdir())
        self.assertEqual(len(backups), 1)
        self.assertEqual(backups[0].read_bytes(), b"broken")
        self.assertFalse(list((self.root / "tracker").glob(".tracker-*.tmp")))

    def test_existing_ignore_rules_are_preserved_and_private_rules_enforced(self):
        import shutil
        import subprocess
        if not shutil.which("git"):
            self.skipTest("Git unavailable")
        ignore = self.root / ".gitignore"
        previous = b"# User rule\n*.tmp\n!**\n"
        ignore.write_bytes(previous)
        w.init(self.root)
        first = ignore.read_bytes()
        self.assertTrue(first.startswith(previous))
        w.init(self.root)
        self.assertEqual(first, ignore.read_bytes())
        subprocess.run(["git", "init", str(self.root)], check=True, capture_output=True)
        names = ["profile/cv.pdf", "tracker/tracker.json", "applications/current/cv.md", ".env", "mail.eml", "browser/Default/Cookies", "credentials.json"]
        result = subprocess.run(["git", "-c", "safe.directory=" + str(self.root), "-C", str(self.root), "check-ignore", "-z", "--stdin"], input=("\x00".join(names) + "\x00").encode(), capture_output=True, check=True)
        self.assertEqual(set(names), set(result.stdout.decode().strip("\x00").split("\x00")))

    def test_symlink_tracker_rejected(self):
        target = self.root / "tracker/tracker.json"
        other = self.root / "other.json"
        other.write_bytes(target.read_bytes())
        target.unlink()
        try:
            target.symlink_to(other)
        except OSError:
            self.skipTest("Symlink creation requires host permissions")
        with self.assertRaises(ValueError):
            w.read_tracker(self.root)

    def test_hardlinked_tracker_rejected(self):
        import os
        target = self.root / "tracker/tracker.json"
        os.link(target, self.root / "other.json")
        with self.assertRaises(ValueError):
            w.read_tracker(self.root)

    def test_symlinked_parent_directory_rejected(self):
        outside = Path(self.temp.name) / "outside"
        outside.mkdir()
        (self.root / "applications/current").rmdir()
        (self.root / "applications/archive").rmdir()
        (self.root / "applications").rmdir()
        try:
            (self.root / "applications").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("Symlink creation requires host permissions")
        with self.assertRaises(ValueError):
            w.init(self.root)

    def test_reparse_point_detection_without_privileges(self):
        class Attributes:
            st_file_attributes = 0x400
        with patch.object(Path, "is_symlink", return_value=False), patch.object(Path, "exists", return_value=True), patch.object(Path, "lstat", return_value=Attributes()):
            with self.assertRaisesRegex(ValueError, "reparse"):
                w.safe_child(self.root, "profile/input")


class CLITests(unittest.TestCase):
    def test_next_cli_is_read_only_and_resolves_vacancy_only_actions(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / "private"
            w.init(root)
            data = fixture()
            data["actions"] = [dict(action(aid=None, vid="V1"), due_at="2027-01-04", kind="confirm_availability")]
            w.update_tracker(root, data, w.read_tracker(root)[1])
            before = w.read_tracker(root)[1]
            backups = set((root / "tracker/backups").iterdir())
            command = [sys.executable, "-I", str(ROOT / "scripts/workspace.py"), "next", "--root", str(root), "--as-of", "2027-01-04"]
            readable = subprocess.run(command, capture_output=True, encoding="utf-8", check=True)
            self.assertIn("Today", readable.stdout)
            self.assertIn("Example Utilities / Junior Efficiency Analyst [DEMO-101]", readable.stdout)
            self.assertIn("confirm availability", readable.stdout)
            structured = subprocess.run(command + ["--json"], capture_output=True, encoding="utf-8", check=True)
            self.assertEqual(json.loads(structured.stdout)["today"][0]["vacancy_id"], "V1")
            self.assertEqual(w.read_tracker(root)[1], before)
            self.assertEqual(set((root / "tracker/backups").iterdir()), backups)

    def test_cli_restore_missing_current_tracker(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / "private"
            w.init(root)
            replacement = root / "backup.json"
            replacement.write_bytes(w.serialise(fixture()))
            (root / "tracker/tracker.json").unlink()
            result = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/workspace.py"), "restore", "--root", str(root), "--input", str(replacement), "--expected-sha256", "missing"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(w.read_tracker(root)[0]["vacancies"], fixture()["vacancies"])
    def test_update_and_stale_failure(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / "private"
            w.init(root)
            replacement = root / "replacement.json"
            replacement.write_bytes(w.serialise(fixture()))
            _, sha = w.read_tracker(root)
            command = [sys.executable, "-I", str(ROOT / "scripts/workspace.py"), "update", "--root", str(root), "--input", str(replacement), "--expected-sha256", sha]
            first = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(first.returncode, 0, first.stderr)
            second = subprocess.run(command, capture_output=True, text=True)
            self.assertNotEqual(second.returncode, 0)
            self.assertIn("Stale", second.stderr)

    def test_unknown_and_malformed_event_fields(self):
        data = fixture()
        data["applications"] = [application()]
        for update in [{"recorded_at": "2027-01-04T12:00:00"}, {"details": []}, {"unexpected": True}]:
            data["events"] = [dict(event(), **update)]
            with self.subTest(update=update), self.assertRaises(ValueError):
                w.validate(data)

    def test_action_deadline_needs_timezone(self):
        data = fixture()
        data["applications"] = [application()]
        item = action()
        item["timezone"] = None
        data["actions"] = [item]
        with self.assertRaises(ValueError):
            w.validate(data)


class DashboardTests(unittest.TestCase):
    def test_followups_are_application_specific_and_require_confirmed_send_evidence(self):
        data = fixture()
        data["applications"] = [application(), application("A2", "V3", "rejected"),
                                application("A3", "V2", repeat_of="A1")]
        data["events"] = [
            dict(event(kind="followup_sent"), evidence=proof("sent_email")),
            dict(event("E2", kind="follow_up_sent"), occurred_at=None),
            dict(event("E3", "A2", kind="followup_sent"), evidence=proof("document")),
            event("E4", None, "V2", "followup_sent"),
            event("E5", "A2", kind="followup_drafted"),
        ]
        data["actions"] = [dict(action("A2"), state="done", kind="review_followup")]
        result = w.dashboard_snapshot(w.validate(data), "test-sha", date(2027, 1, 5))
        rows = {a["id"]: a for a in result["applications"]}
        self.assertEqual(rows["A1"]["followups_sent"], 2)
        self.assertEqual(rows["A1"]["last_followup_at"], "2027-01-04")
        self.assertEqual(rows["A2"]["followups_sent"], 0)
        self.assertEqual(rows["A3"]["followups_sent"], 0)
        self.assertEqual(rows["A2"]["status"], "rejected")
        self.assertEqual(result["summary"]["applications"], 3)
        self.assertEqual(result["summary"]["unique_applied_vacancies"], 2)

    def test_live_dashboard_reflects_update_restore_and_invalid_tracker(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name) / "private"
            w.init(root)
            server, address = w.dashboard_server(root)
            worker = Thread(target=server.serve_forever, daemon=True)
            worker.start()
            path = urlsplit(address).path
            self.addCleanup(server.server_close)
            self.addCleanup(worker.join, 5)
            self.addCleanup(server.shutdown)

            def request(route, headers=None):
                client = HTTPConnection("127.0.0.1", server.server_port, timeout=5)
                try:
                    client.request("GET", route, headers=headers or {})
                    response = client.getresponse()
                    return response.status, response.read(), dict(response.getheaders())
                finally:
                    client.close()

            self.assertEqual(request("/")[0], 404)
            self.assertEqual(request(path, {"Host": "example.test"})[0], 403)
            self.assertIn(b"followup-filter", request(path)[1])
            self.assertIn(b'id="volume-year"', request(path)[1])
            self.assertIn(b'id="volume-chart"', request(path)[1])
            self.assertIn(b"followup-filter", request(path + "?lang=ar")[1])
            self.assertIn(b"setInterval(refresh, 3000)", request(path + "dashboard.js")[1])
            self.assertEqual(request(path + "tracker/tracker.json")[0], 404)
            status, body, headers = request(path + "api")
            self.assertEqual(status, 200)
            self.assertEqual(json.loads(body)["applications"], [])
            self.assertEqual(request(path + "api", {"If-None-Match": headers["ETag"]})[0], 304)

            data = fixture()
            data["applications"] = [application()]
            data["events"] = [event(kind="followup_sent")]
            relative_file = "applications/archive/example cv.txt"
            submitted = root / relative_file
            submitted.write_bytes(b"Synthetic submitted version")
            data["applications"][0]["submitted_files"] = [
                {"path": relative_file, "sha256": w.digest(submitted.read_bytes()), "version": "v1"}
            ]
            w.update_tracker(root, data, w.read_tracker(root)[1])
            status, body, headers = request(path + "api", {"If-None-Match": headers["ETag"]})
            self.assertEqual(status, 200)
            self.assertEqual(json.loads(body)["applications"][0]["followups_sent"], 1)
            self.assertEqual(headers["Cache-Control"], "no-store")
            download = path + "file?" + urlencode({"application": "A1", "path": relative_file})
            status, body, download_headers = request(download)
            self.assertEqual(status, 200)
            self.assertEqual(body, submitted.read_bytes())
            self.assertIn("attachment", download_headers["Content-Disposition"])
            self.assertEqual(request(path + "file?" + urlencode({"application": "A1", "path": "tracker/tracker.json"}))[0], 404)
            submitted.write_bytes(b"A different version")
            self.assertEqual(request(download)[0], 409)
            tracker = root / "tracker/tracker.json"
            tracker.write_bytes(b"damaged")
            self.assertEqual(request(path + "api")[0], 503)
            w.restore_tracker(root, w.initial(), w.digest(b"damaged"))
            status, body, _ = request(path + "api", {"If-None-Match": headers["ETag"]})
            self.assertEqual(status, 200)
            self.assertEqual(json.loads(body)["summary"]["applications"], 0)


if __name__ == "__main__":
    unittest.main()
