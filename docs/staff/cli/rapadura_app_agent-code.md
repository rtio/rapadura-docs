## rapadura app agent-code

Whether your agents' publishes, new cron commands and environment changes on an app with secrets wait for your decision (ask, the default) or run at once (allow)

### Synopsis

An app's code reads its environment, so code an agent publishes, or a
command it schedules, can read the app's secrets; and an agent can be
steered by what it reads on the web. The environment is code too:
NODE_OPTIONS makes the runtime load what the agent wrote, and a MAIL_HOST
that points elsewhere sends your mail password there. With ask (the
default), once the app has a secret, a publish, a new cron command or a
change to the environment from your agents waits for your decision:
rapadura approvals approve|deny <id>, or your page on the gateway (/me).
Your own changes never wait. allow lets your agents' changes run at once
on this app. Requests already waiting stay until you decide.

  rapadura app agent-code agenda allow
  rapadura app agent-code agenda ask

```
rapadura app agent-code <host|slug> ask|allow [flags]
```

### Options

```
  -h, --help   help for agent-code
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)

