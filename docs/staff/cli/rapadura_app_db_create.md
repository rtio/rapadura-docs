## rapadura app db create

Provision (owner) or request (staff) a managed PostgreSQL database

```
rapadura app db create <host|slug> [flags]
```

### Options

```
      --cpus float         CPU cap in vCPUs (default 0.5, max 1)
      --disk int           disk cap in MiB (default 2048, max 4096)
      --engine string      database engine (postgres) (default "postgres")
  -h, --help               help for create
      --memory int         memory cap in MiB (default 256, max 1024)
      --rationale string   why this app needs a managed database (shown to the owner)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app db](rapadura_app_db.md)	 - Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)

