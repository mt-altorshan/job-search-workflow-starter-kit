# Shareable AI job search starter kit

This is a reusable, human-in-the-loop AI job-search workflow. The agent helps assess your evidence, find jobs, prepare selected applications and maintain your own tracker. You decide which jobs to pursue and submit applications yourself.

## The easiest way to start

1. Extract the starter-kit ZIP and open this `START_HERE.md` file.
2. Give your AI agent `SKILL.md`, your own CV, and any relevant certificates or references. The single `SKILL.md` file is sufficient to begin; it does not require a particular AI product.
3. Copy the launch prompt below and paste it into your conversation with the agent.
4. Keep your personal documents, populated tracker and generated applications in a separate private folder, outside this repository.

Answer the agent's initial questions. It should assess your evidence and preferences before recommending jobs. Choose from its shortlist before it creates application documents. If your agent cannot access local files, upload the documents and ask for downloadable outputs.

**Copy this prompt:**

> Read the attached SKILL.md and use it to run my own job search. First read my CV and the evidence I provide. If I already have a tracker or application folders, inspect and preserve them; otherwise create a fresh tracker and an organised workspace. Tell me which tools you can actually use. Assess my strengths and gaps, then ask me focused questions in small batches about my skills, examples, locations, salary, work model, availability and exclusions. Challenge weak assumptions without inventing experience. Once we have the essential answers, show me a verified shortlist ranked by evidenced suitability and explain any eligibility questions. Do not create applications until I select jobs. After selection, recheck the adverts and produce carefully tailored, visually checked documents. I will submit them and tell you what I sent; then reconcile the submissions, update the tracker once, archive finished folders and prepare unsent follow-ups if I opt in. Never send emails, submit applications, sign documents or accept an offer for me without explicit authorisation. Save enough state that I can resume with you or another agent.

## Optional local setup

If your agent can run Python3.10 or later:

```text
python scripts/workspace.py init --root "/path/to/my-job-search"
python scripts/workspace.py validate --root "/path/to/my-job-search"
python scripts/workspace.py summary --root "/path/to/my-job-search"
```

Windows example: replace the root with a folder such as `C:\Users\YourName\Documents\MyJobSearch`. These commands are examples, not a requirement to use that operating system. Initialisation creates an empty JSON tracker and preferences file; it does not search or apply on its own.

## How to continue

- **Find jobs:** “Find up to ten suitable new jobs under my saved preferences. Check current employer adverts and my history; don't pad the list.”
- **Prepare selected jobs:** “Prepare roles 2, 4 and 7. Keep unresolved eligibility questions separate. Follow my CV reference and certificate order.”
- **Record submissions:** “I submitted 2 and 4 today; 7 failed at the portal. For 2 I entered [salary/location]. Update the tracker, preserve submitted versions and archive only completed work.”
- **Review the week:** “Review replies and deadlines, then compare application cohorts of similar ages. What produced suitable interviews? What should change?”
- **Switch agents:** “Read SKILL.md, my verified profile/preferences, tracker, recent events and session notes. Tell me the current state and continue the next authorised task.”

## What tools affect

A text-only agent can assess uploaded material, ask questions, draft documents and maintain a text/JSON tracker. Live vacancy verification requires browsing; polished PDFs require file/rendering tools; email/calendar operations require your connected account and appropriate authorisation. Uploading this kit does not connect any of those services or create background automations.

For Codex installation on Windows, Linux or macOS, follow [docs/INSTALLATION.md](docs/INSTALLATION.md). Other agents can simply read `SKILL.md`; account access and file capabilities are not bundled.

The helper now enforces schema1.1. Keep candidate work outside this public repository. For existing trackers preserve the original and deliberately map its fields; the helper does not silently migrate incomplete bootstrap data. See [docs/TRACKER_SCHEMA.md](docs/TRACKER_SCHEMA.md) for safe updates and recovery.

This kit contains no personal CV, certificates, email addresses, application history, salary figures or location preferences belonging to its original creator. Keep your populated workspace private. Review what you share with any AI service.
