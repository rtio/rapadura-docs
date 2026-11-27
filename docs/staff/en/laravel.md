# Community Laravel site

> **For organizers.** Operating the community's Laravel site is for the
> organization's staff and organizers who were granted access, not a
> feature of every member account. As an invited member you publish
> [static hotsites](/docs/en/getting-started.html) on `rapadura.space` and show your
> work on your [public profile and in Explore](/docs/en/profiles.html).

Besides hotsites, the server runs **Laravel apps**. The
first one is **`suite`**, the PHP Com Rapadura community site at
<https://phpcomrapadura.org> (the old WordPress site was removed on
2026-11-23: `legacy.phpcomrapadura.org`, `new.phpcomrapadura.org` and the old
WordPress addresses redirect to the home page, as `novo.phpcomrapadura.org`
redirects to the apex).

`rapadura artisan` lets you and your agent run the app's `artisan` without
SSH or a server password. Its policy permits inspection and operation
without changes to the app's code, database, or secrets. The audit log
records every command.

It does not deploy. Code changes go through the app's repository
([PHPcomRapadura/suite](https://github.com/PHPcomRapadura/suite)): a merge
to `main` deploys on its own, and that deploy runs the migrations right
after a database dump. `rapadura artisan` is for looking at the running app
and looking after it.

## Who can use it

- The **owner** uses every app.
- Anyone else uses the apps the owner granted them
  (`rapadurad admin artisan-access suite --grant <login>`).

```sh
rapadura artisan apps
```

```text
APP    URL                         ALSO                    MEMBERS  ENV
suite  https://phpcomrapadura.org  www.phpcomrapadura.org  -        3 keys, revision 7
```

`ENV` is how many variables and secrets the gateway keeps for the app's
`.env` and the revision of them applied now ([below](#variables-and-secrets-of-the-community-site)).

An app you have no access to answers `not_found`, the same as one that does
not exist.

## Run artisan

Everything after `--` goes to `artisan`. It runs on the server as the app's
user, in the release that is live, without prompts (`--no-interaction`),
for at most 3 minutes.

```sh
rapadura artisan suite -- about
rapadura artisan suite -- route:list --path=cfp
rapadura artisan suite -- migrate:status
rapadura artisan suite -- db:table users
rapadura artisan suite -- config:cache
rapadura artisan suite -- cache:clear
rapadura artisan suite -- down --retry=60 --secret=let-me-in
rapadura artisan suite -- up
```

```sh
rapadura artisan suite -- about --only=environment
```

```text
  Environment ................................................................
  Application Name .......................................... PHP com Rapadura
  Laravel Version .................................................... 13.34.0
  PHP Version ......................................................... 8.4.23
  Composer Version .................................................... 2.10.2
  Environment ..................................................... production
  Debug Mode ............................................................. OFF
  URL ..................................................... phpcomrapadura.org
  Maintenance Mode ....................................................... OFF
  Timezone ............................................................... UTC
  Locale ............................................................... pt_BR
```

You can name the app by any of its hosts too
(`rapadura artisan phpcomrapadura.org -- about`). The name `suite` stays
the same whatever the hosts become, so scripts and prompts should use it.

Output and exit status are artisan's own. With `--json` you get `stdout`,
`stderr` and `exit_code` separately. Through MCP the tools are `list_apps`
and `artisan` (`{"app": "suite", "args": ["route:list", "--json"]}`).

### What is allowed

| for | commands |
|---|---|
| looking at the app | `about`, `env`, `list`, `help`, `inspire`, `route:list`, `migrate:status`, `schedule:list`, `event:list`, `db:table` |
| caches | `optimize`, `optimize:clear`, `config:cache`, `config:clear`, `route:cache`, `route:clear`, `view:cache`, `view:clear`, `event:cache`, `event:clear`, `clear-compiled`, `cache:clear`, `cache:forget` |
| maintenance mode | `down` (with `--retry=`, `--refresh=`, `--secret=`, `--with-secret` and `--redirect=/a-path-on-the-site`), `up` |
| housekeeping | `auth:clear-resets`, `sanctum:prune-expired` |

Write command names in full. Artisan accepts abbreviations (`tink` runs
`tinker`), but rapadura refuses them.

Always refused, with the reason in the error:

| commands | why |
|---|---|
| `tinker`, `invoke-serialized-closure` | they run arbitrary PHP |
| `migrate` and `migrate:*` (except `migrate:status`), `db:seed`, `db:wipe`, `model:prune` | they change the database outside a deploy; deploys run migrations after a dump |
| `db` | an interactive database shell; `db:table <table>` describes a table |
| `config:show`, `db:show`, `key:generate`, `env:encrypt`, `env:decrypt` | they read or change secrets (`config:show` prints passwords; `db:show` prints the connection's host, user and `DB_URL` as it is, a password in it included) |
| `make:*`, `install:*`, `vendor:publish` and the other `*:publish`, `storage:link`, `schema:dump`, `package:discover` | they write code or files into the release; changes go through the repository |
| `serve`, `dev`, `queue:*`, `schedule:*` (except `schedule:list`) | long-running processes; the server runs the app, and it has no queue workers or scheduler |
| `model:show` | it instantiates any class by name |
| any argument starting with `--env` (`--env=local`, `schedule:list --environment=…`) | Laravel reads it as the environment, which the server fixes |
| `migrate:status --path`, `--realpath` | they read migrations from another directory |
| `down --redirect=<another site>`, `down --refresh=<anything but seconds>`, `down --render`, `down --status` | the site would send every visitor elsewhere; options are written with `=` |
| `cache:clear <store>`, `cache:clear --locks` | only the default cache store; `--locks` also empties the database that holds the sessions (everyone is logged out) |

A command that is on neither list is refused until the owner adds it
(`artisan_refused`, with the list in the hint). The policy binds the owner
too: anything beyond it is done on the server.

## Variables and secrets of the community site

The gateway keeps part of the community site's `.env`: the variables
(configuration that is not secret, such as a feature flag) and the
secrets (passwords and keys, never shown back) that you set with the
commands of the [apps](apps.md#variables-and-secrets), with `suite` as the name.

> The applier runs with the community site's agentd, in its Pod. Where it is
> not installed, every change answers `app_env_unavailable` (503) and
> nothing is written. Listing works.

```sh
rapadura app env list suite                       # variables with values, secrets as fingerprints
rapadura app env set suite FEATURE_X=on           # a variable
rapadura app secret set suite PUSHER_APP_SECRET   # a secret: prompted, never on the command line
rapadura app env unset suite FEATURE_X
rapadura app env import suite .env.suite          # many variables in one change
rapadura app env apply-batch suite --set FEATURE_X=on --unset OLD   # variables and secrets in one change
rapadura app env history suite                    # every change: who, when, whether it applied
rapadura app env rollback suite 6                 # the owner only
rapadura app env apply suite                      # the owner only: write the block again
```

The secret page is <https://agents.rapadura.net/apps/suite/secrets>, and
`request_app_secret` gives an agent that link with `?key=KEY`.

**What a change does.** The gateway writes one block at the end of
`shared/.env`, between two marker lines, with every key it keeps:

```text
# >>> rapadura env (revision 7) >>>
# Written by rapadura. An edit here is lost at the next apply.
FEATURE_X='on'
# <<< rapadura env <<<
```

The rest of the file, the administrator's part, stays unchanged. The gateway
then runs `config:cache`. The site must return 200 on `/up` and `/`. In
maintenance mode, only `/up` is checked. Each change creates an environment
revision that records who made it and whether it applied.

**When it fails.** If the block is not written, `config:cache` fails or
the site does not answer 200 after the change, the gateway puts the old
`.env` back, runs `config:cache` again, checks the site again and puts the
old keys back in its store: nothing changed, and the answer is
`app_env_apply_failed` (502) with artisan's text, each secret's value
replaced by `[secret KEY]`, escaped or encoded forms of it too (quoted,
in JSON, in a URL). The history shows the attempt as `failed,
reverted`. Only what the change wrote is put back: when its block never
reached `.env`, the file stays as it is, and an older `.env` never comes
back. Once the gateway has stored a change, it finishes the apply, or the
revert, even when your connection drops. A key that the administrator's part also sets is refused
before anything changes (`app_env_apply_failed`, 409): root removes it
there first. The applier's other refusals (a deploy holding the lock of
`.env`, the file's owner or mode, damaged markers) are 409 too, and the
hint says what to do about that one.

**One change, one operation.** A change to the community site's
environment, the batch (`PUT /v1/sites/suite/env` with `set` and `unset`,
`apply_app_env`, `apply-batch`) included, is validated whole before
anything is written, then one revision and one `laravel.env` operation
(`rapadura ops show`). A batch that leaves the environment as it is makes
no revision and writes nothing (`changed: false`). The same guard as for
apps refuses a variable whose name or value looks like a secret's unless
the key is vouched for with `not_secret`; the kind you choose decides what
is confidential, never the guess. A change that waits for the owner
carries one secret, or variables only: send a secret alone.

**Three pointers.** `state` appears in every response and in `rapadura app env list`.
It shows the desired revision (the newest), the applied revision (the block
was written and `config:cache` ran), and the healthy revision (`/up` and `/`
answered). A change is `healthy` only when those checks pass. The running
workers pick up the block through `config:cache`; the scheduler runs the same
artisan.

**Degraded.** When a change failed and the revert did not complete (the old
`.env` did not come back, `config:cache` or the check after the revert
failed, or the store was not put back), the answer is `env_degraded` (502),
the history says `revert incomplete (DEGRADED, not restored)`, and `state`
is `degraded` with the reason: never "restored". Until the owner has
checked `.env` and `.env.rapadura-prev` in the community site's Pod and applied the
block again (`rapadura app env apply suite`), every other change is refused
with `env_degraded` (409).

**Who may do what.**

| | the owner | the owner's agent | a member | a member's agent |
|---|---|---|---|---|
| list the variables | yes | yes | yes | yes |
| see a secret's fingerprint | yes | no | yes | no |
| set or unset a variable | applies | applies | waits for the owner | waits for the owner |
| set or unset a secret | applies | no | waits for the owner | no |
| a protected key | applies | no | no | no |
| `APP_KEY`, `APP_ENV`, `APP_PREVIOUS_KEYS` | no | no | no | no |
| import | applies | applies | waits for the owner | waits for the owner |
| rollback, apply | applies | no | no | no |

A **member** is someone the owner gave access to the app
(`rapadurad admin artisan-access suite --grant <login>`).

**Protected keys.** Only the owner, as a person (the CLI, the page), sets
them; everyone else, the owner's agent included, gets `app_env_protected`
(403). A name that ends in `*` covers every key that starts with it.

| keys | what they decide |
|---|---|
| `APP_*` | the app itself: `APP_DEBUG=true` shows the environment on a public error page, `APP_URL` makes every link |
| `ADMIN_*`, `AUTH_*` | the admin account, the logins and the password resets |
| `DB_*`, `REDIS_*`, `CACHE_*`, `SESSION_*`, `QUEUE_*`, `MEMCACHED_*`, `DYNAMODB_*`, `BEANSTALKD_*` | where the data, the sessions and the jobs go |
| `MAIL_*` | where the mail goes, the password resets too |
| `AWS_*`, `FILESYSTEM_*`, `CLOUDFLARE_*`, `R2_*` | where the uploads go, and the keys to them |
| `LOG_*`, `SLACK_*`, `SENTRY_*` | where the logs and the errors go, with the data of the requests |
| `VITE_*`, `ASSET_URL`, `MIX_ASSET_URL` | where a page loads its scripts from (a build-time address too) |
| `TRUSTED_PROXIES`, `SANCTUM_STATEFUL_DOMAINS` | whom the site trusts for the visitor's address and for a login by cookie |
| `TELESCOPE_ENABLED`, `DEBUGBAR_ENABLED` | debug tools that show the requests, the queries and the environment |
| `BCRYPT_ROUNDS` | how hard the password hashes are to break |

- **`APP_KEY`, `APP_ENV` and `APP_PREVIOUS_KEYS`** stay with root, for
  everyone: they are not in the block. Laravel also decrypts cookies and
  signed URLs with each key in `APP_PREVIOUS_KEYS`, so a key someone else
  knows there is as bad as a known `APP_KEY`.
- **A member's change waits for the owner.** It is filed as a request
  (`laravel.env`, 202 with the request): nothing changes until the owner
  approves on <https://agents.rapadura.net/approvals>, on their `/me` page
  or with `rapadura approvals approve <id>`. The owner sees the keys, the
  value of each variable and the fingerprint of each secret (the first 12
  hex digits of its SHA-256; `printf %s "$value" | sha256sum`). The secret's
  value waits sealed on the gateway; it is deleted when the owner denies
  the request or after 7 days. Approved, the change applies as above, and
  its revision names the member and the request.
- A key has an effect only if a config file of the suite reads it with
  `env()`.

## Good to know

- **Changing the rest of `.env`.** The administrator's part (the database,
  `APP_KEY`, anything outside the block) is edited by root on the server;
  then anyone with access applies it with
  `rapadura artisan suite -- config:cache`.
- **Maintenance mode.** `down` takes the site offline for everyone with a
  503. With `--secret=<word>`, visiting `https://<host>/<word>` once lets
  your browser through. Every deploy ends with `up`, so a merge to `main`
  brings the site back even if someone put it down by hand.
- **No secrets in the output.** `about` and `db:table` show drivers,
  columns, indexes and table sizes, not passwords or connection settings.
- **Audit.** Every command, refused or not, lands in the audit log as
  `artisan.run`, with the values of `--secret=` and similar flags hidden.

## What a rollback does not undo

The community site deploy dumps the database and runs `migrate` before the
switch. Restoring an older release restores its code, but does not reverse
a migration from the newer release. Restore the earlier database dump to
reverse it. The rollback also does not undo external actions such as mail,
payments, or calls to other services. The same applies to apps in the apps
lane. Their containers run `migrate` at every start and do not start if it
fails. See [Apps](apps.md#what-a-rollback-does-not-undo).

## Prompts to try

```prompt
Check whether the community site (suite) is healthy using only read-only rapadura artisan commands (about and migrate:status). Report the environment summary, whether maintenance mode is on, and whether any migration is pending. Do not change configuration, clear caches, toggle maintenance mode, run migrations, touch any other app, or reveal secrets. If access is denied (not_found or grant_denied) or artisan_unavailable is returned, stop and tell me what failed and that the platform owner needs to grant access or check the service.
```

```prompt
The administrator changed .env on the community site (suite). Check my access first and ask for my confirmation before running rapadura artisan suite -- config:cache. Do not run any other artisan command, edit environment variables, request secrets, or touch another app. After I confirm, run config:cache with a request key, follow the operation, and check whether https://phpcomrapadura.org still answers cleanly. If access is denied, the command fails, the result is uncertain (uncertain_result), or the site does not answer, stop without retrying blindly and report the exact error and operation ID so the platform owner can investigate.
```

```prompt
Prepare to put the community site (suite) into maintenance mode with a one-time random bypass word (never reuse a password, token, or existing credential). First remind me that artisan down returns 503 to all visitors on https://phpcomrapadura.org and ask for my confirmation before running it. Do not change anything else, do not touch other apps, and do not run artisan up until I explicitly tell you to. If access is denied, a flag is refused, or the command fails or returns uncertain_result, stop and report the exact error and operation ID so I or the platform owner can act. After I confirm, run artisan down with a request key, follow the operation, verify maintenance mode is active, and give me the bypass URL.
```

```prompt
List the current variables and environment state of the community site (suite), then ask for my confirmation before setting FEATURE_X=on. Change only FEATURE_X on suite: do not touch protected keys, secrets, or other apps, and do not try to approve requests or roll back the environment. After I confirm, submit the change with a request key and follow the operation. If it waits for the owner, report the request number and do not claim it is applied; if it applies directly, report the confirmed desired, applied, and healthy revisions. If the gateway returns app_env_protected, grant_denied, env_degraded, or uncertain_result, stop without retrying blindly and explain the evidence and what the platform owner needs to inspect or approve.
```

## Errors

| code | when |
|---|---|
| `artisan_refused` | the command is outside the policy; the message says why, the hint what to do |
| `not_found` | no such app, or you have no access to it; `rapadura artisan apps` |
| `forbidden` | your token is read-only |
| `artisan_unavailable` | the Laravel lane is off on this gateway, or the server's list of apps is broken; tell the administrator |
| `app_env_unavailable` | the community site's environment is not on on this gateway (or its applier did not answer); nothing was written |
| `app_env_protected` | a protected key that only the owner sets, or `APP_KEY`, `APP_ENV` or `APP_PREVIOUS_KEYS`, which stay with root |
| `app_env_apply_failed` | the change did not apply: 502, the old `.env`, cache and keys are back; 409, the block was refused and nothing changed |

All codes: [error codes](/docs/errors.html).
