# Changelog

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
