## rapadura whoami

Show the signed-in user and token; --full adds your sites, machines and agents, actions and requests

```
rapadura whoami [flags]
```

### Options

```
      --full   everything the /me page shows: sites, tokens and connectors, recent actions and refusals, requests
  -h, --help   help for whoami
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

