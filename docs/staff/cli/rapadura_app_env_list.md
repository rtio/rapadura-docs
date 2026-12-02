## rapadura app env list

List every key: a variable with its value, a secret with a fingerprint

```
rapadura app env list <host|slug> [flags]
```

### Options

```
  -h, --help   help for list
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

