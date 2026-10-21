# Apps

Besides hotsites, rapadura runs **apps**: code of your own (a Laravel or
plain PHP app, a Node app) in a container of its own on the tenants VM,
reached at `https://<slug>.rapadura.net` like a hotsite, published with
the same `rapadura publish` and rolled back with the same `rapadura
rollback`. The platform builds it on the server, runs it under caps, and
keeps every version's source for rollback.

An app is for staff; the owner turns the lane on. While it is off every
command on this page answers `apps_unavailable`.

## What you get

- **A runtime**: `php8.4` (Debian 13, PHP 8.4 FPM behind nginx, composer,
  node for the assets) or `node22` (Node 22). The platform owns the image;
  you ship your source, nothing else.
- **A build on the server**: `composer install --no-dev` when there is a
  `composer.json`, `npm ci && npm run build` when `package.json` has a
  `build` script (php8.4); `npm ci` (or `npm install`) and `npm run build`
  (node22). The build runs in a throwaway container with no access to the
  LAN, under its own memory, CPU and time caps (10 minutes).
- **A container per version**, started beside the old one, health-checked,
  then switched; the old one is stopped only once the new one answers.
  The root filesystem is read-only; `/data` is yours (2 GB by default),
  `/tmp` is a tmpfs. **Caps**: 512 MB of memory, 1 vCPU, 256 processes.
  No capabilities, no new privileges, its own user namespace (root inside
  is nobody outside), a network of your own: another tenant's app is as
  far from yours as another server, and the LAN is unreachable.
- **An environment** you set with `rapadura app env`: sealed in the
  gateway's store, handed to the server at every deploy, never shown back.
- **Scheduled commands** (`rapadura app cron`), run inside your container
  by the server's timers, at least five minutes apart.
- **Logs**: what your app prints (`rapadura app logs`), from the server's
  journal.
- **Versions**: every publish keeps its source; `rapadura rollback` runs
  the kept image again, or builds it again from the source if the server
  no longer has it. `rapadura versions` lists them.

Not (yet): custom domains on apps, a database server (SQLite in `/data`
is the default; a MariaDB sidecar is the owner's call, later), more than 3
apps per person (the owner raises it), previews per version.

## Create and publish

```sh
rapadura app create agenda --runtime php8.4
rapadura publish ./agenda --site agenda
```

Or in one go: `rapadura publish ./agenda --site agenda --create --runtime
php8.4`. The receipt says how long the build took, when the container got
healthy and how long the switch was:

```text
Agenda is live at https://agenda.rapadura.net (version 1).
  live: https://agenda.rapadura.net
  version: 1 (212 files, 0.9 MB)
  build: 41.3s on the tenants VM, healthy after 1830 ms, switched in 620 ms
```

What travels: your tree without `.git`, `node_modules`, `vendor`,
`.env*`, keys and credential files (those are refused outright: see
[Rules and limits](rules.md)). `vendor/` and `node_modules/` come back
from the build.

### php8.4 and Laravel

Your `public/` is the document root (or the tree itself without one).
A Laravel app gets, at build time, `storage/` and `bootstrap/cache` linked
into `/data` (the image is read-only), and at start the directories made,
`DB_CONNECTION=sqlite` with `DB_DATABASE=/data/database.sqlite` unless
your environment says otherwise, `LOG_CHANNEL=stderr` (so `app logs` has
them), file cache and sessions, `QUEUE_CONNECTION=sync`, and `php artisan
migrate --force` when `database/migrations` exists (set
`RAPADURA_MIGRATE=0` in the environment to stop that). Set `APP_KEY` and
`APP_URL` with `rapadura app env` before the first visit:

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net
php artisan key:generate --show | sed 's/^/APP_KEY=/' | cut -d= -f2- | rapadura app env set agenda APP_KEY
```

### node22

`npm start` (or `node server.js`, `index.js`, `app.js`) with `PORT=8080`,
`NODE_ENV=production` and `DATA_DIR=/data`. Listen on `process.env.PORT`.

## Environment

```sh
rapadura app env list agenda
rapadura app env set agenda MAIL_HOST=smtp.example.org      # configuration, on the command line
rapadura app env set agenda MAIL_PASSWORD                   # a secret: prompted, not echoed
pass show smtp | rapadura app env set agenda MAIL_PASSWORD  # or piped
rapadura app env unset agenda MAIL_PASSWORD
```

Every change is sealed with a key only the gateway has, handed to the
server with the whole environment, and **applied at once** when a version
is live: the same version runs again in a new container with the new
file, through the same health check and switch. Nobody, through no
command or tool, reads a value back: `env list` shows who set each key,
when, and the first 12 hex digits of the value's SHA-256, enough to check
"is it what I pasted" with `sha256sum`. An agent can set configuration;
for a password or a token, run `env set KEY` yourself so the value never
enters the agent's conversation.

Keys are `A-Z`, digits and `_`; a value is one line of at most 4 KiB
(base64 a certificate). At most 100 keys.

## Scheduled commands

```sh
rapadura app cron set agenda schedule "every 5m" -- php artisan schedule:run
rapadura app cron set agenda report "daily at 03:30" -- php artisan report:send
rapadura app cron list agenda
rapadura app cron unset agenda report
```

Schedules: `hourly`, `daily`, `weekly`, `every Nm` (N from 5 to 1440),
`every Nh` (1 to 24), `daily at HH:MM`. The command runs inside the live
container as the app user, with a ten-minute limit; at most 10 jobs. A
Laravel app's scheduler is the one job above.

## Logs, versions, rollback, delete

```sh
rapadura app logs agenda -n 200     # what the container printed, newest last
rapadura versions agenda
rapadura rollback agenda 1
rapadura sites delete agenda --yes  # stopped on the server, a 410 page at the address, everything kept
rapadura sites restore agenda       # the last live version runs again
```

A deleted app keeps its versions, its environment and its `/data` until
the owner purges it (`rapadura admin purge-site`), which removes the
images and the data for good. Deleted apps count against your 3.

## Caps

The owner can raise an app's caps within the server's ceiling (4 GB, 4
vCPU, 20 GB, 1024 processes); they apply on the app's next publish or
rollback:

```sh
rapadura app caps agenda --memory 1024 --cpus 2 --disk 4096
```

## Agents

The MCP tools mirror the CLI: `create_app`, `publish_site` (with
`runtime` when creating), `list_app_env`, `set_app_env`, `unset_app_env`,
`list_app_cron`, `set_app_cron`, and the hotsite tools `list_versions`,
`rollback_site`, `site_logs`, `delete_site`, `restore_site` on an app.
`list_zones` says whether the lane is on (`apps.enabled`) and which
runtimes exist.
