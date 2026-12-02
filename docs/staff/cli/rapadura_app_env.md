## rapadura app env

An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

### Options

```
  -h, --help   help for env
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)
* [rapadura app env apply](rapadura_app_env_apply.md)	 - Write the environment as the gateway holds it into the app again, as a new revision; yours only, never an agent's
* [rapadura app env apply-batch](rapadura_app_env_apply-batch.md)	 - Change many keys in one go (one revision, one operation, one redeploy): --set, --secret, --unset, --file
* [rapadura app env history](rapadura_app_env_history.md)	 - List the revisions of the environment: what changed, who, when, whether it applied (never a value)
* [rapadura app env import](rapadura_app_env_import.md)	 - Set the variables of a .env file in one change (one revision, one redeploy); its secrets are listed for app secret set, never sent
* [rapadura app env list](rapadura_app_env_list.md)	 - List every key: a variable with its value, a secret with a fingerprint
* [rapadura app env rollback](rapadura_app_env_rollback.md)	 - Put revision N of the environment back (variables and secrets) and redeploy; yours only, never an agent's
* [rapadura app env set](rapadura_app_env_set.md)	 - Set one variable (listed to everyone who manages the app, given to the build); a secret goes through app secret set
* [rapadura app env unset](rapadura_app_env_unset.md)	 - Remove one variable; a live app is redeployed without it

