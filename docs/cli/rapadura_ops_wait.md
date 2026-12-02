## rapadura ops wait

Wait until an operation is final; exit 0 succeeded, 1 failed or cancelled, 2 needs attention, 3 timed out

```
rapadura ops wait ID [flags]
```

### Options

```
  -h, --help               help for wait
      --timeout duration   give up after this long (0 waits for ever) (default 10m0s)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura ops](rapadura_ops.md)	 - Follow the changes you made: show, list, cancel, wait

