## rapadura sites delete

Take a hotsite offline (files kept for restore)

```
rapadura sites delete <host|slug> [flags]
```

### Options

```
  -h, --help   help for delete
      --yes    confirm deletion
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura sites](rapadura_sites.md)	 - List, create, inspect, delete and restore hotsites

