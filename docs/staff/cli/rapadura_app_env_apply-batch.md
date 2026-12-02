## rapadura app env apply-batch

Change many keys in one go (one revision, one operation, one redeploy): --set, --secret, --unset, --file

### Synopsis

apply-batch changes the environment of an app in one request: the gateway
checks every entry first and writes all of them or none (a refused entry
leaves the desired configuration as it was), then makes one revision and one
operation, redeploys a live app once and reads back that the serving
container runs the new environment. When it does not come up healthy the
previous environment is sent back and verified; if that fails too the state
is degraded and nothing else changes until you apply a revision that passes.
A batch that leaves the environment as it is changes nothing and says so.

  --set KEY=value     a variable (listed, given to the build); repeatable
  --file .env         every key of the file as a variable; repeatable
  --secret KEY        a secret: the value is prompted for (no echo) or read
                      from stdin, never on the command line; repeatable
  --unset KEY         remove a key of either kind; repeatable
  --not-secret KEY    the variable's name looks like a secret's but its value
                      is public (the guard refuses a name like TOKEN or KEY
                      otherwise; a URL with a password is refused regardless)
  --dry-run           check and show the plan, change nothing
  --request-key K     repeat it on a retry: the retry returns the operation
                      the first call made

  rapadura app env apply-batch agenda --set APP_URL=https://agenda.rapadura.net --unset OLD_FLAG --dry-run
  rapadura app env apply-batch agenda --file .env.production --secret MAIL_PASSWORD
  rapadura app env apply-batch suite --set MAIL_FROM_NAME="PHP Com Rapadura"

```
rapadura app env apply-batch <host|slug|app> [flags]
```

### Options

```
      --dry-run              check the batch and show what it would do; change nothing
      --file stringArray     a .env file whose keys are set as variables (- is stdin); repeatable
  -h, --help                 help for apply-batch
      --not-secret strings   KEY,KEY: variables whose names look like a secret's but whose values are public
      --request-key string   1 to 128 printable characters, repeated on a retry (the retry returns the same operation)
      --secret stringArray   KEY: set a secret, its value prompted for or read from stdin; repeatable
      --set stringArray      KEY=value: set a variable; repeatable
      --unset stringArray    KEY: remove a key; repeatable
```

### Options inherited from parent commands

```
      --gateway string   gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json             machine-readable JSON output
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

