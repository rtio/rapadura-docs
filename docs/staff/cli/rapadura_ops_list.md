## rapadura ops list

List your operations, newest first

```
rapadura ops list [flags]
```

### Options

```
  -h, --help           help for list
      --host string    only this site's operations
      --state string   only this state (queued, running, succeeded, failed, cancelled, needs_attention, awaiting_approval)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura ops](rapadura_ops.md)	 - Follow the changes you made: show, list, cancel, wait

