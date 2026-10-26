# Connecting an agent

rapadura exposes the same operations three ways. Pick the one that matches
where the agent runs. To set up from scratch (install, sign-in, MCP
registration for each client), follow [setup.md](setup.md).

## 1. CLI (any agent that can run commands)

Install, log in once, then every command works with `--json`:

```sh
rapadura login
rapadura publish ./dist --site meetup-sobral --create --json
rapadura sites list --json
rapadura rollback meetup-sobral 3 --json
```

Errors go to stderr as `{"error":{"code":"…","message":"…","hint":"…"}}` with
exit status 1. Codes are stable; see [errors.md](errors.md).

For CI or an agent without an interactive login, set `RAPADURA_TOKEN` (and
optionally `RAPADURA_GATEWAY`) in the environment instead of a credentials file.

## 2. Local MCP over stdio (Claude Code, Cursor, Codex, …)

The CLI is also an MCP server. It uses the saved login and can upload local
directories:

```sh
claude mcp add rapadura -- rapadura mcp
```

Tools: `whoami` (who is signed in, and their own overview: sites, tokens
and connectors, recent actions and refusals, requests), `list_zones`, `list_sites`, `show_site`, `create_site`,
`publish_site` (with `path` or inline `files`), `list_versions`,
`rollback_site`, `delete_site`, `restore_site`, `site_logs`; Laravel lane:
`list_apps`, `artisan`; apps (your own code in a container): `create_app`,
`list_app_env`, `set_app_env`, `unset_app_env` (variables),
`request_app_secret` (the secret page's link and the command for the
person; no tool takes or removes a secret), `list_app_cron`,
`set_app_cron`; custom domains:
`request_domain` (asks the owner to map a custom domain to a static site),
`list_domains`, `remove_domain` (detaches one at once, no approval needed);
approvals: `list_approvals`; owner only: `usage_stats` (the admin page's
usage statistics and insights).

## 3. Hosted MCP (no install)

The gateway serves Streamable HTTP MCP at `https://agents.rapadura.net/mcp`
with a bearer token. Get a token with `rapadura login` on any machine, or ask
the owner for one, then:

```sh
claude mcp add --transport http rapadura https://agents.rapadura.net/mcp \
  --header "Authorization: Bearer rpd_…"
```

On the hosted lane `publish_site` takes files inline (`files: [{path, content}]`,
base64 for binaries) since the gateway cannot read your disk.

Clients that cannot send a header sign in with OAuth 2.1 instead: the gateway
is its own authorization server. A 401 on `/mcp` points at
`/.well-known/oauth-protected-resource/mcp`, which names the issuer
(`https://agents.rapadura.net`, metadata at
`/.well-known/oauth-authorization-server`); clients register themselves at
`/oauth/register` (RFC 7591), send the person to `/oauth/authorize` with PKCE
S256, and exchange the code at `/oauth/token` for a one-hour access token plus
a rotating refresh token good for 90 days. The person signs in with GitHub
under the same invite-only rule and approves on a consent page. In claude.ai:
Settings → Connectors → Add custom connector → URL
`https://agents.rapadura.net/mcp` → Connect → sign in → Approve. Claude Code:
`claude mcp add --transport http rapadura https://agents.rapadura.net/mcp`,
then `/mcp` to sign in. The access token is an ordinary rapadura token named
`oauth:<client>`, visible and revocable with `rapadura admin tokens`.

## What an agent should know

- A site is `slug.zone`. Slugs are lowercase letters, digits and single
  hyphens. A bare slug means the first zone, `rapadura.net`.
- `publish_site` with `create=true` is the one-step path for a new site.
- Every write returns a receipt built from reading the system back. Report
  `live_url` and the version number to the person; do not claim success from
  the request alone.
- The first HTTPS visit to a new hostname can take a few seconds while the
  certificate is issued.
- Deletion is soft and reversible with `restore_site`, but ask the person
  before calling `delete_site`. Deleted sites still occupy quota while
  retained; only an owner purge frees the slot.
- A custom domain for a static site is a request, not a write:
  `rapadura domain add <site> <domain>` / `request_domain` files it for the
  owner's approval and the receipt says which DNS record to create (an A
  record to the edge); follow it with `rapadura approvals` / `list_approvals`
  and never report the domain as live before it is approved. Once approved
  it shows in `rapadura domain list` / `list_domains`; `rapadura domain
  remove` / `remove_domain` detaches it at once, no approval needed, so ask
  the person first.
- On an app with a secret (`show_site`: `app.code_gate` true), `publish_site`,
  a `set_app_cron` with a new command and every `set_app_env` or
  `unset_app_env` wait for the person who owns the app (the environment
  steers the code and where it sends the secrets): the result is not an
  error, it carries `pending` (the request) and says NOT live or NOT
  applied. Tell the person what waits and where they decide
  (`rapadura approvals approve <id>` or their `/me` page); no tool decides
  ([Apps: your agents and your secrets](en/apps.md#your-agents-and-your-secrets)).
  Code you published or scheduled before the app had a secret is not
  reviewed: the person's secret is refused (`app_code_unreviewed`) until
  they read it and run `rapadura app review <host>`.
- Nothing server-side runs on the static lane. A site that needs PHP or a
  database is not a hotsite: it is an app ([en/apps.md](en/apps.md); SQLite
  in its volume, no database server yet). rapadura has no WordPress lane
  any more (removed in 0.10.0): for a WordPress site, say so and point the
  person to the administrator.
- The PHP Com Rapadura community site itself is a Laravel app, `suite`, at
  https://phpcomrapadura.org (the old WordPress site is at
  legacy.phpcomrapadura.org; novo.phpcomrapadura.org redirects to the apex).
  `list_apps` / `rapadura artisan apps` shows the apps the person may
  operate; `artisan` / `rapadura artisan suite -- <args>` runs
  policy-filtered artisan there: inspect (`about`, `route:list`,
  `migrate:status`, `db:table`), caches (`config:cache`, `cache:clear`,
  `optimize`), maintenance (`down`, `up`). Code, migrations and secrets are
  out of reach (`tinker`, `migrate`, `make:*`, `config:show`, `db:show`
  are refused); code changes go through the app's repository, whose merges
  deploy themselves. Ask before `down`: it takes the site offline for everyone.
  Details: [en/laravel.md](en/laravel.md).
- Worked examples with real output: [en/recipes-static.md](en/recipes-static.md).
