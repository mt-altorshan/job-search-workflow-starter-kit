# Release candidate validation

Version: **1.0.0-rc.9**. Prepared 19 December 2026. This candidate adds a monthly applications chart with a year selector to the live dashboard. Tracker schema 1.1 remains in use.

Assessment: **local monthly chart validation completed**. Local tests, fictional demos, browser verification and package checks cover the updated dashboard. The previous rc.8 passed all six jobs in GitHub runs 10 and 11 on Windows, Ubuntu and Intel macOS. The current revision's remote results are available in [GitHub Actions](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions). Live connected-account testing remains pending.

## Actual local results

Current validation environment is Windows, Python 3.12.14, standard library and local Git. The dashboard was also exercised in Chrome with fictional application data. The kit requires no additional runtime Python packages.

| Check | Result |
|---|---|
| Unit suite | **74 discovered, 71 passed, 3 skipped, 0 failures, 0 errors** |
| Duplicate applications | A new record ID cannot silently count a second original for an equivalent vacancy; actual repeats need an explicit original link and explanatory notes; same-day and unknown-date repeats are retained |
| Equivalence | Explicit undirected/transitive equivalence and cycles resolve to one unique vacancy; record ordering does not change repeat handling |
| Schema | Required/unknown fields, IDs, evidence, dates/offsets, links, status values, paths, pay/hours and legacy-version rejection checked |
| Events/actions | Orphans, missing references, inconsistent application/vacancy links and timezone omissions rejected |
| Milestone evidence | Submission provenance cannot establish attendance/acceptance; each needs its own application-linked event and suitable evidence; wrong-application and calendar-only evidence rejected |
| Selection metrics | Accepted offers excluded from active selection and active positive counts |
| Storage and recovery | Normal atomic updates, stale-write/backup/replace/lock failures, corrupt/missing tracker recovery, invalid recovery input, byte-exact damaged-file preservation and CLI recovery passed |
| Filesystem | Hard-linked tracker rejection and mocked Windows reparse-point rejection passed |
| Git defaults | Private candidate, credentials, mail and browser paths ignored; existing permissive ignore rules preserved with private rules appended last; reinitialisation is idempotent; force-added private paths detected |
| Staged privacy | Sensitive content staged under an allowed public filename is detected even after its working copy is cleaned |
| Packaging | Unlisted private file excluded; modified sources detected by checksum verification; two builds from identical source produced identical ZIP hashes |
| Clean-room journey | Passed with a fictional candidate, temporary public-source copy, empty HOME/CODEX_HOME and scrubbed environment |
| Isolation checks | Scenario audit guard denied an outside-root synthetic canary read and socket creation; no real profile, history, account or live network access used |
| Public-content audit | Reviewed public-file allow-list and heuristic scan passed; no real candidate data, credentials, email exports or browser sessions included |
| Windows release audit | Actual differently owned checkout reproduced Git's ownership rejection when safe.directory used backslashes; forward-slash per-command configuration allowed the tracked/staged audit to pass without changing global Git settings |
| Offline agent pilot | Session-authored screening and Markdown drafts reviewed; unknown facts held, CAD excluded, failed attempt uncounted, duplicate receipt ignored, one scheduled interview kept distinct from attendance; six backups and archived file hashes checked |
| Next-actions view | Read-only plain text and JSON output. Local due date grouping, window boundaries and held actions tested. Closed actions stay out of the report. |
| First CV and reply demo | Three fictional replies processed once. A rejection cancelled the candidate's private follow-up. A failed reschedule stayed visible until a successful retry moved the same event. |
| Interrupted inbox and reminder updates | A failed tracker save leaves replies available. A failed checkpoint save causes a retry without duplicate records. If a calendar change succeeds before the tracker save fails, the retry verifies the remote result without repeating the write. |
| Dashboard | Local browser view reflects tracker updates and restores; a temporarily invalid tracker is reported as unavailable. Confirmed sent follow-ups remain application-specific and independent of application status. |
| Browser checks | English, German and right-to-left Arabic verified. Live refresh during a tracker update, combined filters, reload, narrow-screen layout and document download passed with fictional data. |
| Recorded files | Download requires an application-linked path. Unrecorded paths are rejected; a changed file with a recorded checksum is refused. |
| Applications per month | Browser checks verified exact monthly counts across two years, months with zero submissions, unknown submission dates, preservation of the selected year during a tracker update, empty tracker recovery, language switching and narrow-screen rendering. |

The three skipped tests require actual symlink creation, which this Windows sandbox denies: public-file symlink rejection, tracker symlink rejection and symlinked-parent rejection. They remain enabled for capable hosts. These skips are not reported as passes. The underlying reparse-point predicate is exercised separately without special privileges.

## Remote CI evidence

GitHub API status checked on 19 December 2026. Runs 3–4 tested rc.5 commit `47680e0`. Runs 5–6 tested rc.6 commit `57a94c1`. Run 7 tested rc.7 commit `de374a4`. Run 8 tested the rc.8 dashboard commit `7c48b4c`. Run 9 tested the same dashboard source on the isolated Intel validation branch at commit `05cf566`, with only the runner matrix and corresponding package checksums adjusted. Runs 10 and 11 tested the adjusted main workflow at commits `45f8ada` and `a75a7ae`.

