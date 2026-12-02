## rapadura app env import

Set the variables of a .env file in one change (one revision, one redeploy); its secrets are listed for app secret set, never sent

### Synopsis

import reads a .env file (- reads stdin) and sets its variables in one
change: the gateway checks every key first and writes all of them or none,
makes one revision of the environment and redeploys a live app once.

The file: KEY=value lines, export KEY=value, # comments, blank lines, values
in single quotes (literal) or double quotes (\n, \t, \", \\). Nothing is
expanded: ${OTHER} stays those characters. A value on more than one line is
refused: base64 it. A key set twice: the last line wins, and you are told.

A secret is never imported: a key whose name looks like a secret's (KEY,
TOKEN, SECRET, PASSWORD...), whose value is a URL with a password, or that
is a secret of the app now stays here, and the command lists it at the end
with rapadura app secret set <app> KEY, which prompts for the value.
--not-secret KEY,KEY vouches for names whose values are public (a
publishable key); a URL with a password is a secret regardless.

  rapadura app env import agenda .env --dry-run     # the plan, nothing changed
  rapadura app env import agenda .env
  rapadura app env import agenda .env.production --prune --not-secret VITE_PUSHER_APP_KEY
  grep ^MAIL_ .env | rapadura app env import agenda -

--prune also removes the app's variables that are not in the file (never a
secret, never a key of the file kept out as a secret).

```
rapadura app env import <host|slug> <file|-> [flags]
```

### Options

```
      --dry-run              show what the import would set, leave, remove and refuse; change nothing
  -h, --help                 help for import
      --not-secret strings   KEY,KEY whose values are public although their names look like a secret's (a URL with a password is a secret regardless)
      --prune                also remove the app's variables that are not in the file (never a secret)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

