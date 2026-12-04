"""Run a fictional first CV and job-reply walkthrough with local test doubles."""
from __future__ import annotations

import argparse
import copy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import workspace


ROOT = Path(__file__).resolve().parents[1]
BEFORE = "2027-01-20T15:00:00+01:00"
REVIEW = "2027-01-21T12:00:00+01:00"
OLD_PREP = "2027-01-22T09:30:00+01:00"
NEW_PREP = "2027-01-25T14:00:00+01:00"
TZ = "Europe/Berlin"

ROLES = [
    ("V1", "Example Neighbourhood Library", "Library Assistant", "LIB-01",
     "Organising supplies and helping visitors", "Log donations, sort stock and answer routine questions."),
    ("V2", "Example Community Centre", "Reception Assistant", "REC-02",
     "Greeting visitors and keeping clear notes", "Welcome visitors and record routine enquiries."),
    ("V3", "Example Day Market", "Stock Assistant", "STK-03",
     "Sorting stock and updating a simple spreadsheet", "Sort deliveries and flag inventory differences."),
]

EXAMPLES = {
    "V1": "At the food hub I sorted donations and logged stock differences. At the café I welcomed visitors. Those roles gave me practice keeping shared spaces organised and helping people find what they need.",
    "V2": "In my café job I welcomed visitors and restocked supplies. As a volunteer I kept clear notes in a shared spreadsheet. I would bring that habit of listening and recording details to the reception desk.",
    "V3": "During weekly shifts at the food hub, I sorted donations and flagged stock differences in a shared spreadsheet for the team to check. I would use that same care when checking deliveries and updating stock records.",
}

INTERVIEW = """# Fictional intake conversation

**Candidate:** I’m Samira Example. I want to return to work and I don’t
have a CV or a degree. Can we still start?

**Assistant:** Yes. We can make a first CV from things you’ve actually done.
What paid work or volunteering have you done, roughly when, and what did
you do in each role? What tools did you use?

**Samira:** I had a summer job as a café assistant in 2021. I welcomed visitors and
restocked supplies. In 2026 I volunteered weekly at the Example Food Hub.
I sorted donations and noted stock differences in a shared spreadsheet.

**Assistant:** Which parts would you like to do again? What hours and
commute would work? Do you have any relevant training? What contact
details should I use?

**Samira:** I like helping people and keeping stock organised. Daytime
part-time work within 30 minutes. I finished a short spreadsheet course,
but I don’t know its date. Use samira@example.test and leave the unknown
date off. English for our conversation and Europe/Berlin for dates.

**Assistant:** May I check the job-related threads in your example inbox,
and read availability in your example calendar? You can choose either
or paste replies and enter reminders yourself. Calendar changes are a
separate choice.

**Samira:** Use the example inbox for these three applications only.
Check the example calendar. You can add or adjust my own private job
reminders and remove ones I no longer need. Keep employer invitations
and unrelated events as they are. I'll send applications and emails myself.

**Assistant:** Here is a first CV for review. The food hub is listed as
volunteering and the course as short training. I left the unknown date
and any unproven results out of the CV.

**Samira:** The facts are correct. Let's use it to look for these roles.
"""

CV = """# Samira Example

samira@example.test | Daytime part-time availability

## Relevant experience

**Volunteer, Example Food Hub, 2026**

- Sorted donations during weekly shifts.
- Noted stock differences in a shared spreadsheet for the team to check.

**Seasonal café assistant, summer 2021**

- Welcomed visitors and restocked supplies during shifts.

## Training

- Short introductory spreadsheet course.
"""

# The fake inbox includes a second reply in an existing thread and unrelated mail.
MESSAGES = [
    ("M0", "thread-REC", "V2", BEFORE, "interview_invited", "Original invitation, already checked."),
    ("M1", "thread-LIB", "V1", "2027-01-21T09:00:00+01:00", "rejected", "Employer declined the application."),
    ("M2", "thread-REC", "V2", "2027-01-21T09:30:00+01:00", "interview_rescheduled",
     "Interview moved to 25 January at 14:30 Berlin time. Samira confirms the new slot."),
    ("M3", "thread-STK", "V3", "2027-01-21T11:00:00+01:00", "documents_requested",
     "Employer asks for availability by 22 January. The candidate will reply."),
    ("M4", "personal", None, "2027-01-21T11:30:00+01:00", "unrelated", "Outside the agreed job-related scope."),
]


