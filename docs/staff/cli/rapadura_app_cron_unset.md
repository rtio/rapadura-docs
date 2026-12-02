## rapadura app cron unset

Remove one job

```
rapadura app cron unset <host|slug> <name> [flags]
```

### Options

```
  -h, --help   help for unset
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app cron](rapadura_app_cron.md)	 - An app's scheduled commands (run inside the app's container by the tenants runtime)

