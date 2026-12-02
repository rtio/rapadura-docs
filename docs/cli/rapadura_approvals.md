## rapadura approvals

List approval requests (owner: everyone's; otherwise yours and your agents' code) and decide them

### Synopsis

Some operations pause until someone approves them:

  domain.add  mapping a custom domain to a static hotsite (rapadura domain
              add); the owner decides, here or at http://127.0.0.1:8090/approvals.
  app.code    a publish, a new cron command or a change to the environment
              from an agent (MCP) on an app with secrets; the owner of the
              app decides, here or in "Code from your agents" at
              http://127.0.0.1:8090/me, and the owner can too. An env request shows
              each value it sets: NODE_OPTIONS or a MAIL_HOST that points
              elsewhere is code too. rapadura app agent-code <app> allow
              stops asking for that app.

Requests expire after a week; an app.code request is then denied. An
app.code publish approved while its app is busy stays approved and waits
(its result says why): the gateway applies it as soon as it can, within
the week; approving it again tries at once.

```
rapadura approvals [flags]
```

### Options

```
  -h, --help   help for approvals
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura approvals approve](rapadura_approvals_approve.md)	 - Approve a request and run it now (the owner; for app.code also the owner of the app)
* [rapadura approvals deny](rapadura_approvals_deny.md)	 - Deny a request (the owner; for app.code also the owner of the app)

