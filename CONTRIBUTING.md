# Contributing

Keep this one compact skill plus focused supporting resources. Preserve candidate choice, provenance, eligibility screening, honest document claims and separate prepared/submitted/interview/offer states.

Use fictional data only. Never attach a real CV, tracker, recruiter message, personal address, credential, access token, calendar export, screenshot with identifiers or browser session. Reproduce issues using the synthetic fixture and `example.test` addresses. Sensitive reports follow [SECURITY.md](SECURITY.md), not a public issue.

Before a change:

1. Work in a public-source checkout; put all candidate work outside it.
2. Add meaningful unit tests for behaviour and failure paths. No live accounts or network calls in tests.
3. Run the commands in README, including the clean-room scenario.
4. If a public file is added, add its exact path to `release_files.json`, then run `python scripts/release.py ignore` to regenerate `.gitignore`. Do not relax the default to broad wildcards.
5. Update schema/workflow documentation and CHANGELOG when behaviour changes.
6. Inspect the staged file list and diff; regenerate manifest/checksums last with the release builder and run `verify`.

Release preparation never authorises `git push`, a GitHub release, a package upload or publishing candidate data. The maintainer reviews the final source, licence and report, then explicitly authorises publication. This repository has no publication automation.
