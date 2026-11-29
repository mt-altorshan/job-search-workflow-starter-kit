# Installation and optional capabilities

The workflow is agent-neutral: attach `SKILL.md` and your own CV, then use the prompt in `START_HERE.md`. A text-only agent can start intake and drafting; it must disclose unavailable browsing, rendering or account tools. No connector or autonomous submission service is included.

## Codex on Windows

Install Codex CLI using the [official CLI instructions](https://learn.chatgpt.com/docs/cli) for your platform, then sign in using a supported account. One supported package-manager route is `npm install -g @openai/codex`, using a supported Node/npm installation. Check the current official requirements; do not run third-party installers supplied by this repository. A desktop/IDE installation can use the same instruction file without this CLI route. [Official source repository](https://github.com/openai/codex).

Download/extract the verified release ZIP to a public-source folder, separate from candidate documents. Use that clean extracted folder for skill installation, not a working checkout containing ignored files or Git metadata. In PowerShell, from that kit folder:

```powershell
py -3 scripts/workspace.py init --root "$HOME\Documents\MyJobSearchPrivate"
py -3 scripts/workspace.py summary --root "$HOME\Documents\MyJobSearchPrivate"
```

To enable native local skill discovery, copy the entire kit folder to a **new, non-existing** user skill folder. The `Copy-Item` destination below must not already contain another installation:

```powershell
$skillDestination = Join-Path $HOME '.agents\skills\job-search-workflow'
if (Test-Path -LiteralPath $skillDestination) { throw 'Choose a new destination or review the existing installation first.' }
New-Item -ItemType Directory -Force -Path (Split-Path $skillDestination) | Out-Null
Copy-Item -LiteralPath . -Destination $skillDestination -Recurse
```

Launch Codex in the private workspace and invoke `$job-search-workflow`. If the skill is not discovered, follow the current official skill-discovery guidance or provide `SKILL.md` explicitly. This project does not change global configuration, disable a sandbox or install hooks automatically.

## Codex on Linux and macOS

Use the [official CLI installation](https://learn.chatgpt.com/docs/cli), or your existing supported Codex app/IDE surface. With Python3.10+ available:

```sh
python3 scripts/workspace.py init --root "$HOME/MyJobSearchPrivate"
python3 scripts/workspace.py summary --root "$HOME/MyJobSearchPrivate"
```

Optional native skill installation, from this kit's root:

```sh
destination="$HOME/.agents/skills/job-search-workflow"
test ! -e "$destination" || { echo 'Review the existing installation first'; exit 1; }
mkdir -p "$HOME/.agents/skills"
cp -R . "$destination"
```

Current official documentation describes user skills under `$HOME/.agents/skills` and repo skills under `.agents/skills`. Older managed clients may have different locations; use their documented installer or supply the file directly. Do not copy a populated private workspace into a skill folder. [Official skill documentation](https://learn.chatgpt.com/docs/build-skills).

## Configuration

The private `profile/preferences.json` starts unconfirmed and contains language, timezone, preferences, evidence and open-question fields. Fill it during candidate onboarding. Set location/commute, work authorisation, salary/hours, contract, office/travel/on-call limits, exclusions, CV reference, certificate order and preferred follow-up day. None is inherited from the original creator. The helper validates the tracker; it does not certify candidate preferences or credentials.

Use normal host permissions. Keep the private root outside the public kit and avoid launching agents with unnecessarily broad home-directory access. No account configuration or credentials belong in Git.

## Browser, email and calendar

Live employer-advert verification needs a browsing capability. Existing browser access in one AI product does not transfer with this kit. Use the host's supported browser tool or a separately reviewed integration; never copy cookies, browser profiles, debug-port credentials or session exports into the kit.

For mailbox/calendar work, connect a provider through your host's supported app/plugin or an authorised MCP server. Scope access narrowly and review the provider. Codex exposes MCP management through `codex mcp list`, `codex mcp --help`, and OAuth login for configured servers. This kit intentionally supplies no guessed Gmail/Calendar endpoint, credential or provider-specific configuration. [Official MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).

Read-only access supports inbox review. Drafting/sending, inviting attendees, deleting email and calendar writes are separate capabilities and require explicit candidate authorisation. If unavailable, generate local unsent drafts and clearly label reminders as proposed rather than created. Optional PDF/DOCX generation and rendering tools must also be installed/available separately; plain Markdown templates do not themselves produce verified PDFs.

Documentation checked29November2026. Windows behaviour is locally tested; the Linux/macOS CI matrix is supplied but its remote results remain unverified until GitHub Actions runs.
