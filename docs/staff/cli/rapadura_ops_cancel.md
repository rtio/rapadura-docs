## rapadura ops cancel

Ask an operation to stop at its next safe point (what ran is not undone)

### Synopsis

Ask an operation to stop at its next safe point; what ran is not undone. An operation that needs attention is not cancelled by you: the owner resolves it after a look at the app (rapadura admin ops resolve), and only the owner, in a terminal of their own, closes it with a cancel.

```
rapadura ops cancel ID [flags]
```

### Options

```
  -h, --help   help for cancel
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura ops](rapadura_ops.md)	 - Follow the changes you made: show, list, cancel, wait

