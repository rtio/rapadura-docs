---
name: rapadura-staff
description: Staff-only supplement to the rapadura skill for organization staff/organizers and the platform owner. Covers container apps (PHP 8.4, Laravel, Node 22 on the Kubernetes tenants runtime), the community Laravel site (suite on phpcomrapadura.org), organizer allowances, exact plans, operations tracking, and experimental recipe services. Use only for accounts with staff/organizer or owner access.
---

# rapadura (staff supplement)

This supplement covers capabilities restricted to organization staff/organizers
and the platform owner. For static hotsites on `rapadura.space`, public
profiles, Explore and starter recipes, use the public skill at
`https://agents.rapadura.net/skill.md`.

Always verify the caller's actual allowance with `show_limits` (`rapadura
limits --json`) and `list_apps` (`rapadura artisan apps --json`) before
proposing app or community-site actions. Ordinary invited members have
`apps_allowed: false` and no community-site access.

## Apps (Kubernetes tenants runtime)

- An organizer account gets `10` retained projects (`RAPADURA_ORGANIZER_MAX_SITES=10`)
  and `1` container app by default (`RAPADURA_APPS_MAX_PER_USER=1`; default
  caps 512 MB RAM, 1 vCPU, 2048 MB `/data` disk, 256 PIDs). Deleted apps count
  against both limits until the owner purges them.
- Create and publish: `rapadura app create <slug> --runtime php8.4|node22 --json`
  (or `create_app`), then `rapadura publish ./dir --site <slug> --json` (or
  `publish_site` with `runtime` when creating). Source builds run on the
  Kubernetes tenants runtime (`composer install --no-dev`, `npm ci && npm run
  build`); `.env*`, keys and `.git` are refused.
- Variables vs. secrets:
  - Set non-secret variables with `rapadura app env set <host> KEY=value`,
    `set_app_env`, or a validated batch (`apply_app_env` / `rapadura app env
    apply-batch`). Listings show variable values and pass them to builds.
  - Never ask the person to paste a secret value into chat. Call
    `request_app_secret` (host, key) and return the protected browser link
    (`https://agents.rapadura.net/apps/<host>/secrets`) or the CLI command
    `rapadura app secret set <host> KEY`. Secrets are never returned by any
    API, never passed to builds, and never removed by an agent.
  - For `.env` files, never read or transmit secret values: give the person
    `rapadura app env import <host> .env --dry-run` for their own terminal.
- Code gate on apps with secrets (`show_site`: `app.code_gate: true`):
  - An agent's `publish_site` builds an isolated image (variables only, no
    secrets) and finishes with operation state `succeeded`, reason `held` — it
    is **NOT live**. `set_app_cron` (with a new command) and `set_app_env` /
    `unset_app_env` / `apply_app_env` also wait for approval (`pending`).
  - Report the operation ID, held version or pending request ID, and where the
    person decides (`rapadura approvals approve <id>` or
    `https://agents.rapadura.net/me`). Never try to decide or ask for
    `rapadura app agent-code ... allow`.
  - Code published or scheduled by an agent before the app had a secret is
    unreviewed (`app_code_unreviewed`). Tell the person to inspect it and run
    `rapadura app review <host>` before adding secrets; an agent cannot review
    code or roll back to unreviewed code on an app with secrets.
- Environment state: always report `desired`, `applied` and `healthy`
  revisions from `list_app_env`. Never roll back an environment from an agent;
  give the person `rapadura app env rollback <host> <N>`.
- Scheduled commands: `rapadura app cron set <host> <name> "<schedule>" -- <cmd...>`
  (or `set_app_cron`). Schedules: `hourly`, `daily`, `weekly`, `every Nm`
  (N >= 5), `every Nh`, `daily at HH:MM`.
