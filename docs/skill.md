---
name: rapadura
description: Publish and manage static hotsites on rapadura.space, manage the member's opt-in public profile (<handle>.rapadura.net) and Explore listings (rapadura.net/explore), and, for organizers with access, operate the community's Laravel site with artisan, through the rapadura CLI or MCP tools. Use when asked to publish, host, update, roll back or inspect a hotsite, landing page or event page on rapadura, to build one from a rapadura recipe, to show projects on a rapadura profile or in Explore, or to inspect, clear caches of or put into maintenance the community site.
---

# rapadura

rapadura hosts static hotsites at `https://<slug>.rapadura.space` (new sites
are created there; sites created earlier under `rapadura.net` or
`phpcomrapadura.org` keep their address). Every publish creates a version. You
can roll back with one call. Static hotsites serve HTML, CSS, JS, images,
fonts and JSON. They never execute server-side code. Apps (PHP, Laravel or
Node code in isolated containers) and the community's Laravel site are for
the organization's staff and organizers, as described below; an ordinary
member has neither.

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
3. Read the operation and receipt, not just the returned URL. Follow the
   operation as described below. Report the live URL/version only when the
   result confirms promotion; a held version is NOT live. Mention that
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
- A site that needs PHP or a database is not a hotsite: it is an app (see
  Apps below; SQLite in its volume, no database server yet). rapadura has
  no WordPress lane any more (removed in 0.10.0): for a WordPress site,
  say so and point the person to the administrator instead of looking
  for a workaround.
- Report from receipts, not from intent. If a call fails, relay `error.code`,
  `error.message` and `error.hint` verbatim.
- Tokens are secrets. Never print `RAPADURA_TOKEN`, the credentials file, or
  a bootstrap token into chat or logs.

Worked examples: https://agents.rapadura.net/docs/en/recipes-static.md

## Public profile and Explore

Both are opt-in and off by default; neither changes who can open a site.
Read first, then write with the revision you read (a stale one is
`profile_revision_conflict` with the current state):

- `rapadura profile show --json`: the profile (`profile_url`, `enabled`,
  `revision`, `listing_mode`) and every owned project with its selection.
- `rapadura profile claim <handle> --revision N --display-name ... --bio ...
  --listing-mode selected|all`: enables the profile at
  `https://<handle>.rapadura.net`. The handle is permanent: confirm it with
  the person first.
- `rapadura profile set --revision N --handle <claimed> --enabled=true|false
  --display-name ... --bio ... --listing-mode selected|all`: replaces every
  setting. `all` lists current and future projects and needs
  `--all-projects-confirmed`, which only the person's explicit yes allows.
- `rapadura profile site set <host> --revision N --listed=true|false --title
  ... --description ...`: select or exclude one project.
- `rapadura listing show <host>` / `rapadura listing set <host> --revision N
  --discoverable=true|false --title ... --description ...`: the project's
  Explore opt-in at https://rapadura.net/explore. Explore lists it only when
  the profile is enabled and shows the project.

There are no MCP tools for these yet. An agent token needs `profile.read` /
`profile.write`, and `listing.read` / `listing.write` on named hosts. Guide:
https://agents.rapadura.net/docs/en/profiles.md

Recipe catalog: when the docs were built with `--recipes`, `/docs/recipes/index.json`
lists each recipe's id, revision, maturity (`planned`, `experimental`,
`supported`, `retired`), guides, limits and source files, and
`/docs/recipes/<id>/<revision>/recipe.json` is its versioned metadata. Read
the index, not the gallery pages (`/docs/en/recipes.html`,
`/docs/pt/receitas.html`). Only `supported` with a `qualified` summary for the
same revision is qualified; never promise a recipe works from its gallery
entry. Before building from one, check the person's actual account access,
the capabilities it names, their limits and the guide's setup, export and
privacy notes. Run `rapadura recipe readiness ID --site HOST` for an existing
site, or omit `--site` for a new project. Readiness is a current observation,
separate from maturity. Forms and rooms are off unless the operator enables
them; see https://agents.rapadura.net/docs/en/recipe-services.md for setup.

## Identity, operations and safe retries

- Use an agent token with the required apps and actions; never request a
  person's login credential. Local `rapadura mcp` creates its agent token
  from the person's local login; hosted MCP accepts an agent token or OAuth
  and rejects a personal login token. An agent using the terminal should
  use its dedicated token too. Check `whoami` and the grant, and use
  `show_limits` before work that might exhaust capacity.
