## rapadura app cron set

Add or replace one job: a name, a schedule (hourly, daily, weekly, "every 5m", "every 2h", "daily at 03:30") and the command

```
rapadura app cron set <host|slug> <name> <schedule> -- <command...> [flags]
```

### Options

```
  -h, --help   help for set
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app cron](rapadura_app_cron.md)	 - An app's scheduled commands (run inside the app's container by the tenants runtime)

