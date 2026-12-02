## rapadura app db sqlite

Inspect SQLite databases and quarantined migration backups in /data

```
rapadura app db sqlite <host|slug> [flags]
```

### Options

```
  -h, --help   help for sqlite
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app db](rapadura_app_db.md)	 - Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)

