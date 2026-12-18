# Tracker schema 1.1

`scripts/workspace.py validate` is the executable contract. JSON objects reject unknown fields except the explicitly open `event.details` object. All fields listed as required must exist; nullable fields still need their key. IDs are nonempty strings, unique within their collection. Lists must be lists, not strings or objects. Evidence is structural provenance, not automatic proof that its contents are true.

## Common types

- **date:** exact `YYYY-MM-DD`, a valid calendar date.
- **timestamp:** `YYYY-MM-DDTHH:MM:SS[.fraction]Z` or an explicit `+/-HH:MM` offset. Naive timestamps are rejected.
- **date/time:** either of the above.
- **evidence:** list of objects with required `type`, `source`, `date`; optional `note`. `source` is a nonempty reference to a file/page, candidate statement, portal or message. `date` is date/time or null. Types: `document`, `candidate_confirmation`, `employer_email`, `sent_email`, `portal`, `calendar`, `interview_notes`, `signed_document`. Evidence is nonempty except a requirement's not-yet-evidenced list.
- **file list:** objects with `path`, `sha256`, `version`. Path is relative to the private workspace, uses `/`, and has no empty/`.`/`..` segments, drive prefix or backslash. SHA256 is lowercase64hex or null; version is nonempty text or null. The validator checks representation, not actual file bytes; verify those separately before claiming a submitted version.
- **pay:** null or an object with `minimum`, `maximum` (nonnegative finite numbers or null), `currency` (three uppercase letters), `basis` (`published`, `estimated`, `candidate_entered`, `employer_offer`) and nonempty `source`. Minimum cannot exceed maximum. Use annual guaranteed gross at documented hours; record variable pay separately in notes. A numeric salary is never automatically an offer.

## Root

Exactly: `schema_version` (`"1.1"`), `updated_at` (timestamp or null), `vacancies`, `applications`, `events`, `actions` (arrays). Duplicate JSON keys, nonfinite numbers and inputs over8MiB are rejected. UTF-8 and UTF-8 with BOM are accepted; output is UTF-8.

## Vacancy

Required: `id`, `employer`, `title`, `reference` (text/null), `worksite`, `url`, `equivalent_ids`, `checked_at` (date/time/null), `requirements`, `eligibility`, `decision`.

Employer/title/worksite are nonempty text. URL must be HTTP(S) with a host and without embedded credentials. `equivalent_ids` is a unique array of existing internal vacancy IDs. Explicit links are undirected and transitive; cycles do not double-count jobs. Unknown equivalent IDs fail validation. Only link roles after verifying they are the same opportunity; matching titles alone is insufficient.

Requirements contain `text`, `level` (`mandatory`/`desirable`) and `evidence`. Eligibility: `unreviewed`, `recommend`, `clarify`, `drop`. Decision: `shown`, `selected`, `prepared`, `skipped`, `unavailable`. A recommendation needs a check date, at least one mandatory requirement and evidence for each mandatory requirement. This validates the recorded decision, not live availability or personal willingness.

Optional: `working_model`, `contract`, `travel`, `notes` (text/null); `weekly_hours` (number greater than0 and no more than168, or null); `salary` (pay); `prepared_files` (file list).

## Application

Required: `id`, `vacancy_id`, `submitted_at`, `date_precision`, `evidence`, `status`, `status_at`, `channel`, `submitted_files`.

Vacancy must exist. Submission precision is `day` (date only), `timestamp` (offset required), or `unknown` (`submitted_at` must be null). Unknown recovered dates remain outside dated cohorts. `status_at` is date/time; channel is nonempty text; evidence is nonempty. Empty submitted-files array means the uploaded versions are unknown, not that there were no attachments.

Statuses: `pending`, `preliminary_positive`, `interview_invited`, `interview_scheduled`, `interview_completed`, `offer_received`, `offer_accepted`, `rejected`, `withdrawn`, `closed_other`. Application `evidence` records submission provenance. It cannot establish attendance or acceptance: those two current statuses require a matching, application-linked event of the same type with milestone-specific evidence. Retain chronology in events when the current state changes.

Optional: `submitted_location`, `contact`, `notes` (text/null), `salary` (pay), `employer_deadline` (date/time/null), `repeat_of` (original application ID).

There is one original application record per canonical equivalent-vacancy group. A genuine further submission must explicitly set `repeat_of` to that original application's ID and provide nonempty `notes` explaining the actual repeat. A repeat cannot point to itself, another repeat or a different vacancy group. Array order does not matter. Two records with new IDs alone are rejected as possible duplicates, including when they reference different equivalent vacancy IDs. This is a deliberate human reconciliation gate, not automatic proof that the submissions occurred. Match receipts first; do not mark duplicate imports as repeats to bypass it. Same-day or unknown-date repeats remain valid when explicitly confirmed.

## Event

Required: `id`, `application_id` (text/null), `vacancy_id` (text/null), `type` (nonempty text), `occurred_at` (date/time/null), `recorded_at` (timestamp), `evidence`, `details` (JSON object).

At least one valid application or vacancy link is required: unlinked events are orphans and fail. If both links are supplied, their canonical vacancy must agree. Recommended types include `shown`, `selected`, `documents_prepared`, `submission_confirmed`, `followup_sent`, `interview_invited`, `interview_completed`, `offer_received`, `offer_accepted`, `rejected`, `portal_failed`. An event alone does not add an application.

