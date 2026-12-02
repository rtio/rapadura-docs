## rapadura app env set

Set one variable (listed to everyone who manages the app, given to the build); a secret goes through app secret set

### Synopsis

set stores a variable: configuration that is not secret, such as APP_URL,
MAIL_HOST or a feature flag. Its value is listed by env list (to you, the
owner and your agents), the build step gets it at the next publish, and a
live app is redeployed with it at once (the same version, a new container).

A password, a token, a private key or a URL with a password is a secret:
set it with rapadura app secret set, which prompts for it. A variable whose
name looks like a secret's (KEY, TOKEN, SECRET, PASSWORD...) is refused;
give --not-secret when the value is public, such as a publishable key.

  rapadura app env set agenda APP_URL=https://agenda.rapadura.net
  rapadura app env set agenda VITE_PUSHER_APP_KEY=4f2a1c --not-secret

```
rapadura app env set <host|slug> <KEY=value> [flags]
```

### Options

```
  -h, --help         help for set
      --not-secret   the value is public although its name looks like a secret's (a URL with a password is a secret regardless)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app env](rapadura_app_env.md)	 - An app's variables: configuration that is not secret (list shows the secrets too, as fingerprints); the history and rollback of the whole environment

