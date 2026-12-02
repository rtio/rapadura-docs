## rapadura app env rollback

Put revision N of the environment back (variables and secrets) and redeploy; yours only, never an agent's

### Synopsis

rollback puts back every key of revision N with its kind and value: the
keys of now that N did not have go, secrets included, and a key that was a
variable in N is a variable again. A live app is redeployed with it at
once, and the rollback is a new revision, so you can undo it the same way.
An agent's tools cannot do this, because a rollback can remove a secret or
make it a variable; give the command yourself.

Every value of N is opened first: a key that did not decrypt when N was made
(the gateway's key had changed) refuses the rollback (env_rollback_unreadable)
and names the keys; set them again, then roll back. Nothing is put back in
part.

  rapadura app env history agenda
  rapadura app env rollback agenda 3

```
rapadura app env rollback <host|slug> <N> [flags]
```

### Options

```
  -h, --help   help for rollback
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