Record `followup_sent` with the actual application ID, the send date/time (or null if unknown), and evidence from the Sent message (`sent_email`) or explicit candidate confirmation (`candidate_confirmation`). Each event represents one actual send. On retry or inbox review, reconcile existing event and message IDs before adding a new event. Preserve application status separately. The dashboard recognises `followup_sent` and the existing spelling `follow_up_sent` when they have an application link and the specified evidence.

An `interview_completed` event needs a non-null `application_id` and candidate-confirmation or interview-notes evidence about attendance. An `offer_accepted` event needs a non-null `application_id` and candidate-confirmation, Sent-email or signed-document evidence about acceptance. A submission confirmation, interview calendar entry or offer letter alone is insufficient. Evidence is a provenance reference; the agent and candidate must still read it and verify its meaning. The validator does not interpret message contents or determine legal obligations.

## Action

Required: `id`, `application_id` (text/null), `vacancy_id` (text/null), `kind`, `owner`, `due_at` (date/time/null), `timezone` (text/null), `state`, `reason`, `constraints` (array of nonempty text), `draft_path` (relative path/null), `calendar_id` (text/null).

Links follow the event rules. Kind/owner/reason are nonempty text. A dated action needs a timezone string, normally IANA; the helper does not ship a timezone database or validate that a named zone exists. State: `pending`, `hold`, `done`, `cancelled`, `superseded`. A calendar ID is recorded only after a verified calendar write. No action triggers an external message automatically.

## Counting

Applications count reconciled submission records, not vacancies or events. Unique applied vacancies use explicit equivalence classes. Keep confirmed repeats as separate records with `repeat_of` and explanatory notes. Do not merge solely on employer, title or date. Active selection includes pending and the five active positive states; `offer_accepted` is separate and excluded from both active metrics. Rejected/withdrawn/other-closed states are separate. Historical invitations/offers remain events even after rejection; a current-state summary is not a historical conversion funnel.

## What needs attention

Run `python scripts/workspace.py next --root /path/to/private-job-search` for a read-only list of your saved actions. It shows overdue and today's work, upcoming items, actions without dates, and items on hold. Completed, cancelled and superseded actions stay in the tracker history.

Run `python scripts/workspace.py dashboard --root /path/to/private-job-search` for a browser dashboard of the same tracker. It refreshes every three seconds while open, including after a successful update or restore. The Follow-up sent filter uses confirmed send events and can be combined with application status, submission month and search.

The default window is seven calendar days including today. Use `--as-of YYYY-MM-DD` to choose a review date, `--days` to change the window, and `--json` if another tool needs the results. A timestamp is grouped by the local date written in the record. The report shows its original time, offset and recorded time zone. The command reads the tracker only. Email and calendar updates come from your assistant or the replies you give it.

Keep the last successful inbox check and calendar change history in private workspace notes. A new job-related reply can use an application-linked event with a message ID in `details`. Save these events and any pending calendar actions before advancing the inbox checkpoint. If the checkpoint save fails, stable message IDs let the assistant recheck the same window safely. Keep superseded drafts and cancelled reminders in history. If calendar work is interrupted, keep the original event reference and verify its current state before retrying.

## Updates and recovery

Use a private local workspace, outside the kit checkout. Run `validate` to get the current SHA256. Write a complete replacement JSON, then run `update --input ... --expected-sha256 ...`. Only schema-valid old/new data is accepted. A `.tracker.lock` prevents cooperating concurrent writers; a mismatched SHA fails rather than overwriting newer work. An exclusive byte-exact backup is saved before same-directory atomic replacement. Failed backups or replacement leave the old tracker intact. Updates set `updated_at` themselves.

On failure, inspect the error and re-read the tracker; do not retry blindly. A crash can leave a lock or temporary file. Confirm no writer is active before removing a stale lock. Keep backups private. No backup pruning occurs.

For explicit recovery, use `restore`, not `init`. Select a known-good backup and review its date/content before restoring:

```text
python scripts/workspace.py restore --root /path/to/private-job-search --input /path/to/private-job-search/tracker/backups/SELECTED.json --expected-sha256 CURRENT_RAW_SHA256
```

Recovery validates the selected backup but does not require valid current JSON. If the current tracker is corrupt, obtain its raw byte hash using PowerShell `(Get-FileHash -LiteralPath 'PATH/TO/tracker.json' -Algorithm SHA256).Hash.ToLower()` or `sha256sum` (Linux) / `shasum -a 256` (macOS). If it is missing, pass the literal `missing` instead of a hash. A mismatch aborts. The current bytes, even if corrupt, are preserved in a `*-pre-restore.json` backup before replacement; no current-file backup is created when the file was absent. A pre-restore file may be invalid JSON and must not be assumed to be a usable recovery source. Recovery sets a fresh `updated_at`; the selected backup remains unchanged. Ordinary `update` continues to reject corrupt current data.

The unreleased rc.2 keeps schema1.1 but tightens reconciliation: older rc.1 records with multiple submissions need explicit repeat links/notes, and accepted/completed statuses need their actual milestone events. Review a copy and preserve the original; never invent evidence simply to pass validation.

Bootstrap1.0 accepted incomplete records. Do not just change its version string. Preserve the original, map required fields with actual evidence, leave unknown dates null with precision `unknown`, resolve IDs and validate a separate replacement before adoption. Existing external spreadsheets need not migrate at all; preserve their established source of truth.
