# Job Search Workflow Starter Kit

A portable, human-in-the-loop workflow for a candidate and their AI agent. Read a CV, ask focused questions, screen real jobs against evidence, prepare selected applications, and keep a trustworthy tracker.

**Release candidate: `1.0.0-rc.4`. Nothing is submitted, sent or published automatically.** This is a playbook plus a small local tracker helper, not a hosted service or an autonomous application bot. No paid API, Python library, account connector or native skill support is required to read the workflow.

## Start in five minutes

For four simple setup steps in **English, Deutsch or العربية**, read [QUICK_START.txt](QUICK_START.txt). You can also send that file alongside the ZIP. [START_HERE.md](START_HERE.md) includes a launch prompt and continuation examples in all three languages.

1. Read [START_HERE.md](START_HERE.md).
2. Give your agent [SKILL.md](SKILL.md) and your own CV in a **separate private workspace**.
3. Let it assess the evidence and ask questions before searching. Choose jobs before it prepares documents. Submit applications yourself, then tell it what you actually sent.

The single `SKILL.md` remains usable by an agent without native skills. The full folder adds templates, tracker tools and documentation. Optional live browsing, email and calendar access depend on your agent's capabilities and your permission.

## Optional tracker helper

Python 3.10+; standard library only. From this repository, choose a workspace **outside the repository**:

```text
python scripts/workspace.py init --root /path/to/private-job-search
python scripts/workspace.py validate --root /path/to/private-job-search
python scripts/workspace.py summary --root /path/to/private-job-search
```

On Windows use `py -3` and a path such as `"$HOME\Documents\MyJobSearchPrivate"`; on Linux/macOS use `python3` and `"$HOME/MyJobSearchPrivate"`. The helper refuses to initialise candidate data inside this public kit. It preserves candidate files and creates or appends deny-by-default workspace `.gitignore` rules while retaining existing rules. Already tracked files need separate Git review; ignore rules do not untrack them. It never accesses email or the network.

For updates, prepare a complete schema-valid replacement JSON in the private workspace. Read the current SHA256 using `validate`, then:

```text
python scripts/workspace.py update --root /path/to/private-job-search --input /path/to/private-job-search/replacement.json --expected-sha256 CURRENT_SHA256
```

An update validates first, locks cooperating writers, checks the expected digest, writes a byte-exact backup, and atomically replaces the tracker. Stale input or a failed backup aborts. The separate `restore` command recovers a corrupt or missing current tracker from a validated backup while preserving existing damaged bytes. See [schema and recovery](docs/TRACKER_SCHEMA.md), including the stricter rc.2 reconciliation checks. Legacy bootstrap schema1.0 is not silently migrated.

## What stays under human control

- Which roles to pursue and which factual/personal claims to use.
- Application submission, messages, invitations, signatures and offer decisions.
- Account access, calendar writes, file deletion and publishing.

Receipts are not interview invitations; prepared files and failed portals are not applications. Equivalent vacancies share one unique-job identity. Further submissions need an explicit `repeat_of` link and explanation, so importing the same application under a new ID does not silently increase the count. Accepted offers and completed interviews need their own evidenced milestone events; a submission confirmation cannot establish either. Salary estimates and missing evidence remain labelled.

## Repository contents

```text
SKILL.md                 compact agent instructions, usable alone
START_HERE.md            copy-and-paste launch prompt
scripts/workspace.py     validation, summaries, atomic updates and backups
scripts/release.py       public-file audit, checksums and release archive
templates/               generic CV, letter and email templates
tests/                   unit tests and an offline fictional-candidate journey
tests/fixtures/          explicitly synthetic input only
docs/                    installation, schema, workflow and security details
.github/workflows/       CI checks; no publication job
```

## Privacy by default

The repository `.gitignore` ignores **everything except named public files**. Candidate CVs, certificates, generated applications, populated trackers, email exports, tokens and browser profiles are not on that list. Release packaging uses the same explicit public-file list and refuses symlinks. A release audit also checks tracked paths and likely secret/private-content patterns in both public working files and staged versions.

This is defence against accidents, not a guarantee against deliberate `git add -f`, sensitive text pasted into an allowed source file, malicious tools or a compromised account. Review the staged diff and archive before any public release. Never commit candidate data even in bug reports. See [SECURITY.md](SECURITY.md).

## Development and release checks

```text
python -I -m unittest discover -s tests -v
python scripts/release.py audit
python scripts/release.py build --output /path/outside/repository/releases
python scripts/release.py verify
```

The clean-room runner copies only public source files into a temporary directory, uses a fictional candidate, blocks network/subprocess access in its scenario process, and rejects reads outside the clean test/runtime roots:

```text
python scripts/clean_room.py
```

It exercises intake evidence, research, selection, review drafts, simulated user-confirmed submission, reconciliation, equivalence, interview/offer/closure events, follow-up suppression and backups. It does **not** prove that an LLM reasons correctly, that live jobs are open, that credentials work or that PDF layout is correct. Those require a separately authorised live pilot.

CI defines Windows, Ubuntu and macOS tests on Python3.10 and3.12. Defining that matrix does not mean its remote runs have happened. See [RELEASE_REPORT.md](RELEASE_REPORT.md) for actual local results and limitations.

## Installation and configuration

[Cross-platform Codex setup and optional capabilities](docs/INSTALLATION.md). Do not copy your credentials, browser profile or personal `config.toml` into this repository. This project is independent and is not an OpenAI product.

## Contributing and licence

[CONTRIBUTING.md](CONTRIBUTING.md) describes synthetic-only tests and the release checklist. Code, templates and instructions are licensed under [MIT](LICENSE). Candidate documents remain their owners' data and are not covered or redistributed by this repository's licence.
