## rapadura app run

Run a one-off command against an app's live release image and environment

### Synopsis

Run a one-off command in an ephemeral container using the app's live
version image and runtime environment (including injected DB credentials).

On an app with secrets or a managed database under agent_code=ask, agent tokens
queue an app.code approval request instead of running immediately.

  rapadura app run agenda -- php artisan migrate --force

```
rapadura app run <host|slug> -- <command...> [flags]
```

### Options

```
  -h, --help          help for run
      --timeout int   timeout in seconds (0 uses server default, max 600)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

