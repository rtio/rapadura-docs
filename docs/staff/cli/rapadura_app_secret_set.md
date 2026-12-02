## rapadura app secret set

Set one secret; the value comes from a prompt (no echo) or stdin, never the command line

```
rapadura app secret set <host|slug> <KEY> [flags]
```

### Options

```
  -h, --help   help for set
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app secret](rapadura_app_secret.md)	 - An app's secrets: passwords, tokens, keys; set by you only, never shown back, kept out of the build

