# Connecting an agent

Rapadura exposes the same operations in three ways. Choose the one that
matches where the agent runs. For installation, sign-in, and MCP registration,
follow [setup.md](setup.md).

The optional Kubernetes static backend uses the same publish, version and
rollback operations and the same token grants. Its local infrastructure
commands (`static-source-init`, `static-cache` and the `static-source`/`static-probe`
daemon roles) are operator entry points requiring scoped files and certificates;
they are not MCP tools or additional agent grants. See the
[operator configuration and recovery boundary](en/admin.md#optional-kubernetes-static-serving).

## 1. CLI (any agent that can run commands)

Install the CLI and have the person securely configure a dedicated agent
token as `RAPADURA_TOKEN`. Do not use their saved human login as an agent
fallback. The following commands run within that token's grant and support
`--json`:

```sh
rapadura publish ./dist --site meetup-sobral --create --json
rapadura sites list --json
rapadura rollback meetup-sobral 3 --json
```

Errors go to stderr as `{"error":{"code":"…","message":"…","hint":"…"}}` with
exit status 1. Codes are stable; see [errors.md](errors.md).

For CI or an agent without an interactive login, set `RAPADURA_TOKEN` (and
optionally `RAPADURA_GATEWAY`) in the environment instead of a credentials file.

## 2. Local MCP over stdio (Claude Code, Cursor, Codex, …)

The CLI is also an MCP server. It uses the saved human login to obtain a
separate agent token, then acts under that token's grant. It can upload local
directories:

```sh
claude mcp add rapadura -- rapadura mcp
```

Tools: `whoami` (who is signed in, and their own overview: sites, tokens
and connectors, recent actions and refusals, requests), `list_zones`, `list_sites`, `show_site`, `create_site`,
`publish_site` (with `path` or inline `files`), `list_versions`,
`rollback_site`, `delete_site`, `restore_site`, `site_logs`; Laravel lane:
`list_apps`, `artisan`; apps (your own code in a container): `create_app`,
`list_app_env`, `set_app_env`, `unset_app_env` (variables), `apply_app_env`
(a validated variables-only batch, one revision and one operation),
`request_app_secret` (the secret page's link and the command for the
person; no tool takes or removes a secret), `list_app_cron`,
`set_app_cron`; custom domains:
`request_domain` (asks the owner to map a custom domain to a static site),
`list_domains`, `remove_domain` (detaches one at once, no approval needed);
approvals: `list_approvals` (the requests your person filed, on the apps the
token's grant names); operations: `get_operation`, `list_operations`,
`cancel_operation`; your limits and usage: `show_limits`; the plan of a
change before you make it (the digest an approval would bind, whether it
waits for a person and why, the limits of undoing it): `plan_change`. The usage
statistics and the other administrative views are the person's:
`rapadura admin stats` and the admin page; an agent's token is refused them.

## 3. Hosted MCP (no install)

The gateway serves Streamable HTTP MCP at `https://agents.rapadura.net/mcp`
with a bearer token. Give the agent a token of its own, `rapadura agent
create --name my-agent` (see "An agent has an identity of its own" below),
and not your login token: the hosted endpoint refuses a person's login token
(`403 agent_token_required`), because your login inside an MCP client would
be a broad operator credential handed to an agent. An agent's token, yours
from `rapadura agent create` or the one the OAuth sign-in gives, works.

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

## An agent has an identity of its own

An agent is what its **token** says it is, not what it calls itself: the
gateway reads the token's kind, never the route (`/v1` or `/mcp`), the
client's name or its `User-Agent`. Your own login token is you wherever it
goes; an agent holds a token of its own, with a **grant**: the apps it may
act on, the actions it may take (`site.read`, `site.publish`,
`site.rollback`, `site.delete`, `site.restore`, `site.create`, `env.read`,
`env.write` for variables, `cron.write`, `caps.read`, `domain.request`,
`artisan.run`, `approval.request`, `operation.read`) and when it expires, at
most 90 days. Nothing else can be granted: an agent never sets or removes a
secret, decides a request, reviews code, changes who may do what, or mints,
lists or revokes a token. What the grant does not cover is `403
grant_denied`, naming the action and the app.

```sh
rapadura agent create --name ci-bot --apps meetup.rapadura.space --actions site.read,site.publish --ttl 720h
rapadura agent list             # your agents' tokens that still work
rapadura agent revoke 12        # new actions stop within a minute
rapadura agent grant            # what the token in use may do
```

The secret is shown once. Give it to the agent as `RAPADURA_TOKEN`. A grant
never changes. To give an agent a wider grant, mint a new token with your own
login. `rapadura mcp` mints one for itself the first time it starts (named
`mcp:<hostname>`, all your apps, the default actions, 30 days), keeps it in the
credentials file beside your login and replaces it a day before it ends;
`rapadura logout` revokes both. The connector you add in claude.ai gets the
same kind of token with the same grant when you approve it. Recipe permissions
are excluded from these defaults; a person must mint them explicitly for exact
hosts. Every change an
agent makes is recorded in the audit log with you as the person and
`actor_kind` agent; what you approved is recorded as the agent's act with
you as the approver. A request is never decided by the token or the person
that filed it (an agent's request is decided by the person it works for),
and a request whose agent token was revoked, expired or lost the grant in
the meantime is closed instead of run.

A `rapadura mcp` older than 0.17 sent your login token and announced itself
in its `User-Agent`; the gateway answers it `426 client_outdated` until you
upgrade. The owner of a gateway can turn off every change from agents,
leaving reads and people as they are, with `RAPADURA_AGENT_MUTATIONS=off`
and a restart; a request an agent filed that you approved meanwhile waits
(approved, nothing runs) until they are enabled again.

## Operations and request keys

Every change is an operation, and a receipt that says `queued` or `running`
is not done. `succeeded` means the operation completed, but reason `held`
means the built image waits for human approval and is **not live**. Check the
result before reporting promotion. Follow a change with
`get_operation` (`rapadura ops show|wait`); `list_operations` and
`cancel_operation` (a stop at the next safe point, undoing nothing; an
operation that needs attention is the owner's to resolve, so a cancel of it is
refused) are the other two tools. Every write tool takes an optional
`request_key` (HTTP: `Idempotency-Key`; CLI: `--request-key`, a fresh one per command by default):
send the same key if you must send the same change again, and you get the
first attempt's operation and receipt back instead of a second change. The same
key with another archive or payload is `409 request_key_conflict`; a key is
kept while its operation is active and 7 days after. A change of the same site
that is still running is `409 operation_conflict`, naming it; an agent with
`limits.max_pending` changes queued or running gets `429 capacity_exhausted`.
See [Operations and request keys](en/operations.md).
Request and response examples for each call, and the same calls as MCP tools: [API examples](en/api-examples.md).

## What an agent should know

- A site is `slug.zone`. Slugs are lowercase letters, digits and single
  hyphens. A new site is created under `rapadura.space`
  (`<slug>.rapadura.space`, each retained version at
  `<slug>--v<n>.rapadura.space`); sites created earlier under `rapadura.net`
  or `phpcomrapadura.org` keep their address. `rapadura zones` lists the
  zones and the person's limits.
- Public profile (`https://<handle>.rapadura.net`) and Explore
  (`https://rapadura.net/explore`) are the member's own opt-in choices:
  `rapadura profile` and `rapadura listing`, no MCP tools yet, revision
  required on every write, the handle permanent. Ask before claiming a
  handle or switching to `all` mode. Guide: [en/profiles.md](en/profiles.md).
- Apps and the community Laravel site are for the organization's staff and
  organizers; an ordinary member has neither.
- `publish_site` with `create=true` is the one-step path for a new site.
- Every write returns a receipt built from reading the system back. Report
  `live_url` and the version number to the person; do not claim success from
  the request alone.
- A site under a platform zone is served at once: the zone has one wildcard
  certificate. A custom domain's first HTTPS visit can take a few seconds while
  its own certificate is issued.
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
  https://phpcomrapadura.org (the old WordPress site was removed on
  2026-11-23; legacy.phpcomrapadura.org, new.phpcomrapadura.org and
  novo.phpcomrapadura.org redirect to the apex).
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
- Recipe catalog (docs built with `make docs`):
  `/docs/recipes/index.json` is the machine entry point (id, revision,
  maturity, qualification summary, localized guides, limits, source files);
  `/docs/en/recipes.html` and `/docs/pt/receitas.html` are the gallery for
  people. Maturity is not a promise: only a `supported` record with a
  `qualified` summary for the same revision is qualified, `planned` is an
  idea, and "Request readiness: Not checked" means the page checked nothing
  about the person's account. Verify access, capabilities, limits and setup
  yourself before relying on a recipe.
