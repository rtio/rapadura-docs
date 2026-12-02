## rapadura app caps

Owner: an app's memory, CPU, disk and process caps, applied on its next publish or rollback

```
rapadura app caps <host|slug> [flags]
```

### Options

```
      --cpus float     vCPUs (default 1, at most 4)
      --disk int       disk in MB (default 2048, at most 20480)
  -h, --help           help for caps
      --memory int     memory in MB (default 512, at most 4096)
      --pids int       processes (default 256, at most 1024)
      --replicas int   pod replicas (default 1, at most 3; >1 requires managed PostgreSQL, zero active SQLite files, and external uploads such as Cloudflare R2)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

