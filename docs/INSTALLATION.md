# Installation and optional capabilities

Start by giving your assistant `SKILL.md` and using the prompt in [START_HERE.md](../START_HERE.md). Share your CV or let the assistant interview you and draft one. A text-only assistant can do this and prepare drafts. Email, calendar and web access depend on the tools you choose to connect.

## Codex on Windows

Install Codex CLI using the [official CLI instructions](https://learn.chatgpt.com/docs/cli) for your platform, then sign in using a supported account. One supported package-manager route is `npm install -g @openai/codex`, using a supported Node/npm installation. Check the current official requirements; do not run third-party installers supplied by this repository. A desktop/IDE installation can use the same instruction file without this CLI route. [Official source repository](https://github.com/openai/codex).

Download and extract the [kit ZIP](https://github.com/mt-altorshan/job-search-workflow-starter-kit/archive/refs/heads/main.zip) to a folder separate from candidate documents. Use that clean extracted folder for installation. In PowerShell, from that kit folder:

```powershell
py -3 scripts/workspace.py init --root "$HOME\Documents\MyJobSearchPrivate"
py -3 scripts/workspace.py summary --root "$HOME\Documents\MyJobSearchPrivate"
py -3 scripts/workspace.py next --root "$HOME\Documents\MyJobSearchPrivate"
py -3 scripts/workspace.py dashboard --root "$HOME\Documents\MyJobSearchPrivate"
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
python3 scripts/workspace.py next --root "$HOME/MyJobSearchPrivate"
python3 scripts/workspace.py dashboard --root "$HOME/MyJobSearchPrivate"
```

Optional native skill installation, from this kit's root:

```sh
destination="$HOME/.agents/skills/job-search-workflow"
test ! -e "$destination" || { echo 'Review the existing installation first'; exit 1; }
mkdir -p "$HOME/.agents/skills"
cp -R . "$destination"
```

Current official documentation describes user skills under `$HOME/.agents/skills` and repo skills under `.agents/skills`. Older managed clients may have different locations; use their documented installer or supply the file directly. Do not copy a populated private workspace into a skill folder. [Official skill documentation](https://learn.chatgpt.com/docs/build-skills).

## Live application dashboard

The `dashboard` command opens your default browser. Use the language selector for English, Deutsch or العربية. It shows application totals, current statuses, the next week's saved actions, pending ages, offers and a searchable application list. The **Applications per month** chart shows the confirmed submission count for every month and lets you select a year. Unknown submission dates are counted separately. Filter the application list by status, month or **Follow-up sent**.

Keep the terminal running while you use the dashboard. It checks the tracker every three seconds and preserves the selected language and filters when records change. To stop it, close the terminal or press Ctrl+C. If the browser does not open, copy the printed local URL into it. Add `--no-browser` to print the URL only, or `--language en`, `--language de` or `--language ar` to choose the starting language.

The dashboard uses the local JSON tracker and standard Python, with the browser as the interface. It serves a read-only view over a private loopback address. Open **Submitted files** in an application row to download its recorded document versions. If a recorded file is missing or its stored checksum no longer matches, the download fails. Email and calendar updates still come from the assistant and the replies you provide.

## Configuration

The private `profile/preferences.json` starts unconfirmed and contains language, timezone, preferences, evidence and open-question fields. Fill it during candidate onboarding. Set location/commute, work authorisation, salary/hours, contract, office/travel/on-call limits, exclusions, CV reference, certificate order and preferred follow-up day. None is inherited from the original creator. The helper validates the tracker; it does not certify candidate preferences or credentials.

Use normal host permissions. Keep the private root outside the public kit and avoid launching agents with unnecessarily broad home-directory access. No account configuration or credentials belong in Git.

## Browser, email and calendar

Live employer-advert verification needs a browsing capability. Existing browser access in one AI product does not transfer with this kit. Use the host's supported browser tool or a separately reviewed integration; never copy cookies, browser profiles, debug-port credentials or session exports into the kit.

For mailbox/calendar work, connect a provider through your host's supported app/plugin or an authorised MCP server. Scope access narrowly and review the provider. Codex exposes MCP management through `codex mcp list`, `codex mcp --help`, and OAuth login for configured servers. This kit intentionally supplies no guessed Gmail/Calendar endpoint, credential or provider-specific configuration. [Official MCP documentation](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).

During intake, the assistant offers optional email and calendar access. Start with reading job-related replies and checking calendar availability within a scope you choose. To create, reschedule or cancel your own private reminders in Google Calendar, connect the calendar and give explicit permission for those changes. Drafts can stay local, and you can paste replies and enter suggested reminders yourself. New message checks happen while you use the assistant unless you set up an authorised background check separately.

Optional PDF/DOCX generation and visual review require separate rendering tools. See the [release report](../RELEASE_REPORT.md) for what has been tested on the current revision and on GitHub.
