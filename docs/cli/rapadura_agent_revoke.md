## rapadura agent revoke

Revoke an agent's token: its new actions stop within a minute, work not started is cancelled

```
rapadura agent revoke ID [flags]
```

### Options

```
  -h, --help   help for revoke
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura agent](rapadura_agent.md)	 - Give an agent a token of its own, with the apps and actions it may use

