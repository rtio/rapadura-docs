## rapadura app

Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

### Synopsis

An app is code (PHP or Laravel on php8.4, Node on node22) that the platform
builds and runs in a container of its own in the tenants runtime (the
Kubernetes cluster, one namespace per app), reached at
https://<slug>.rapadura.net like a hotsite: 512 MB, 1 vCPU, 2 GB of disk and
256 processes by default, SQLite at /data/database.sqlite, its own user
namespace and network, nothing of the LAN.

  rapadura app create agenda --runtime php8.4
  rapadura publish ./agenda --site agenda            # built on the server, then live
  rapadura app env set agenda APP_URL=https://agenda.rapadura.net   # a variable
  rapadura app env import agenda .env                # its variables in one change; its secrets listed
  rapadura app secret set agenda MAIL_PASSWORD       # a secret: prompted, or stdin
  rapadura app env list agenda                       # variables with values, secrets as fingerprints
  rapadura app env history agenda                    # every change; rapadura app env rollback agenda 3
  rapadura app env set suite FEATURE_X=on            # the community site's .env (members: the owner approves)
  rapadura app cron set agenda schedule "every 5m" -- php artisan schedule:run
  rapadura app logs agenda -n 100
  rapadura versions agenda; rapadura rollback agenda 1
  rapadura sites delete agenda --yes; rapadura sites restore agenda
  rapadura app agent-code agenda allow               # your agents' code runs without asking
  rapadura app review agenda                         # you read the live code your agent made

Once an app has a secret, a publish, a new cron command or a change to the
environment from your agents (MCP) waits for your decision: rapadura
approvals, then approve or deny, or the "Code from your agents" section of
your page on the gateway (/me). Before that, a secret waits until you have
reviewed the code your agents made: rapadura app review.

The lane is on when the owner has pointed the gateway at the tenants runtime;
otherwise every command here answers apps_unavailable.

### Options

```
  -h, --help   help for app
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura app agent-code](rapadura_app_agent-code.md)	 - Whether your agents' publishes, new cron commands and environment changes on an app with secrets wait for your decision (ask, the default) or run at once (allow)
* [rapadura app caps](rapadura_app_caps.md)	 - Owner: an app's memory, CPU, disk and process caps, applied on its next publish or rollback
* [rapadura app create](rapadura_app_create.md)	 - Reserve a hostname for a new app
* [rapadura app cron](rapadura_app_cron.md)	 - An app's scheduled commands (run inside the app's container by the tenants runtime)
* [rapadura app db](rapadura_app_db.md)	 - Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)
* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment
* [rapadura app logs](rapadura_app_logs.md)	 - What the app's container printed (its logs in the tenants runtime)
* [rapadura app review](rapadura_app_review.md)	 - Mark the live version and the cron jobs of an app as reviewed by you, once you read the code your agents made
* [rapadura app run](rapadura_app_run.md)	 - Run a one-off command against an app's live release image and environment
* [rapadura app secret](rapadura_app_secret.md)	 - An app's secrets: passwords, tokens, keys; set by you only, never shown back, kept out of the build

