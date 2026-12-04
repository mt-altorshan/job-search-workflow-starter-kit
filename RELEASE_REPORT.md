# Release candidate validation

Version: **1.0.0-rc.6**. Prepared 4 December 2026. This revision records remote CI evidence and an offline agent pilot, and fixes the Windows Git safe.directory path used by release audits. Candidate workflow and tracker schema are unchanged. The helper scripts do not publish anything. No public release tag or GitHub release has been created for this revision.

Assessment: **ready for review as a clearly labelled release candidate**. Earlier rc.5 code passed the full remote matrix. The subsequent run encountered macOS hosted-runner capacity failures, and the rc.6 changes still require remote CI on their own commit. A single-agent offline synthetic pilot was completed; live integrations and document layout remain unverified. No new runtime dependency or persistence layer was added.

## Actual local results

Current validation environment: Windows, Python3.11.1, standard library and local Git. The previous rc.5 local report used Python3.12.14. No runtime Python packages installed or required by the kit.

| Check | Result |
|---|---|
| Unit suite | **67 discovered;64 passed;3 skipped;0 failures;0 errors** |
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

The three skipped tests require actual symlink creation, which this Windows sandbox denies: public-file symlink rejection, tracker symlink rejection and symlinked-parent rejection. They remain enabled for capable hosts. These skips are not reported as passes. The underlying reparse-point predicate is exercised separately without special privileges.

## Remote CI evidence

GitHub API status checked on 4 December 2026. Both runs below tested commit `47680e009a0f6169182158ca9aede1686f0eb083` (rc.5), not the changed rc.6 source.

| Run | Result | Scope |
|---|---|---|
| [#3, push on 29 November 2026](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/46300856157) | Success | All six Windows/Ubuntu/macOS × Python3.10/3.12 jobs passed |
| [#4, manual run on 4 December 2026](https://github.com/mt-altorshan/job-search-workflow-starter-kit/actions/runs/47232930071) | Failure overall | All four Windows/Ubuntu jobs passed. Both macOS jobs were cancelled with no executed steps |

The macOS check annotations report that hosted runners could not acquire the jobs after repeated attempts and identify macOS arm64 capacity constraints. This is infrastructure evidence, not a failing test assertion. A retry of failed jobs is appropriate; no operating system was removed from the matrix. Retrying through this session was blocked by unavailable GitHub authentication, so no successful retry is claimed. Final rc.6 remote validation remains pending publication of its commit and a fresh run.

## Engineering judgment on the findings

All four tracker/workspace findings were practical and reproducible. The existing public archive allow-list was already an appropriate safeguard; it did not need replacement. Its audit was extended only to inspect staged versions, closing a realistic publication mistake.

Automatic merging by employer/title/date would erase legitimate repeats. A reviewed `repeat_of` link is simpler and safer. Purpose-specific events use the existing event log rather than adding a second evidence system. Recovery is an explicit command, not automatic rollback or repair. Existing ignore rules are retained, and no private files are silently untracked. No database, service, dependency, credential store, message classifier or security framework was added.

Human review remains necessary to recognise equivalent vacancies, confirm a real repeat and interpret evidence. A purpose-labelled event is an explicit recorded decision, not machine verification of the underlying message. Git ignores cannot remove previously committed data. Neither the audit nor an archive checksum can guarantee anonymity against arbitrary sensitive prose or old Git history.

## What the fictional journey verifies

The synthetic Environmental Engineering candidate supplies a CV and four intake answers. The script records a supported analysis role, rejects an industrial-CAD requirement without evidence, records candidate selection, fills generic Markdown drafts, keeps a failed portal attempt uncounted, records user-confirmed submission, archives documents, handles an equivalent repeat, records interview milestones, cancels a superseded follow-up, records an accepted offer and checks backups/summary. Final result:2actual synthetic submission records,1unique applied vacancy,1accepted offer,1withdrawn repeat and0active selection processes.

This is a **deterministic protocol simulation**, not an independent LLM assessment. It does not prove the agent's semantic matching, writing quality, future adherence to approval gates, current vacancy availability or hiring outcomes. No PDF/DOCX renderer, live browser, mailbox/calendar connector or actual employer portal was exercised. The file guard is a CPython test-process audit hook, not a hardened OS sandbox against hostile code.

Separately, the [offline agent pilot](docs/PILOT_REPORT.md) records this session's agent-authored assessment and drafts, explicit simulated candidate turns, inspected text and persisted result. Its final state is one fictional application to one unique vacancy, interview scheduled, zero accepted offers and six backups. It is a bounded self-evaluation, not an independent or live pilot.

## Release integrity

`release_files.json` names28public source files, including `QUICK_START.txt` and `docs/PILOT_REPORT.md`. The generated `package_manifest.json` hashes those source files. `SHA256SUMS` hashes all28sources plus the manifest; it excludes itself to avoid a circular hash. The ZIP includes those30files, and a separate `.zip.sha256` sidecar hashes the archive. No Git metadata, caches, private workspaces, pilot artifacts, prior bootstrap ZIPs or populated user trackers enter the archive. Generated files are regenerated after source/report changes. Checksums establish integrity, not identity or trust; no signing key is configured.

## Dependencies and remaining checks

- **Runtime:** Python3.10+ only for the optional tracker/release helpers. An agent may read `SKILL.md` without Python or native skills.
- **Development:** Git enables ignore/tracked-file tests; tests report skips if Git is absent. Native-skill YAML validation uses the host's skill tooling, not a kit runtime dependency.
- **CI:** The full matrix passed for rc.5; the later macOS jobs could not obtain hosted runners. Run the same matrix on the final rc.6 commit. GitHub-hosted CI depends on `actions/checkout@v4`, `actions/setup-python@v5` and host availability.
- **Live pilot:** The offline self-evaluation is complete. For a stable release, preferably conduct a separately authorised live pilot with synthetic or consented data using the intended agent and optional connectors/renderers. A labelled release candidate can be shared with those limitations disclosed.
- **Security boundary:** Deny-by-default Git rules reduce mistakes; deliberate force-adds, private text pasted into allowed files, hostile workspace owners or compromised tools remain outside that guarantee. Backups are private and unencrypted; retention is manual. Atomic-update guarantees assume cooperative writers and a trusted local filesystem.
- **Licensing:** MIT is included for the code, templates and workflow. Candidate documents are not included. Maintainer approval is still required before publication.
