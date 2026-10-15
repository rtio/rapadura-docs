# rapadura: hotsites for the community

**rapadura** publishes static hotsites to addresses like
`https://meetup-sobral.rapadura.net` or `https://php-sobral-2026.phpcomrapadura.org`
and looks after them afterwards: versions, rollback, logs. It also creates
WordPress sites on the rapadura.net network and operates the community's
Laravel site, phpcomrapadura.org. It is built to be used from the terminal
**or by your AI agent** (Claude Code, Cursor, Codex, Claude Desktop,
claude.ai).

Prefer to watch first? This three-minute film shows what you can ask your
agent to do on rapadura.

<figure class="film" id="film" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-en.jpg" aria-label="rapadura: Just ask." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--radius);background:#000">
<source src="../media/rapadura-en.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-en.vtt" srclang="en" label="English">
<a href="../media/rapadura-en.mp4">Download the film (MP4, 30 MB, 3 min)</a>
</video>
</figure>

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
- **WordPress when you want an editor**, with `wp-cli` and the REST API for
  your agent, and **`artisan`** on the community site, without SSH.
- **No server to look after.** You never touch a machine, only the CLI.
- **Secure by default.** GitHub login, one revocable token per machine, and
  your agent only sees your own sites.
- **Built for agents.** Every command has `--json`, errors carry stable codes,
  and the same operations exist as MCP tools.

## Where to go

- [Getting started](getting-started.md): install, sign in, publish, update, roll back.
- [Connecting your agent](agents-setup.md): Claude Code, Cursor, Codex and hosted MCP.
- [Recipes: static sites](recipes-static.md): plain HTML, Astro and other generators, redirects, GitHub Actions.
- [WordPress sites](wordpress.md): subsites on the rapadura.net multisite, REST API and wp-cli through the agent.
- [Recipes: WordPress](recipes-wordpress.md): content, menu, footer, images and a co-organizer, step by step.
- [Laravel apps](laravel.md): artisan on the community site (phpcomrapadura.org) without SSH.
- [Rules and limits](rules.md): what can go in a site, names, sizes, security.
- [Troubleshooting](troubleshooting.md): what to do when something fails.
- [What's next](roadmap.md): what shipped recently and what is still missing.
- [CLI reference](../cli/rapadura.md) and [error codes](../errors.md).