- Logs, versions, rollback, delete: `rapadura app logs <host>` (`site_logs`),
  `rapadura versions`, `rapadura rollback`, `rapadura sites delete|restore`.
  Ask for the person's confirmation before creating/publishing an app, rolling
  back a version, deleting an app, or applying live environment or cron
  changes; read-only inspection, dry-run plans, and explicitly requested
  restores of retained deleted apps do not require an extra confirmation pause
  (never recreate a purged app or publish new code).
- Details: https://agents.rapadura.net/docs/staff/en/apps.md

## The community site (Laravel — `suite`)

- `suite` is the PHP Com Rapadura community site at `https://phpcomrapadura.org`
  running in the cluster's `community-suite` namespace. Do not publish to it;
  code deploys via merges to `main` in `PHPcomRapadura/suite`.
- `rapadura artisan apps --json` (`list_apps`) lists apps the caller may
  operate. Missing access returns `not_found`.
- `rapadura artisan suite -- <args> --json` (`artisan` with `{"app":"suite","args":[...]}`)
  runs policy-filtered artisan without prompts. Allowed: `about`, `env`,
  `list`, `help`, `route:list`, `migrate:status`, `schedule:list`,
  `event:list`, `db:table`, `optimize[:clear]`,
  `config|route|view|event:cache|clear`, `clear-compiled`, `cache:clear`
  (default store, no `--locks`), `cache:forget`, `down` (`--retry=`,
  `--refresh=`, `--secret=`, `--with-secret`, `--redirect=/local-path`), `up`,
  `auth:clear-resets`, `sanctum:prune-expired`. Use full command names (no
  abbreviations), `=` for options, never `--env`.
- `down` takes the site offline for everyone: confirm with the person first,
  offer `--secret=<word>` using a one-time random bypass word (never reuse a
  password, token, or existing credential), and run `up` only when explicitly
  asked. Confirm with the person before running `config:cache` as well.
- Environment commands also accept `suite` as `host`; confirm with the person
  before proposing or applying live environment changes, and stop without
  blind retries on `env_degraded` or `uncertain_result`. Non-owner changes wait
  for owner approval; protected keys (`APP_*`, `DB_*`, `MAIL_*`, `AWS_*`,
  `R2_*`, `VITE_*`, etc.) are owner-only (`app_env_protected`); `APP_KEY`,
  `APP_ENV` and `APP_PREVIOUS_KEYS` remain root-only.
- Details: https://agents.rapadura.net/docs/staff/en/laravel.md

## Plans, operations and safe retries

- Use `plan_change` (`rapadura plan`) before risky changes to inspect the
  canonical plan, digest, approval requirements and rollback limits.
- Approval binds the exact artifact and environment digest: `stale_approval`
  requires a fresh plan and approval, never a workaround.
- Give every write a `request_key` (`Idempotency-Key` in HTTP, `--request-key`
  in CLI). After uncertain delivery, repeat the **exact same change with the
  same key**, or read its operation (`get_operation` / `rapadura ops show`).
  Never reuse a key for a different change (`request_key_conflict`).
- `queued`, `running`, `awaiting_approval` and `operation_not_final` are not
  completion. `succeeded` with reason `held` is NOT live.
- On `needs_attention`, `uncertain_result` or `env_degraded`, stop writing and
  involve the platform owner. Do not cancel or blindly retry.
- `cancel_operation` stops queued work or asks running work to stop at its
  next safe point; it never undoes completed effects.
- Details: https://agents.rapadura.net/docs/staff/en/operations.md and
  https://agents.rapadura.net/docs/staff/en/plans.md

## Recipe services (Experimental)

- Contact forms (`RAPADURA_RECIPES_FORMS`) and trivia rooms
  (`RAPADURA_RECIPES_TRIVIA`) are Experimental and off by default.
- Check `rapadura recipe readiness ID [--site HOST]` first.
- Recipe actions (`recipe.form.manage`, `recipe.form.read`,
  `recipe.room.manage`) are opt-in per exact host and never in default grants.
- Details: https://agents.rapadura.net/docs/staff/en/recipe-services.md
