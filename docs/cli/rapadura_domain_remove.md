## rapadura domain remove

Detach a custom domain from a hotsite (no approval needed)

```
rapadura domain remove <site> <domain> [flags]
```

### Options

```
  -h, --help   help for remove
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura domain](rapadura_domain.md)	 - Custom domains for static hotsites: request one (owner approves), list, remove

