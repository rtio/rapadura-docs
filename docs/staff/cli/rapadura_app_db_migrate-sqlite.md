## rapadura app db migrate-sqlite

Fenced SQLite-to-PostgreSQL cutover with count, PK, checksum, and pg_dump verification

```
rapadura app db migrate-sqlite <host|slug> [flags]
```

### Options

```
      --create-schema        create missing PostgreSQL tables from SQLite column definitions
      --dry-run              inspect compatibility and row counts without modifying PostgreSQL or stopping the app
  -h, --help                 help for migrate-sqlite
      --skip-tables string   comma-separated table names to exclude from migration
      --source string        relative path to SQLite file inside /data (optional when only one exists)
      --truncate-target      truncate non-empty target PostgreSQL tables before loading
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app db](rapadura_app_db.md)	 - Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)

