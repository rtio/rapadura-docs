# rapadura: hotsites for the community

**rapadura** publishes static hotsites to addresses like
`https://meetup-sobral.rapadura.net` or `https://php-sobral-2026.phpcomrapadura.org`
and looks after them afterwards: versions, rollback, logs. It also operates
the community's Laravel site, phpcomrapadura.org. It is built to be used from the terminal
**or by your AI agent** (Claude Code, Cursor, Codex, Claude Desktop,
claude.ai).

Prefer to watch first? This three-minute film shows what you can ask your
agent to do on rapadura.

<figure class="film" id="film" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-en-2.jpg" aria-label="rapadura: Just ask." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--radius);background:#000">
<source src="../media/rapadura-en-2.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-en-2.vtt" srclang="en" label="English">
<a href="../media/rapadura-en-2.mp4">Download the film (MP4, 28 MB, 3 min)</a>
</video>
</figure>

**I want to…**

- [Connect an agent](agents-setup.md) with its own credential.
- [Understand ownership and access](agents-setup.md#ownership-and-permissions).
- [Publish a site](getting-started.md#4-publish) and [follow its operation](operations.md#following-a-change).
- [Review an agent's proposed change](apps.md#your-agents-and-your-secrets) before deciding as a person.
- [Manage app configuration](apps.md#variables-and-secrets).
- [Recover from a refused or uncertain change](troubleshooting.md).
- [Preview a change's exact plan](plans.md) or use [API examples](api-examples.md).

The task guides include **Copy prompt** examples for your agent. You can
copy one without expanding its text. Human-only tasks give the agent a
supporting role: inspect and explain, then let you decide or enter secrets.

## Three steps

1. **Install the CLI**

   ```sh
   curl -fsSL https://agents.rapadura.net/install.sh | sh
   ```

2. **Sign in with GitHub** (invite from the administrator required)

   ```sh
   rapadura login
   ```

3. **Publish a folder that has an `index.html`**

   ```sh
   rapadura publish ./my-site --site meetup-sobral --create --title "Meetup Sobral"
   ```

   Seconds later the site is live at `https://meetup-sobral.rapadura.net`.

Want your agent to do it for you? See [Connecting your agent](agents-setup.md).

## What you get

- **Your own address with automatic HTTPS** under `rapadura.net` or `phpcomrapadura.org`.
- **Immutable versions.** Every publish is a version with its own address;
  rolling back is one command, and so is bringing back a deleted site.
- **Your event's domain**, like `www.myevent.com.br`, mapped to a hotsite
  once the owner approves.
- **Your own app** (Laravel, PHP or Node) in a container of its own, with
  secrets your agent never sees.
- **`artisan` on the community site**, through your agent, without SSH.
- **No server to look after.** You never touch a machine, only the CLI.
- **Secure by default.** GitHub login, one revocable token per machine, and
  your agent only sees your own sites.
- **Built for agents.** Every command has `--json`, errors carry stable codes,
  and the same operations exist as MCP tools.

## Where to go

- [Getting started](getting-started.md): install, sign in, publish, update, roll back.
- [Connecting your agent](agents-setup.md): Claude Code, Cursor, Codex and hosted MCP.
- [Recipes: static sites](recipes-static.md): plain HTML, Astro and other generators, redirects, GitHub Actions.
- Recipe gallery: a docs build made with `rapadura docs build --recipes recipes` adds a searchable catalog of recipes (`recipes.html`, with the raw index at `recipes/index.json`) to the menu. A recipe is a starting point, not a promise: its maturity and limits are on its card.
- [Laravel apps](laravel.md): artisan on the community site (phpcomrapadura.org) without SSH.
- [Apps](apps.md): your own PHP, Laravel or Node app in a container of its own, published like a hotsite.
- [Rules and limits](rules.md): what can go in a site, names, sizes, security.
- [Troubleshooting](troubleshooting.md): what to do when something fails.
- [What's next](roadmap.md): what shipped recently and what is still missing.
- [CLI reference](../cli/rapadura.md) and [error codes](../errors.md).
