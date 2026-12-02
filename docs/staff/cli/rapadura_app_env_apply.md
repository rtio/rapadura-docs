## rapadura app env apply

Write the environment as the gateway holds it into the app again, as a new revision; yours only, never an agent's

### Synopsis

apply writes the whole environment again, as the gateway holds it, and
records it as a new revision "apply". For a Laravel app such as suite (the
community site, the owner only) the block of its .env is written again,
config:cache runs and /up and / are checked; a failure puts the old .env
back. Use it for the first, empty apply when the lane is turned on, or to
repair the block after a revert that did not complete. For an app, the
environment is sent to the tenants runtime again and a live version is
redeployed with it.

  rapadura app env apply suite

```
rapadura app env apply <host|slug|app> [flags]
```

### Options

```
  -h, --help   help for apply
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

