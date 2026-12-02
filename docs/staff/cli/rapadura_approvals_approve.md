## rapadura approvals approve

Approve a request and run it now (the owner; for app.code also the owner of the app)

```
rapadura approvals approve <id> [flags]
```

### Options

```
  -h, --help   help for approve
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura approvals](rapadura_approvals.md)	 - List approval requests (owner: everyone's; otherwise yours and your agents' code) and decide them

