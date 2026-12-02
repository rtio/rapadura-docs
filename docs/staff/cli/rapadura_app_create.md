## rapadura app create

Reserve a hostname for a new app

### Synopsis

Reserve a hostname for a new app.

With a slug the app gets that name. Without one, a gateway that has a hosting
zone generates a fun name there and prints it; a retry with the same
--request-key returns that same app.

Pass --db postgres to also request or attach a managed PostgreSQL database.

```
rapadura app create [slug] [flags]
```

### Options

```
      --db string          also attach a managed database (postgres)
      --db-cpus float      managed database CPU cap in vCPUs
      --db-disk int        managed database disk cap in MiB
      --db-memory int      managed database memory cap in MiB
  -h, --help               help for create
      --rationale string   why the database is needed (sent to owner approval)
      --runtime string     php8.4 (PHP or Laravel: composer install, SQLite by default) or node22 (npm ci, npm run build, npm start)
      --title string       human title
      --zone string        parent domain (default: the gateway's first zone)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

