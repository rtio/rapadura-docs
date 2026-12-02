## rapadura app db caps

Owner: update managed database memory, CPU, or non-shrinking disk caps

```
rapadura app db caps <host|slug> [flags]
```

### Options

```
      --cpus float   CPU cap in vCPUs (at most 1)
      --disk int     disk cap in MiB (cannot shrink, at most 4096)
  -h, --help         help for caps
      --memory int   memory cap in MiB (at most 1024)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app db](rapadura_app_db.md)	 - Managed PostgreSQL database for an app (create, status, caps, rotate-password, dump, migrate-sqlite)

