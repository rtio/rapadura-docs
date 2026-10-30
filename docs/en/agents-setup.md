# Connecting your agent

Everything the CLI does, your agent can do, and it works with any agent: one
that runs commands in a terminal uses the CLI, one that speaks MCP connects
to rapadura's MCP server, on your computer or over the web. In every case
the agent acts **as you**: it sees only your sites and every action is
recorded under your name.

## The quickest way

Paste this into your agent. It reads the setup instructions, installs what
your environment allows, walks you through the GitHub sign-in and connects
itself:

```prompt
Set up rapadura for me by following https://agents.rapadura.net/docs/setup.md. Install the CLI if this environment allows it, help me sign in with GitHub and connect rapadura to this agent. When you are done, tell me who I am on rapadura and which sites I have.
```

It follows the steps below; you can also do them yourself. Ways 1 and 2
need the CLI installed and `rapadura login` done once
([Getting started](getting-started.md)); the third needs nothing installed.

## 1. Let the agent use the CLI

If your agent runs commands on your computer (Claude Code, Codex CLI, Cursor
in agent mode), the installed and logged-in CLI is enough. Ask in plain
language:

```prompt
Publish the ./dist folder as the meetup-sobral hotsite on rapadura, create it if needed, and tell me the address.
```

The agent will run something like
`rapadura publish ./dist --site meetup-sobral --create --json` and read the
receipt. To teach it once and for all, point it at the skill file:
<https://agents.rapadura.net/skill.md>. In Claude Code, for example, save it
as `.claude/skills/rapadura/SKILL.md` in the project.

## 2. Local MCP tools (recommended)

The CLI is itself an MCP server. Register it once and the agent gets the
`publish_site`, `list_sites`, `rollback_site` tools and friends, with direct
upload of folders from your disk.

**Claude Code**

```sh
claude mcp add --scope user rapadura -- rapadura mcp
```

`--scope user` makes it available in every project; leave it out to limit
it to the current one.

`rapadura mcp` does not use your login token: the first time it starts it
asks the gateway for an agent token of its own (named `mcp:<hostname>`, all
your apps, every action an agent may hold, 30 days), keeps it beside your
login and renews it a day before it ends. `rapadura agent list` shows it,
`rapadura agent revoke` or `rapadura logout` ends it. A `rapadura` older
than 0.17 gets `426 client_outdated` until you upgrade.

**Cursor** (in `~/.cursor/mcp.json` or the project's `.cursor/mcp.json`)

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

**Codex CLI** (in `~/.codex/config.toml`)

```toml
[mcp_servers.rapadura]
command = "rapadura"
args = ["mcp"]
```

**Claude Desktop** (in `claude_desktop_config.json`)

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

**VS Code** (`.vscode/mcp.json` in the workspace, or **MCP: Add Server** for
your user profile)

```json
{ "servers": { "rapadura": { "type": "stdio", "command": "rapadura", "args": ["mcp"] } } }
```

**Gemini CLI** (`~/.gemini/settings.json`) and **Windsurf**
(`~/.codeium/windsurf/mcp_config.json`) use the same block as Cursor and
Claude Desktop. **Any other MCP client**: a stdio server with the command
`rapadura` and the argument `mcp`.

If the agent cannot find the command, use the full path
(`~/.local/bin/rapadura`).

## 3. Hosted MCP (nothing to install)

For agents that run away from your computer, the gateway speaks MCP over
HTTP at `https://agents.rapadura.net/mcp`. You sign in either through the
browser (OAuth, the way claude.ai works) or with the token `rapadura login`
stores.

**claude.ai and Claude Desktop (custom connector)**

1. In claude.ai open **Settings → Connectors** and choose **Add custom
   connector**.
2. Name it `rapadura` and enter the URL `https://agents.rapadura.net/mcp`.
   Leave the advanced OAuth client id and secret empty: the connector
   registers itself with the gateway.
3. Click **Add**, then **Connect**. A rapadura page opens: sign in with
   GitHub (the same invitation as the CLI applies) and press **Approve**.
4. Back in claude.ai, enable the connector in a chat and ask away. Claude
   Desktop shows the same connectors once you are signed in to claude.ai.

The approval creates a token named `oauth:Claude` that you can see, and
cut off, on your page <https://agents.rapadura.net/me> (the owner also sees
it in `rapadura admin tokens`); disconnecting the connector in claude.ai
revokes it too. It renews itself
for up to 90 days without asking you again. Each renewal uses its refresh
token once: when the same refresh token comes back after it was used,
even at the same moment (a copy of it in other hands), the gateway ends
that connection, and you connect it again. Nothing is granted to the
connector that your own CLI login could not do, and every action is logged
under your name.

**Claude Code**

Add the server without a header and sign in through the browser:

```sh
claude mcp add --transport http rapadura https://agents.rapadura.net/mcp
```

Then, inside Claude Code, run `/mcp`, pick `rapadura` and follow the sign-in
link. Or skip the browser and pass a token made for the agent
(`rapadura agent create --name claude-code`; the endpoint refuses your login
token with `agent_token_required`):

```sh
claude mcp add --transport http rapadura https://agents.rapadura.net/mcp \
  --header "Authorization: Bearer YOUR_TOKEN"
```

On this lane the gateway cannot read your disk: `publish_site` takes the
files inline (`files: [{path, content}]`). It suits an agent that writes the
HTML on the spot.

The browser sign-in needs the gateway's GitHub OAuth app to be configured
for the web (the owner sets `RAPADURA_GITHUB_CLIENT_SECRET`, as for the
approvals page). Without it the sign-in page answers 503 and says so; the
token header keeps working.

## What the tools do

| tool | purpose |
|---|---|
| `whoami` | who is signed in, role, scopes, and your own overview: sites, machines and agents, recent actions and refusals, requests |
| `list_zones` | available domains, reserved names, limits |
| `list_sites`, `show_site` | your hotsites and their state |
| `create_site` | reserve an address without publishing anything |
| `publish_site` | publish a folder (local) or inline files (hosted); `create=true` creates first |
| `list_versions`, `rollback_site` | history and rollback |
| `delete_site` | take offline; the agent should confirm with you first |
| `restore_site` | bring a deleted site back online |
| `request_domain`, `list_approvals` | ask the owner to map a custom domain to a static site, and follow the request |
| `list_domains`, `remove_domain` | the custom domains attached to a static site, and detaching one at once (no approval; the agent should confirm with you first) |
| `show_limits` | your limits, what you use of them (sites, storage, changes in flight, uploads, builds) and what is reserved; 0 is no limit |
| `plan_change` | what a change would be before you make it: the plan and its digest, whether it waits for a person and why, what it holds under and what cannot be undone; nothing is stored ([Plans](plans.md)) |
| `site_logs` | last lines of the access log |
| `list_apps`, `artisan` | the Laravel apps you may operate (the community site is `suite`) and an `artisan` command on one, within the policy |

Every write returns a **receipt** read back from the server: address,
version, what changed, warnings. Ask the agent for the address and the
version, not just "done".

## Prompts to try

Once connected, start with one of these. More examples, with the commands
the agent will run, are in [Recipes: static sites](recipes-static.md)
and [Laravel apps](laravel.md#prompts-to-try).

```prompt
Who am I on rapadura, and which sites do I have? Show each one's address and version.
```

```prompt
What did my agents do on rapadura in the last 30 days, was anything refused, and which machines and agents hold a token in my name?
```

```prompt
Build a hotsite for the November PHP Sobral meetup (date, venue, topic and a sign-up link), publish it on rapadura as meetup-sobral-nov and tell me the address.
```
