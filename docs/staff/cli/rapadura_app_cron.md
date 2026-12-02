## rapadura app cron

An app's scheduled commands (run inside the app's container by the tenants runtime)

### Options

```
  -h, --help   help for cron
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)
* [rapadura app cron list](rapadura_app_cron_list.md)	 - List the jobs
* [rapadura app cron set](rapadura_app_cron_set.md)	 - Add or replace one job: a name, a schedule (hourly, daily, weekly, "every 5m", "every 2h", "daily at 03:30") and the command
* [rapadura app cron unset](rapadura_app_cron_unset.md)	 - Remove one job

