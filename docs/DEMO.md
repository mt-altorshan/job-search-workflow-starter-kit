# Worked example: A first CV and a week of job replies

Samira Example wants to return to work. She has no CV or degree. She has worked at a café and volunteered at a food hub. This walkthrough uses fictional job adverts and a local test inbox and calendar. The tracker helper runs on real files in a temporary workspace.

## 1. Start without a CV

**Samira:** I have no CV. Can we still start?

**Assistant:** What paid work or volunteering have you done, roughly when, and what did you do? Did you use any tools?

**Samira:** At a café in summer 2021, I welcomed visitors and restocked supplies. In 2026 I volunteered weekly at a food hub, where I sorted donations and noted stock differences in a shared spreadsheet.

The assistant asks what kind of work she wants, which hours and journey work, what training she has, and what contact details to include. Samira wants part-time daytime work within 30 minutes. She completed a short spreadsheet course and can't recall its date. The assistant labels her food hub work as volunteering, leaves the unknown training date out of the CV, and asks her to review the draft. Samira confirms the facts before any tailored version is prepared.

> **Example CV line:** Sorted food donations during weekly volunteer shifts and noted stock differences in a shared spreadsheet for the team to check.

## 2. Choose whether to connect accounts

**Assistant:** May I check the job-related threads in your example inbox and check calendar availability? Either is optional. Permission to make changes to reminders is a separate choice.

**Samira:** Review only the threads for my three applications. You can manage my private job reminders. Leave employer invitations and unrelated events alone. I'll send my own applications and emails.

The example shows the consent the workflow asks for. The demo uses local test doubles to stand in for the two accounts.

## 3. Choose jobs and confirm submissions

| Fictional opening | Experience Samira can use |
|---|---|
| Library Assistant | Organising supplies and helping visitors |
| Reception Assistant | Welcoming people and keeping clear notes |
| Stock Assistant | Sorting stock and updating a spreadsheet |

Samira selects the three roles. The workspace contains a CV and cover letter for each and an unsent email draft for the reception role. Her simulated confirmation records three submissions and preserves the versions she sent. The tracker initially has one private follow-up reminder and one private interview preparation reminder.

## 4. Review the new replies and fix the calendar

On 21 January 2027, the workflow picks up three new job-related messages. It skips unrelated mail and recognises the original interview invitation as already reviewed. The reschedule arrives in the same thread, with its own message ID.

| New reply | What changes |
|---|---|
| Library declines the application | Mark it rejected and cancel Samira's private follow-up reminder. Keep the unsent draft in history. |
| Reception moves the interview to 25 January at 14:30 | Samira confirms the new time. The first calendar write fails, so the report still shows that the old reminder needs fixing. A successful retry moves the same private event to 14:00. |
| Stock asks for availability by 22 January | Keep the application pending and add a local action for Samira to answer. |

The demo leaves the original employer invitation and unrelated calendar entry untouched. Rechecking the same inbox window produces zero additional replies. The final **what needs attention** view shows the availability deadline and the new interview preparation time, both in Berlin time.

The recovery tests also interrupt the tracker save, the inbox checkpoint save, and the tracker save after a calendar change. On resume, all unsaved replies are still available, saved replies appear once, and confirmed calendar changes are recorded without a second write.

## Run it yourself

From the kit folder, run:

```text
python scripts/demo.py
```

To keep the evidence, add `--output` and name a new folder **outside the kit**. Example for PowerShell:

```powershell
py -3 scripts/demo.py --output "$HOME\Documents\JobSearchDemo"
```

Open `conversation.md`, `profile/first-cv.md`, `calendar/changes.json`, and `tracker/what-needs-attention.txt` in the output folder. The fictional scenario tests how a reply affects the tracker and calendar decisions. Testing a real email or Google Calendar connector requires a separate test account.