class Demo:
    def __init__(self, root, *, calendar=None):
        self.root = root
        self.calendar = calendar if calendar is not None else {
            "private-followup": ("candidate", "2027-01-21T17:00:00+01:00"),
            "private-interview": ("candidate", OLD_PREP),
            "employer-interview": ("employer", "2027-01-22T10:00:00+01:00"),
            "unrelated": ("candidate", "2027-01-22T12:00:00+01:00"),
        }
        self.changes = []
        self.checkpoints = []
        workspace.init(root)
        self.reload()

    def reload(self):
        self.data, self.sha = workspace.read_tracker(self.root)

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not isinstance(content, str):
            content = json.dumps(content, ensure_ascii=False, indent=2) + "\n"
        path.write_text(content, encoding="utf-8")
        return path

    def save(self, label):
        before = self.sha
        result = workspace.update_tracker(self.root, self.data, before)
        assert hashlib.sha256((self.root / result["backup"]).read_bytes()).hexdigest() == before
        self.sha = result["sha256"]
        self.checkpoints.append({"stage": label, "backup": result["backup"], "sha256": result["sha256"]})

    def write_inbox_checkpoint(self, stamp):
        path = self.root / "profile/inbox-checkpoint.json"
        workspace.atomic_replace(path, workspace.serialise({"last_successful_check": stamp}))

    def event(self, code, kind, day, source, evidence_type, **details):
        self.data["events"].append({
            "id": f"E{len(self.data['events']) + 1}", "application_id": code.replace("V", "A", 1),
            "vacancy_id": code, "type": kind, "occurred_at": day, "recorded_at": REVIEW,
            "evidence": [{"type": evidence_type, "source": source, "date": day}], "details": details,
        })

    def action(self, ident, app_id, kind, due, reason, *, calendar_id=None, draft_path=None):
        item = {"id": ident, "application_id": app_id, "vacancy_id": None, "kind": kind, "owner": "candidate",
                "due_at": due, "timezone": TZ, "state": "pending", "reason": reason, "constraints": [],
                "draft_path": draft_path, "calendar_id": calendar_id}
        self.data["actions"].append(item)
        return item

    def seed(self):
        self.write("conversation.md", INTERVIEW)
        self.write("profile/first-cv.md", CV)
        self.write("profile/review-notes.md", "Samira approved the fictional first CV. Training date remains unknown.\n"
                   "Optional inbox and calendar scopes are recorded in conversation.md. No real accounts are connected.\n")
        for code, employer, title, ref, evidence, duties in ROLES:
            path = f"research/{ref}.md"
            url = f"https://careers.example.test/{ref.lower()}"
            self.write(path, f"# {title} ({ref})\n\n{employer}. Fictional advert. {duties}\n\n{url}\n")
            folder = f"applications/archive/{ref}"
            report = [self.write(f"{folder}/cv.md", f"Target: {title}, {employer}\n\n{CV}"
                                 f"\n## Relevant to this role\n\n{evidence}.\n"),
                      self.write(f"{folder}/letter.md", f"# {title} ({ref})\n\nDear hiring team,\n\n"
                                 f"I’m applying for the {title} role. {EXAMPLES[code]}\n\n"
                                 "I’m available for part-time daytime work. Thank you for considering my application."
                                 "\n\nSamira Example\n")]
            if code == "V2":
                self.write(f"{folder}/application-email.txt", "UNSENT DEMO DRAFT\nTo: hiring@example.test\n"
                           f"Subject: Application for {title} ({ref})\n\n"
                           "Please find my CV and cover letter attached.\n\nSamira Example\n")
            submitted = [{"path": p.relative_to(self.root).as_posix(), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                          "version": "v1"} for p in report]
            self.data["vacancies"].append({"id": code, "employer": employer, "title": title, "reference": ref,
                "worksite": "Example City", "url": url, "equivalent_ids": [], "checked_at": "2027-01-18",
                "requirements": [{"text": evidence, "level": "mandatory",
                    "evidence": [{"type": "candidate_confirmation", "source": "conversation.md", "date": "2027-01-18"}]}],
                "eligibility": "recommend", "decision": "prepared", "prepared_files": submitted})
            state = "interview_scheduled" if code == "V2" else "pending"
            self.data["applications"].append({"id": code.replace("V", "A", 1), "vacancy_id": code,
                "submitted_at": "2027-01-19", "date_precision": "day", "status": state,
                "status_at": BEFORE[:10] if code == "V2" else "2027-01-19",
                "evidence": [{"type": "candidate_confirmation", "source": "Samira's fictional submission", "date": "2027-01-19"}],
                "channel": "simulated email" if code == "V2" else "simulated portal", "submitted_files": submitted})
            self.event(code, "submission_confirmed", "2027-01-19", "Samira's fictional submission", "candidate_confirmation")
        self.event("V2", "interview_invited", BEFORE[:10], "mock inbox M0", "employer_email",
                   message_id="M0", thread_id="thread-REC", starts_at="2027-01-22T10:00:00+01:00")
        followup = "followups/LIB-01-unsent.md"
        self.write(followup, "Unsent example: May I ask for an update on LIB-01 after the response window?\n")
        self.action("followup", "A1", "review follow-up", "2027-01-21T17:00:00+01:00",
                    "Review the unsent draft after the stated window", calendar_id="private-followup", draft_path=followup)
        self.action("interview", "A2", "prepare for interview", OLD_PREP,
                    "Review reception examples", calendar_id="private-interview")
        self.save("First CV approved, three confirmed applications and two saved reminders")
        self.write_inbox_checkpoint(BEFORE)
        self.write("calendar/before.json", self.calendar)

    def inbox(self, since, through):
        seen = {e["details"].get("message_id") for e in self.data["events"]}
        return [message for message in MESSAGES if message[2] is not None
                and since <= message[3] <= through and message[0] not in seen]

    def review(self):
        self.reload()
        checkpoint = self.root / "profile/inbox-checkpoint.json"
        since = json.loads(checkpoint.read_text(encoding="utf-8"))["last_successful_check"] if checkpoint.exists() else BEFORE
        fresh = self.inbox(since, REVIEW)
        statuses = {"rejected": "rejected", "interview_rescheduled": "interview_scheduled", "documents_requested": "pending"}
        actions = {item["id"]: item for item in self.data["actions"]}
        for ident, thread, code, stamp, kind, detail in fresh:
            app = next(a for a in self.data["applications"] if a["vacancy_id"] == code)
            if app["status"] != statuses[kind] or kind == "interview_rescheduled":
                app.update(status=statuses[kind], status_at=stamp[:10])
            details = {"message_id": ident, "thread_id": thread, "note": detail}
            if kind == "interview_rescheduled":
                details["reminder_due_at"] = NEW_PREP
            self.event(code, kind, stamp, "mock inbox " + ident, "employer_email", **details)
            if kind == "rejected":
                followup = actions["followup"]
                followup.update(state="cancelled", reason="Employer rejected the application")
                if followup["calendar_id"]:
                    self.action("cancel-reminder", "A1", "cancel private reminder", REVIEW,
                                "The employer declined this application", calendar_id=followup["calendar_id"])
            elif kind == "interview_rescheduled":
                interview = actions["interview"]
                interview.update(state="hold", reason="Waiting for the private reminder to move")
                self.action("repair", "A2", "check reminder update", REVIEW,
                            "Verify the private reminder before marking the change complete",
                            calendar_id=interview["calendar_id"])
            else:
                self.action("deadline", "A3", "reply with availability", "2027-01-22T16:00:00+01:00",
                            "Employer requested availability by 22 January")
        # A retry can reread a saved reply, but it must never skip an unsaved one.
        if fresh:
            self.save("Replies and calendar work saved before advancing the inbox checkpoint")
        self.write_inbox_checkpoint(REVIEW)
        return fresh

    def reconcile_calendar(self, *, fail_move=False):
        self.reload()
        actions = {item["id"]: item for item in self.data["actions"]}
        for task_id, target_id, operation in [("cancel-reminder", "followup", "cancel"),
                                               ("repair", "interview", "move")]:
            task = actions.get(task_id)
            if not task or task["state"] != "pending":
                continue
            event_id = task["calendar_id"]
            intended_time = None
            if operation == "move":
                scheduled = next(event for event in reversed(self.data["events"])
                                 if event["application_id"] == task["application_id"] and event["type"] == "interview_rescheduled")
                intended_time = scheduled["details"]["reminder_due_at"]
            if not self.change_calendar(event_id, operation, due_at=intended_time, fail=fail_move and operation == "move"):
                continue
            target = actions[target_id]
            task.update(state="done", calendar_id=None, reason="Calendar change confirmed")
            if operation == "cancel":
                target["calendar_id"] = None
                kind = "calendar_reminder_cancelled"
            else:
                target.update(due_at=intended_time, state="pending", reason="Prepare before the confirmed 14:30 interview")
                kind = "calendar_reminder_moved"
            self.event(task["application_id"].replace("A", "V", 1), kind, REVIEW, "mock calendar", "calendar",
                       event_id=event_id, due_at=intended_time)
            self.save("Calendar change confirmed: " + operation)

    def change_calendar(self, event_id, operation, *, due_at=None, fail=False):
        assert event_id.startswith("private-")
        current = self.calendar.get(event_id)
        previous = current[1] if current else None
        if current:
            assert current[0] == "candidate"
        # The calendar write may have succeeded before the tracker save failed.
        already_correct = current is None if operation == "cancel" else current == ("candidate", due_at)
        needs_write = not already_correct and current is not None and not fail
        if needs_write:
            if operation == "cancel":
                del self.calendar[event_id]
            else:
                start = datetime.fromisoformat(due_at)
                duration = timedelta(minutes=30)
                for other_id, (_, other_due) in self.calendar.items():
                    if other_id != event_id:
                        other_start = datetime.fromisoformat(other_due)
                        assert start + duration <= other_start or other_start + duration <= start
                self.calendar[event_id] = ("candidate", due_at)
        confirmed = already_correct or needs_write
        self.changes.append({"event_id": event_id, "action": operation, "from": previous,
                             "to": due_at, "confirmed": confirmed, "write_performed": needs_write})
        return confirmed

    def attention(self):
        result = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/workspace.py"), "next",
                                 "--root", str(self.root), "--as-of", REVIEW[:10]],
                                check=True, capture_output=True, encoding="utf-8")
        return result.stdout


