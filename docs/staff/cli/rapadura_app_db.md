## rapadura app db

Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)

### Synopsis

Attach and operate an owner-gated managed PostgreSQL database on an app.

Provisioning injects DB_CONNECTION, DB_HOST, DB_PORT, DB_DATABASE,
DB_USERNAME, DB_PASSWORD, and DATABASE_URL into the app runtime automatically
(never into the build step). Passwords are never shown on the CLI or API.

  rapadura app db create agenda --rationale "need transactional storage"
  rapadura app db status agenda --size
  rapadura app db caps agenda --memory 512 --cpus 1 --disk 4096
  rapadura app db rotate-password agenda
  rapadura app db dump agenda -o agenda.dump
  rapadura app db sqlite agenda
  rapadura app db migrate-sqlite agenda --create-schema
  rapadura app db cleanup-sqlite agenda --confirm-backup

### Options

```
  -h, --help   help for db
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)
* [rapadura app db caps](rapadura_app_db_caps.md)	 - Owner: update managed database memory, CPU, or non-shrinking disk caps
* [rapadura app db cleanup-sqlite](rapadura_app_db_cleanup-sqlite.md)	 - Owner: remove quarantined SQLite files after confirmed off-cluster PostgreSQL backups and soak window
* [rapadura app db create](rapadura_app_db_create.md)	 - Provision (owner) or request (staff) a managed PostgreSQL database
* [rapadura app db dump](rapadura_app_db_dump.md)	 - Stream a logical PostgreSQL dump (--format=custom) to a file or stdout
* [rapadura app db migrate-sqlite](rapadura_app_db_migrate-sqlite.md)	 - Fenced SQLite-to-PostgreSQL cutover with count, PK, checksum, and pg_dump verification
* [rapadura app db rotate-password](rapadura_app_db_rotate-password.md)	 - Rotate the managed database password and redeploy the app with the new secret
* [rapadura app db sqlite](rapadura_app_db_sqlite.md)	 - Inspect SQLite databases and quarantined migration backups in /data
* [rapadura app db status](rapadura_app_db_status.md)	 - Show managed database status, caps, injected keys, and optional size

