---
name: rapadura
description: Publish and manage static hotsites on rapadura.net / phpcomrapadura.org and WordPress subsites on rapadura.net, and operate the Laravel community site (phpcomrapadura.org) with artisan, through the rapadura CLI or MCP tools. Use when asked to publish, host, update, roll back or inspect a hotsite, landing page, event page or WordPress site for PHP Com Rapadura, or to inspect, clear caches of or put into maintenance the community site.
---

# rapadura

rapadura hosts static hotsites at `https://<slug>.rapadura.net` or
`https://<slug>.phpcomrapadura.org`. Every publish is a version; rollback is
one call. Nothing server-side runs: HTML, CSS, JS, images, fonts, JSON only.

## Choose the lane

- **CLI available** (`rapadura --version` works): use it, always with `--json`.
- **MCP tools available** (`publish_site`, `list_sites`, …): use them. On the
  hosted lane pass files inline; on the local lane pass `path`.
- **claude.ai / Claude Desktop:** the person adds a custom connector with the
  URL `https://agents.rapadura.net/mcp` (Settings → Connectors) and approves
  the GitHub sign-in once; the tools then appear as MCP tools.
- **Neither:** follow https://agents.rapadura.net/docs/setup.md: install with
  `curl -fsSL https://agents.rapadura.net/install.sh | sh` and run
  `rapadura login` (the person completes GitHub's device page), or, without a
  terminal, connect the hosted MCP server.

## Publish a new hotsite

1. Build or write the site into one directory with `index.html` at its root.
2. Run `rapadura publish ./dir --site <slug> --create --title "<title>" --json`
   or call `publish_site` with `create=true`.
3. Read the receipt: `live_url`, `version.num`, `version_url`, `warnings`,
   `next_steps`. Report the live URL and version to the person. Mention that
   the first HTTPS visit may take a few seconds. `version_url`
   (`https://<slug>--v<n>.<zone>`) keeps serving that exact version while it
   is retained: use it to compare versions or to show one that is no longer
   live.

Update: same command without `--create`. Roll back: `rapadura rollback <slug> <n>`.
Inspect: `rapadura sites show <slug>`, `rapadura versions <slug>`, `rapadura logs <slug>`.

## Rules

- Redirects: put a `_redirects` file at the site root, one `source target [301|302]`
  per line, exact paths only (e.g. `/2019/ / 301`, `/ https://… 302`).
- Slugs: lowercase letters, digits, single hyphens; no `--`. Reserved names
  (www, mail, panel, agents, …) are refused; pick another.
- Never include `.env`, keys, `.ssh`, `wp-config.php` or any `.php` file in
  the publish directory. The upload is refused with the list of offending
  files; fix the directory, do not look for a workaround.
- Do not call `delete_site` or `rapadura sites delete` without the person's
  explicit confirmation. Deletion is soft, but it takes the site offline now;
  `rapadura sites restore <slug>` (or `restore_site`) brings it back.
- Custom domain for a static site: `rapadura domain add <site> <domain> --reason "…"`
  (or `request_domain`) files a request the owner must approve; relay the DNS
  instruction from the receipt (A record to the edge IP), say the certificate
  is issued on the first visit after approval, and follow up with
  `rapadura approvals` / `list_approvals`. Do not say the domain is live.
  Once approved, `rapadura domain list` / `list_domains` shows it;
  `rapadura domain remove` / `remove_domain` detaches it at once, so confirm
  with the person first.
- WordPress lane: `rapadura wp create <slug> --blueprint event|meetup|course|blank
  --title "..." [--email ...]` (or `create_wp_site`) returns the live URL and an
  application password shown once. Then `rapadura wp <site> -- <wp-cli args>`
  (or `wp_cli`) for content, pinned to that site; or the REST API with the
  application password. This credential has the WordPress user's access
  across the network, not just the requested site. Do not share it with an
  agent that needs access to only one of that user's sites. WordPress sites
  have no versions or rollback.
- Report from receipts, not from intent. If a call fails, relay `error.code`,
  `error.message` and `error.hint` verbatim.
- Tokens are secrets. Never print `RAPADURA_TOKEN`, the credentials file, or
  a bootstrap token into chat or logs.

## WordPress in practice

- WP-CLI accepts only validated post/page list/get/create/update, title/tagline
  options, and installed plugin/theme inspection. Put operands before explicit
  `--name=value` flags; `--porcelain` is supported for post creation.
- Send content inline with `--post_content="$(cat page.html)"` (or one string
  element of the `wp_cli` args). Find a page with
  `post list --post_type=page --fields=ID,post_name --format=json`, then select
  the matching slug locally. File inputs and arbitrary query flags are refused.
- Upload images with the WordPress REST API (`POST /wp-json/wp/v2/media`, basic
  auth with the application password). Gateway media import is refused.
- Every non-blank blueprint prepares navigation and a footer and removes the
  sample post/page through trusted provisioning. Edit navigation and template
  parts in WordPress's Site Editor; generic gateway commands cannot target them.
- Plugin/theme mutations, user management, cache operations, exports and
  search-replace are refused, including for owners. Use wp-admin for supported
  site content tasks and trusted server administration for network changes.
- For the person's own account use `rapadura wp password` / `rapadura wp
  credentials` (or `wp_reset_password` / `wp_credentials`), and ask them first.
  Application passwords retain the network user's access across assigned sites.
- Worked examples: https://agents.rapadura.net/docs/en/recipes-wordpress.md
  and https://agents.rapadura.net/docs/en/recipes-static.md

## The community site (Laravel)

- The phpcomrapadura.org community site is the Laravel app `suite`, at
  https://phpcomrapadura.org. It is not a hotsite: do not publish to it.
  Code changes go through its repository (PHPcomRapadura/suite); a merge to
  `main` deploys and migrates on its own.
- `rapadura artisan apps --json` (or `list_apps`) lists the apps the person may
  operate. An app missing from the list answers `not_found`: the owner grants
  access, the agent cannot.
- `rapadura artisan suite -- <artisan args> --json` (or `artisan` with
  `{"app":"suite","args":[...]}`) runs artisan as the app's user, without
  prompts. Allowed: `about`, `env`, `list`, `help`, `route:list`,
  `migrate:status`, `schedule:list`, `event:list`, `db:show`, `db:table`,
  `optimize[:clear]`, `config|route|view|event:cache|clear`, `clear-compiled`,
  `cache:clear` (default store, no `--locks`), `cache:forget`, `down`
  (`--retry=`, `--refresh=`, `--secret=`, `--with-secret`,
  `--redirect=/local-path`), `up`, `auth:clear-resets`,
  `sanctum:prune-expired`. Write names in full (no abbreviations), options
  with `=`, never pass `--env`. Refused: `tinker`, `migrate*` (except `migrate:status`), `db`,
  `db:seed`, `db:wipe`, `config:show`, `key:generate`, `make:*`, `*:publish`,
  `queue:*`, `schedule:*` (except `schedule:list`).
- `down` takes the site offline for everyone: ask the person first, offer
  `--secret=<word>` so they can still see it, and remember `up`. After the
  administrator changes `.env`, `config:cache` applies it.
- Details: https://agents.rapadura.net/docs/en/laravel.md

## Errors

Stable codes: see https://agents.rapadura.net/docs/errors.md. The common ones:
`unauthorized` → run `rapadura login`; `slug_taken` / `slug_reserved` /
`invalid_slug` → choose another slug; `archive_forbidden_file` → remove the
listed files; `publish_failed` → the previous version is still live, retry or
report; `wp_refused` / `artisan_refused` → the command is outside the policy,
relay the reason and hint, do not look for a workaround.
