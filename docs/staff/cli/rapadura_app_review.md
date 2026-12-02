## rapadura app review

Mark the live version and the cron jobs of an app as reviewed by you, once you read the code your agents made

### Synopsis

An app's code reads every secret of the app. A version or a cron job that
an agent made while the app had no secret ran without your decision, so a
secret waits until you have read that code (app_code_unreviewed). Read
it, then mark it:

  rapadura versions agenda                 # who published what, and what is reviewed
  rapadura app cron list agenda
  rapadura app review agenda               # the live version and every job, reviewed by you
  rapadura app review agenda --version 3   # only if version 3 is still the live one
  rapadura app secret set agenda MAIL_PASSWORD

Your own publishes and jobs are reviewed by you when you make them, and an
agent's that you approve when you approve it. Only you can review: from an
agent's channel the gateway answers 403.

```
rapadura app review <host|slug> [flags]
```

### Options

```
  -h, --help          help for review
      --version int   the version you read; refused unless it is the live one
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

