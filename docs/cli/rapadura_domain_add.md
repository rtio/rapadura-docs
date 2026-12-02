## rapadura domain add

Ask the owner to map a custom domain to a static hotsite

```
rapadura domain add <site> <domain> [flags]
```

### Options

```
  -h, --help            help for add
      --reason string   why, in one sentence; shown to the owner
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura domain](rapadura_domain.md)	 - Custom domains for static hotsites: request one (owner approves), list, remove

