import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
with patch.object(sys, "path", [str(ROOT / "scripts"), *sys.path]):
    import demo


def inbox_stamp(root):
    return json.loads((root / "profile/inbox-checkpoint.json").read_text(encoding="utf-8"))["last_successful_check"]


def inbox_message_ids(root):
    data, _ = demo.workspace.read_tracker(root)
    return [event["details"]["message_id"] for event in data["events"] if "message_id" in event["details"]]


class DemoRecoveryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.demo = demo.Demo(self.root)
        self.demo.seed()

    def test_tracker_failure_keeps_replies_available_on_resume(self):
        calendar_before = copy.deepcopy(self.demo.calendar)
        with patch.object(demo.workspace, "update_tracker", side_effect=OSError("tracker write failed")):
            with self.assertRaisesRegex(OSError, "tracker write failed"):
                self.demo.review()

        self.assertEqual(inbox_stamp(self.root), demo.BEFORE)
        self.assertEqual(inbox_message_ids(self.root), ["M0"])
        self.assertEqual(self.demo.calendar, calendar_before)
        resumed = demo.Demo(self.root, calendar=self.demo.calendar)
        self.assertEqual([message[0] for message in resumed.review()], ["M1", "M2", "M3"])
        self.assertEqual(inbox_stamp(self.root), demo.REVIEW)
        self.assertEqual(inbox_message_ids(self.root), ["M0", "M1", "M2", "M3"])

    def test_checkpoint_failure_replays_window_without_duplicating_saved_replies(self):
        with patch.object(self.demo, "write_inbox_checkpoint", side_effect=OSError("checkpoint write failed")):
            with self.assertRaisesRegex(OSError, "checkpoint write failed"):
                self.demo.review()

        self.assertEqual(inbox_stamp(self.root), demo.BEFORE)
        self.assertEqual(inbox_message_ids(self.root), ["M0", "M1", "M2", "M3"])
        resumed = demo.Demo(self.root, calendar=self.demo.calendar)
        self.assertEqual(resumed.review(), [])
        self.assertEqual(inbox_stamp(self.root), demo.REVIEW)
        self.assertEqual(inbox_message_ids(self.root), ["M0", "M1", "M2", "M3"])
        resumed.reconcile_calendar()
        self.assertNotIn("private-followup", resumed.calendar)
        self.assertEqual(resumed.calendar["private-interview"], ("candidate", demo.NEW_PREP))

    def test_calendar_retry_after_save_failure_does_not_repeat_a_confirmed_change(self):
        self.demo.review()
        for operation, event_id, task_id in [
                ("cancel", "private-followup", "cancel-reminder"),
                ("move", "private-interview", "repair")]:
            with self.subTest(operation=operation):
                run = demo.Demo(self.root, calendar=self.demo.calendar)
                with patch.object(run, "save", side_effect=OSError("tracker write failed")):
                    with self.assertRaisesRegex(OSError, "tracker write failed"):
                        run.reconcile_calendar()
                self.assertEqual(run.changes[-1]["event_id"], event_id)
                self.assertTrue(run.changes[-1]["write_performed"])
                data, _ = demo.workspace.read_tracker(self.root)
                self.assertEqual(next(item for item in data["actions"] if item["id"] == task_id)["state"], "pending")

                resumed = demo.Demo(self.root, calendar=self.demo.calendar)
                resumed.reconcile_calendar(fail_move=operation == "cancel")
                change = next(item for item in resumed.changes if item["event_id"] == event_id)
                self.assertTrue(change["confirmed"])
                self.assertFalse(change["write_performed"])
                data, _ = demo.workspace.read_tracker(self.root)
                self.assertEqual(next(item for item in data["actions"] if item["id"] == task_id)["state"], "done")


if __name__ == "__main__":
    unittest.main()
