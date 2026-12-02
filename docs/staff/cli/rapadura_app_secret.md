## rapadura app secret

An app's secrets: passwords, tokens, keys; set by you only, never shown back, kept out of the build

### Synopsis

A secret is a value only you set, at a prompt here or on the app's secret
page in the browser, and nobody reads back, the owner included: listings show
a fingerprint (the first 12 hex digits of its SHA-256; compare with
printf %s "$value" | sha256sum). The running container gets it as an
environment variable; the build step never does. No agent tool takes a
secret's value: an agent asks you with request_app_secret.

  rapadura app secret set agenda MAIL_PASSWORD           # prompts, no echo
  pass show smtp | head -n1 | rapadura app secret set agenda MAIL_PASSWORD
  php artisan key:generate --show | rapadura app secret set agenda APP_KEY
  rapadura app secret list agenda
  rapadura app secret unset agenda MAIL_PASSWORD

### Options

```
  -h, --help   help for secret
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)
* [rapadura app secret list](rapadura_app_secret_list.md)	 - List the secrets with who set them and a fingerprint of each
* [rapadura app secret set](rapadura_app_secret_set.md)	 - Set one secret; the value comes from a prompt (no echo) or stdin, never the command line
* [rapadura app secret unset](rapadura_app_secret_unset.md)	 - Remove one secret; a live app is redeployed without it

