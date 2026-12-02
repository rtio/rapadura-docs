## rapadura logs

Show recent access-log lines for a hotsite

```
rapadura logs <host|slug> [flags]
```

### Options

```
  -h, --help        help for logs
  -n, --lines int   number of lines (default 200)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