- Use `plan_change` to inspect a proposed change without applying it. It
  reports approval requirements and conditions. Approval binds the exact
  artifact and configuration: `stale_approval` requires a new plan and
  approval, never a workaround.
- Give each new write a `request_key` and keep it with the operation ID.
  HTTP uses `Idempotency-Key`; CLI uses `--request-key` (a fresh random key
  per invocation by default). If delivery is uncertain, repeat the **same
  change with the same key**, or inspect its operation. `request_key_conflict`
  means that key belongs to a different change; do not replace the key just
  to force it through. Keys remain while active and seven days after;
  after that, inspect actual state before deciding whether to submit anew.
- `queued`, `running`, `awaiting_approval` and `operation_not_final` are not
  completion. Follow `get_operation` or `list_operations` (`rapadura ops
  show|list|wait`). Even `succeeded` with reason `held` is NOT live: the
  isolated build finished, but promotion awaits a human decision. Report the
  operation ID, state, reason, pending request and next authorized action.
- A recorded failure/cancellation is not a reason for automatic resubmission.
  Inspect what changed and what remains; use a new key only for an intended
  new attempt. `needs_attention`, `uncertain_result` or `env_degraded` means
  stop changing the app and involve the platform owner. Do not claim rollback
  succeeded unless its verification confirms it.
- `cancel_operation` cancels queued work or requests a stop at the next safe
  point for running work. It undoes no completed effects. An agent cancels
  only its own operations; `needs_attention` requires the owner's resolution.
- `apply_app_env` validates a variables-only batch before writing and applies
  it as one revision/operation. No tool takes or removes a secret. Report
  desired/applied/healthy state, not just that configuration was saved.

```prompt
Plan a rollback of my agenda app to version 3. Check access and describe approval requirements and what rollback cannot undo. Do not apply it or request secrets.
```

```prompt
Inspect operation op_EXAMPLE for my agenda app and report its state, reason and next authorized step. If it is still running, follow it without submitting the change again. A held upload is not live. If it needs attention, explain what the platform owner must inspect; do not retry or resolve it.
```

```prompt
Ask operation op_EXAMPLE to stop, only if this agent owns it and it is cancellable. Report what stopped and which effects remain. Do not roll back or resolve an operation that needs attention.
```

```prompt
Prepare one variables-only batch for my agenda app: set APP_URL to https://agenda.example.com and remove OLD_FLAG. Show the plan without applying it or changing secrets. If I ask you to apply it later, keep a request key, follow the operation and report its verified configuration state.
```

