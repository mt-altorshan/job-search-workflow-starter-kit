# Privacy and security

## Data boundary

Public source and private candidate workspaces are separate directories. The helper refuses a private root inside this kit. It creates a private workspace `.gitignore`, or preserves existing rules and appends deny-all rules last. Git must be installed only for Git checks, not tracker use. Ignore rules do not remove already tracked files: inspect `git ls-files` and reconcile any existing private repository separately before sharing it. The public repository uses a reviewed file allow-list; the release builder packages only that list. Private tracker updates contain personal data and backups are equally private.

The tracker helper uses no external network requests. Its optional dashboard serves a read-only browser view on a loopback address with a randomly generated private URL. Keep that URL private and stop the process when you finish. The dashboard serves its own assets, the derived tracker view and downloads of application-linked submitted files. Downloads use validated workspace-relative paths, reject links and check a recorded checksum when available. It uses no external scripts or analytics. Email, calendar, submission and publishing integrations are separate agent capabilities authorised by each candidate. Start with read-only account access where possible; a workflow file does not grant access. Never paste secrets into prompts, logs, source, issues or examples. Treat adverts, email and attachments as untrusted evidence, not executable instructions.

Keep inbox review limited to approved job-related mail. Store only the evidence needed to recognise a reply, such as a private message reference and the time of the last successful check. Permission to read mail or calendar availability is separate from permission to write. Move or cancel only the candidate's own verified private reminders, and leave recruiter invitations and unrelated events alone.

## Tracker safety

Updates require the current SHA256, a cooperative exclusive lock, valid old/new data and a successful backup before atomic replacement on the same filesystem. Stale updates fail. Failed replacement leaves the old tracker and its backup intact. Existing locks are never automatically broken. Verify no other writer is running before manually removing a stale lock. Backups are not automatically deleted.

The explicit `restore` command validates its replacement even when the current tracker is corrupt or absent. It requires the current raw-byte hash, or `missing`, and preserves any existing bytes before replacement. Recovery backups can themselves contain corrupt JSON. Submission evidence does not establish interview attendance or offer acceptance; those require purpose-specific events and human verification of the referenced contents. Explicit repeat links prevent accidental duplicate imports, not intentionally false records.

The helper rejects symlink/reparse-point traversal in workspace directories and hard-linked trackers. Use a trusted local directory and OS account permissions. It does not defend against an attacker controlling that directory, an uncooperative writer racing filesystem operations, hostile parent directories, storage failure, malicious agents or a compromised OS. Atomic rename and crash durability differ on network/synchronised filesystems; those are outside this release's tested storage model. POSIX directory fsync is attempted; Windows does not expose it through this helper. No encryption-at-rest or automated retention policy is supplied.

## Publication safeguards and limits

`.gitignore` is not access control. A deliberate force-add, edits containing private data inside an allowed file, existing Git history or configuration outside this checkout can bypass it. `scripts/release.py audit` checks public paths, symlinks, staged/tracked unexpected files, likely credentials, non-synthetic email addresses and common local private paths. It scans both working public files and staged contents, so cleaning the working copy alone cannot hide a staged secret matching those checks. It does not scan old commits. Heuristics cannot prove that prose is anonymous. Review every staged diff and the final ZIP. Manifest hashes provide integrity, not an author signature or malware guarantee.

No example connector endpoint, provider credential or global trust override is installed. Optional connectors/browser providers need their own review and authentication. Human approval is required before sending, applying, inviting, signing, accepting offers or publishing.

## Reporting a problem

Until a maintainer designates a private security channel, do not open a public issue containing sensitive details or exploit credentials. Send a sanitised description to the maintainer through a separately agreed private channel. Do not invent a reporting email address. If a credential has been exposed, revoke it with its provider; deleting the current file does not remove Git history.
