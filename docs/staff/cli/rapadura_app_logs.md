## rapadura app logs

What the app's container printed (its logs in the tenants runtime)

```
rapadura app logs <host|slug> [flags]
```

### Options

```
  -h, --help        help for logs
  -n, --lines int   how many lines (max 2000) (default 200)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