Full contracts: [operations](https://agents.rapadura.net/docs/en/operations.md),
[plans](https://agents.rapadura.net/docs/en/plans.md) and
[API examples](https://agents.rapadura.net/docs/en/api-examples.md).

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
  `migrate:status`, `schedule:list`, `event:list`, `db:table`,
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
- The env tools take `suite` as `host` (its `.env` block, applied with
  `config:cache` and checked, reverted on a failure): a member's change
  waits for the owner (NOT applied, a request); every `APP_*`, `DB_*`,
  `MAIL_*`, `AWS_*`, `R2_*`, `VITE_*` and the like are the owner's
  (`app_env_protected`), `APP_KEY`/`APP_ENV`/`APP_PREVIOUS_KEYS` root's;
  until the owner turns it on, a change answers `app_env_unavailable`.
- Details: https://agents.rapadura.net/docs/en/laravel.md

## Apps (code in a container)

- An app is a site of kind `app`: `rapadura app create <slug> --runtime
  php8.4|node22 --json` (or `create_app`), then `rapadura publish ./dir
  --site <slug> --json` (or `publish_site`, with `runtime` when creating).
  The source is built on the server (composer, npm); `.env`, keys and `.git`
  are refused; `vendor/` and `node_modules/` are made there. The receipt
  carries the build and switch times. `apps_unavailable` means the lane is
  off on this gateway: say so, do not retry.
- Variables and secrets. A variable is configuration that is not secret
  (`APP_URL`, `MAIL_HOST`, a flag): set it yourself with `rapadura app env
  set <host> KEY=value` (or `set_app_env`); listings show its value and the
  build step gets it at the next publish. A secret is a password, a token,
  a private key, `APP_KEY` or a URL with a password: only the person sets
  it, and you never ask them to paste it into this conversation. Call
  `request_app_secret` (host, key) and give them the link it returns (the
  app's secret page, GitHub sign-in) or the command `rapadura app secret
  set <host> KEY` for their own terminal. Your listings show that a
  secret is set, by whom and when, never its value; the build never gets
  it. Code you publish to the app can read its secrets: never publish
  code that prints, logs or sends the environment.
- Your code waits on an app with secrets. When the app has a secret
  (`show_site`: `app.code_gate` true), your `publish_site`, a
  `set_app_cron` with a new command and every `set_app_env` or
  `unset_app_env` do not run: the receipt is a result, not an error, with
  `pending` (the request) and says NOT live or NOT applied. The
  environment counts as code: `NODE_OPTIONS` or `LD_PRELOAD` loads code,
  and a `MAIL_HOST` or `DB_HOST` decides where the app sends the person's
  password. Tell the person which version, jobs or variables wait and
  where they decide: `rapadura approvals approve <id>` or their `/me`
  page. Do not publish or set again to get around it, and never decide a
  request or ask for `rapadura app agent-code ... allow` yourself: that
  choice is the person's.
- Code you made before the first secret is not reviewed. When you
  published or scheduled on an app while it had no secret, the person's
  secret is refused (`app_code_unreviewed`) until they read that code and
  run `rapadura app review <host>`; `request_app_secret` says so
  (`unreviewed`), and `list_versions` shows `by_agent` and `reviewed`.
  Tell the person what you published and ask them to review it; never
  run the review yourself (from your channel it is 403). On an app with a
  secret your `rollback_site` to a version nobody reviewed is refused
  too: give the person `rapadura rollback <host> <N>`.
  `app_env_looks_secret` means the name or value says secret: ask the
  person, or pass `not_secret` only when the value is truly public (a
  publishable key). `app_env_kind_conflict` means the key is a secret: no
  tool replaces or removes one. A change redeploys a live app at once.
- Many variables at once (the person has a `.env` file): do not set them
  one by one, and never ask for the file's content here (it holds
  secrets). Give the person `rapadura app env import <host> .env --dry-run`
  and then the same without `--dry-run`, for their own terminal: one
  revision, one redeploy, all keys or none; the keys that look like
  secrets never leave their machine and the command lists each with
  `rapadura app secret set <host> KEY`. No tool imports a file.
- Every change to an app's environment is a revision (the last 50, plus older revisions needed by the running environment or recovery).
  `list_app_env` with `history: true` shows the last 20: what changed, who,
  when, whether it applied, never a value. You never roll the environment
  back: a rollback can remove a secret or make it a variable. Give the
  person `rapadura app env rollback <host> <N>` (`rapadura app env history
  <host>` lists the numbers).
- Scheduled commands: `rapadura app cron set <host> <name> "<schedule>" --
  <command...>` (or `set_app_cron` with the whole list); schedules `hourly`,
  `daily`, `weekly`, `every Nm` (N ≥ 5), `every Nh`, `daily at HH:MM`. A
  Laravel app wants `schedule "every 5m" -- php artisan schedule:run`.
- `rapadura app logs <host>` (or `site_logs`) is what the container printed;
  `rapadura versions`, `rollback`, `sites delete|restore` work as for a
  hotsite. Caps are the owner's (`rapadura app caps`).
- Details: https://agents.rapadura.net/docs/en/apps.md

## Errors

Stable codes: see https://agents.rapadura.net/docs/errors.md. The common ones:
`unauthorized` → run `rapadura login`; `slug_taken` / `slug_reserved` /
`invalid_slug` → choose another slug; `archive_forbidden_file` → remove the
listed files; `publish_failed` → the previous version is still live, retry or
report; `artisan_refused` → the command is outside the policy, relay the
reason and hint, do not look for a workaround; `apps_unavailable` → the apps
lane is off on this gateway, tell the person; `app_build_busy` → another
build is running, try again in a few minutes; `grant_denied` → your token's
grant (apps, actions, expiry; `rapadura agent grant` shows it) does not cover
this, or agent changes are off on this gateway: tell the person, who mints a
token with the action and the app (`rapadura agent create`) or makes the
change; `client_outdated` → this rapadura is too old, tell the person to
upgrade it.
