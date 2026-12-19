# Changelog

## 1.0.0-rc.9 — 19 December 2026

- Add a prominent **Applications per month** bar chart below the dashboard's main statistics, with the exact count for each calendar month and a year selector.
- Show the selected year's total and count applications with unknown submission dates separately. Keep the chosen year while live tracker updates arrive.
- Localise the chart in English, German and Arabic, including right-to-left rendering and a compact layout for narrow screens.
- Update the multilingual README and starter instructions. Verify historical, zero-count and undated applications, language switching and live updates in the browser.

## 1.0.0-rc.8 — 18 December 2026

### Live application dashboard

- Add a private browser dashboard powered by the existing local tracker. Open it with `workspace.py dashboard`. It refreshes every three seconds while running.
- Add English, German and Arabic interface languages, right-to-left Arabic, responsive layouts for wide and narrow browser windows, and print/PDF support.
- Show application counts, current outcomes, monthly submission history, pending ages, active selection processes and offers.
- Show upcoming interviews, deadlines and other saved actions alongside overdue, undated and held tasks.
- Add a searchable, paginated application register with combined status, month and **Follow-up sent** filters.
- Record confirmed follow-up sends as application-specific events, preserving application status independently. Display the latest known send date and follow-up coverage.
- Link recorded submitted CVs and motivation letters to downloadable document versions, checking their stored checksums when available.

### Setup and maintenance

- Extend the English, German and Arabic README, starter instructions and quick-start guide to explain the dashboard and sent follow-up tracking.
- Keep tracker schema 1.1 and existing update, restore and backup procedures. The dashboard reads current state and recovers when the tracker is restored.
- Add dashboard files to the public package allow-list and regenerate package integrity checks.
- Add tests for confirmed-send filtering, read-only updates, restoration, and version-checked document downloads. Verify the three-language interface and live refresh in a local browser.
- Use Intel macOS runners by default after recurring Apple Silicon runner allocation failures. Retain Apple Silicon as an option for manually triggered validation.

## 1.0.0-rc.7 — Unreleased

- Simplify the English, German and Arabic onboarding. Add a first CV interview for candidates who start without one.
- Offer optional inbox and calendar access at intake. Explain how to find new job replies and safely update or cancel an existing private reminder.
- Add the read-only `workspace.py next` view for overdue, upcoming, undated and held actions. Preserve tracker schema 1.1 and the existing summary output.
- Add a fictional demo with a first CV, a rejected application, a rescheduled interview and a temporary calendar failure.
- Save replies and pending calendar changes before advancing the inbox checkpoint. Verify old calendar changes before retrying an interrupted operation.

## 1.0.0-rc.6 — Unreleased

- Record the verified six-job rc.5 CI pass and the subsequent macOS hosted-runner capacity failure; do not claim remote validation of rc.6.
- Document a single-agent offline synthetic pilot, including unresolved eligibility, review-only drafts, duplicate receipts and scheduled-versus-completed interviews.
- Use forward slashes for Git's per-command safe.directory setting so release audits also work in Windows checkouts owned by a different account.
- Regenerate the public allow-list, package manifest and checksums; retain release-candidate status pending validation of the final revision.

## 1.0.0-rc.5 — Unreleased

- Add a prominent GitHub ZIP-download link and English, German and Arabic sections to the repository README.
- Explain both GitHub source downloads and shared release ZIPs without assuming a fixed extracted folder name.
- Keep generated ZIPs outside the tracked public source; no workflow behaviour changes.

## 1.0.0-rc.4 — Unreleased

- Add German and Arabic setup instructions, launch prompts and continuation examples alongside English in START_HERE.md.
- Include all three languages in QUICK_START.txt and link them from the README.
- Keep text checkout line endings at LF so release checksums remain consistent on Windows, Linux and macOS.
- Preserve candidate selection, explicit authorisation, private-workspace separation and tool-availability limits in each translation; workflow code is unchanged apart from release metadata.

## 1.0.0-rc.3 — Unreleased

- Add a standalone plain-text quick start for sharing alongside the ZIP and include it in the public repository and package.
- Align the launch instructions with the four-step setup; workflow behaviour is unchanged.

## 1.0.0-rc.2 — Unreleased

- Require an explicit original-application link and explanation for actual repeat submissions; reject accidental duplicate records across equivalent vacancies.
- Require attendance/acceptance events with relevant evidence, separate from submission provenance.
- Add explicit recovery from a validated backup when the current tracker is corrupt or missing; preserve damaged bytes and stale-write protection.
- Append private workspace Git exclusions even when user ignore rules already exist; document already tracked file limitations.
- Audit staged public-file contents as well as the working copy, with focused regression tests.
- Retain schema1.1 during prerelease; older rc.1 data may need deliberate repeat/milestone reconciliation, never invented evidence.

## 1.0.0-rc.1 — Unreleased

- Prepare the first public release candidate; no remote publication or tag.
- Preserve the candidate-led, evidence-based three-stage workflow and approval gates.
- Add public repository documentation, MIT licensing, generic templates and a deny-by-default public-file list.
- Enforce tracker schema1.1, linked events/actions, provenance and date rules.
- Resolve transitive equivalent vacancy IDs in unique-job counts; keep actual submissions distinct.
- Separate accepted offers from active selection processes.
- Add lock-protected compare-and-swap updates, byte-exact backups and atomic replacement.
- Add synthetic unit/integration tests, a clean-room scenario, CI matrix and release privacy/checksum checks.
- Legacy private bootstrap schema1.0 requires deliberate normalisation; no automatic migration or inferred evidence.

## Private bootstrap — 2026-11-29

Instruction-only starter and minimal tracker helper. Not a public open-source release.