def run(root):
    demo = Demo(root)
    demo.seed()
    before = copy.deepcopy(demo.calendar)
    messages = demo.review()
    assert [message[0] for message in messages] == ["M1", "M2", "M3"]
    assert demo.review() == []
    demo.reconcile_calendar(fail_move=True)
    first_view = demo.attention()
    assert "check reminder update" in first_view
    demo.write("tracker/before-calendar-retry.txt", first_view)

    demo.reconcile_calendar()
    assert demo.calendar["private-interview"] == ("candidate", NEW_PREP)
    assert demo.calendar["employer-interview"] == before["employer-interview"]
    assert demo.calendar["unrelated"] == before["unrelated"]
    final = demo.attention()
    assert "reply with availability" in final and "prepare for interview" in final
    assert NEW_PREP in final and "review follow-up" not in final and "check reminder update" not in final
    demo.write("calendar/after.json", demo.calendar)
    demo.write("calendar/changes.json", demo.changes)
    demo.write("tracker/what-needs-attention.txt", final)
    demo.write("README.md", "# First CV and weekly review demo\n\n"
               "Everything in this workspace is fictional. Start with conversation.md and profile/first-cv.md. "
               "See calendar/changes.json and tracker/what-needs-attention.txt for the resume results. "
               "No mail or calendar account was accessed.\n")
    demo.write("tracker/checkpoints.json", demo.checkpoints)
    assert set(before) - set(demo.calendar) == {"private-followup"}
    assert workspace.summary(workspace.read_tracker(root)[0])["applications"] == 3
    print("New job replies: " + ", ".join(f"{message[0]} ({message[4].replace('_', ' ')})" for message in messages))
    print(final, end="")
    print("Passed: first CV draft, three submissions, duplicate reply check, calendar cancel, failed move and retry.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Save the fictional workspace to a new folder outside the kit")
    args = parser.parse_args()
    if args.output is None:
        with tempfile.TemporaryDirectory(prefix="starter-kit-demo-") as directory:
            run(Path(directory))
        return
    output = args.output.resolve()
    if output.exists():
        parser.error("--output must be a new folder")
    run(output)
    print("Saved fictional evidence to", output)


if __name__ == "__main__":
    main()
