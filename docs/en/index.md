# rapadura: hotsites for the community

**rapadura** is a community hosting network for the tech community. Every
invited member can publish static hotsites at addresses such as
`https://meetup-sobral.rapadura.space`, start from a ready recipe, show their
work on a [public profile](profiles.md) at `https://<handle>.rapadura.net` and
opt projects into [Explore](https://rapadura.net/explore). rapadura manages
versions, rollbacks and logs. Use it from the terminal or with your AI agent,
such as Claude Code, Cursor, Codex, Claude Desktop, or claude.ai.

Prefer to watch first? This three-minute film shows what you can ask your
agent to do on rapadura.

<figure class="film" id="film" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-en-2.jpg" aria-label="rapadura: Just ask." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--rp-radius-card);background:#000">
<source src="../media/rapadura-en-2.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-en-2.vtt" srclang="en" label="English">
<a href="../media/rapadura-en-2.mp4">Download the film (MP4, 28 MB, 3 min)</a>
</video>
</figure>

**I want to…**

- [Connect an agent](agents-setup.md) with its own credential.
- [Understand ownership and access](agents-setup.md#ownership-and-permissions).
- [Publish a site](getting-started.md#4-publish) and [follow its operation](operations.md#following-a-change).
- [Start from a recipe](/docs/en/recipes.html): the gallery of starter recipes.
- [Turn on my public profile and list projects in Explore](profiles.md).
- [Recover from a refused or uncertain change](troubleshooting.md).
- [Preview a change's exact plan](plans.md) or use [API examples](api-examples.md).

The task guides include **Copy prompt** examples for your agent. You can
copy a prompt without expanding it. For human-only tasks, the agent can
inspect and explain. You make the decision or enter the secrets.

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

   Seconds later the site is live at `https://meetup-sobral.rapadura.space`.

Want your agent to do it for you? See [Connecting your agent](agents-setup.md).

## What you get

- **Your own address with automatic HTTPS** under `rapadura.space`.
- **Immutable versions.** Every publish is a version with its own address;
  rolling back is one command, and so is bringing back a deleted site.
- **Your event's domain**, like `www.myevent.com.br`, mapped to a hotsite
  once the owner approves.
- **Starter recipes**: a searchable [gallery](/docs/en/recipes.html) of
  starting points (57 at launch), each with its maturity, limits and a
  prompt to copy.
- **A public profile and Explore**, both opt-in: your profile at
  `<handle>.rapadura.net` lists the projects you choose, and
  [rapadura.net/explore](https://rapadura.net/explore) lists the ones you
  opt in ([how](profiles.md)).
- **No server to look after.** You never touch a machine, only the CLI.
- **Secure by default.** GitHub login, one revocable token per machine, and
  your agent only sees your own sites.
- **Built for agents.** Every command has `--json`, errors carry stable codes,
  and the same operations exist as MCP tools.

## Where to go

- [Getting started](getting-started.md): install, sign in, publish, update, roll back.
- [Connecting your agent](agents-setup.md): Claude Code, Cursor, Codex and hosted MCP.
- [Recipes: static sites](recipes-static.md): plain HTML, Astro and other generators, redirects, GitHub Actions.
- [Recipe gallery](/docs/en/recipes.html): the searchable catalog of starter recipes, with the raw index at [recipes/index.json](/docs/recipes/index.json). A recipe is a starting point, not a promise: its maturity and limits are on its card.
- [Public profile and Explore](profiles.md): your page at `<handle>.rapadura.net` and the community's gallery at [rapadura.net/explore](https://rapadura.net/explore).

For organizers (the organization's staff, not every member):

- [Apps](apps.md): a PHP, Laravel or Node app in a container of its own, published like a hotsite. Also: [review an agent's proposed change](apps.md#your-agents-and-your-secrets) and [manage app configuration](apps.md#variables-and-secrets).
- [Community Laravel site](laravel.md): artisan on the community site (phpcomrapadura.org) without SSH.

Everyone:
- [Rules and limits](rules.md): what can go in a site, names, sizes, security.
- [Troubleshooting](troubleshooting.md): what to do when something fails.
- [What's next](roadmap.md): what shipped recently and what is still missing.
- [CLI reference](../cli/rapadura.md) and [error codes](../errors.md).