| Run | Result | Scope |
|---|---|---|
| [#3, push on 29 November 2026](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/46300856157) | Success | All six Windows/Ubuntu/macOS × Python3.10/3.12 jobs passed |
| [#4, manual run on 4 December 2026](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47232930071) | Failure overall | All four Windows/Ubuntu jobs passed. Both macOS jobs were cancelled with no executed steps |
| [#5, rc.6 push](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47236882368) | Success | All six Windows/Ubuntu/macOS × Python 3.10/3.12 jobs passed |
| [#6, rc.6 manual run](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47236886462) | Success | All six jobs passed |
| [#7, rc.7 push](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47414761824) | Failure overall | All four Windows/Ubuntu jobs passed. Both macOS jobs were cancelled with no executed steps |
| [#8, rc.8 push](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/50292376607) | Failure overall | All four Windows/Ubuntu jobs passed. Both Apple Silicon jobs were cancelled without an assigned runner |
| [#9, rc.8 Intel macOS validation](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/50294246256) | Success | Intel macOS 15: Python 3.10 and 3.12 passed every validation step |
| [#10, rc.8 main validation](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/50474056000) | Success | All six Windows/Ubuntu/Intel macOS × Python 3.10/3.12 jobs passed |
| [#11, rc.8 final validation](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/50474505231) | Success | All six jobs passed |

GitHub reported that macOS hosted runners could not acquire the jobs in run 4. The later successful runs retained the same operating systems.

Automatic validation now uses `macos-15-intel` for the macOS jobs. Select `macos-latest` in the manual Run workflow dialog to test the Apple Silicon runner pool. See [GitHub-hosted runner labels](https://docs.github.com/en/actions/reference/runners/github-hosted-runners).

## Engineering judgment on the findings

All four tracker/workspace findings were practical and reproducible. The existing public archive allow-list was already an appropriate safeguard; it did not need replacement. Its audit was extended only to inspect staged versions, closing a realistic publication mistake.

Automatic merging by employer/title/date would erase legitimate repeats. A reviewed `repeat_of` link is simpler and safer. Purpose-specific events use the existing event log rather than adding a second evidence system. Recovery uses the explicit restore command. Existing ignore rules are retained. The dashboard uses a local read-only server and the same tracker state, including confirmed follow-up events.

Human review remains necessary to recognise equivalent vacancies, confirm a real repeat and interpret evidence. A purpose-labelled event is an explicit recorded decision, not machine verification of the underlying message. Git ignores cannot remove previously committed data. Neither the audit nor an archive checksum can guarantee anonymity against arbitrary sensitive prose or old Git history.

## What the fictional journey verifies

The synthetic Environmental Engineering candidate supplies a CV and four intake answers. The script records a supported analysis role, rejects an industrial-CAD requirement without evidence, records candidate selection, fills generic Markdown drafts, keeps a failed portal attempt uncounted, records user-confirmed submission, archives documents, handles an equivalent repeat, records interview milestones, cancels a superseded follow-up, records an accepted offer and checks backups/summary. Final result:2actual synthetic submission records,1unique applied vacancy,1accepted offer,1withdrawn repeat and0active selection processes.

This is a **deterministic protocol simulation**, not an independent LLM assessment. It does not prove the agent's semantic matching, writing quality, future adherence to approval gates, current vacancy availability or hiring outcomes. No PDF/DOCX renderer, live browser, mailbox/calendar connector or actual employer portal was exercised. The file guard is a CPython test-process audit hook, not a hardened OS sandbox against hostile code.

Separately, the [offline agent pilot](docs/PILOT_REPORT.md) records this session's agent-authored assessment and drafts, explicit simulated candidate turns, inspected text and persisted result. Its final state is one fictional application to one unique vacancy, interview scheduled, zero accepted offers and six backups. It is a bounded self-evaluation, not an independent or live pilot.

The [first CV and replies demo](docs/DEMO.md) adds a returning job seeker with no CV or degree. The demo builds an isolated fictional workspace and exercises the real tracker and its new report. It uses local test doubles for Gmail-style message IDs and Google Calendar-style event IDs.

## Release integrity

`release_files.json` names 34 public source files. The generated `package_manifest.json` hashes those files. `SHA256SUMS` hashes the source and manifest. The ZIP contains 36 files and a separate `.zip.sha256` sidecar hashes the archive. The package excludes Git metadata, caches and populated workspaces. Checksums verify package integrity. They do not authenticate the publisher.

## Dependencies and remaining checks

- **Runtime:** Python 3.10+ for the optional tracker, release helpers and dashboard. A browser displays the dashboard. An agent may read `SKILL.md` without Python or native skills.
- **Development:** Git enables ignore/tracked-file tests; tests report skips if Git is absent. Native-skill YAML validation uses the host's skill tooling, not a kit runtime dependency.
- **CI:** Runs 10 and 11 passed the adjusted Windows, Ubuntu and Intel macOS matrix, including the dashboard tests and existing fictional demos. See [current validation runs](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions) for rc.9. Apple Silicon validation remains available through a manual run.
- **Connected accounts:** Use a dedicated test inbox and calendar to verify the real connector permissions and calendar writes. The local demo uses simulated account operations.
- **Security boundary:** Deny-by-default Git rules reduce mistakes; deliberate force-adds, private text pasted into allowed files, hostile workspace owners or compromised tools remain outside that guarantee. Backups are private and unencrypted; retention is manual. Atomic-update guarantees assume cooperative writers and a trusted local filesystem.
- **Licensing:** MIT is included for the code, templates and workflow. Candidate documents are not included. Maintainer approval is still required before publication.
