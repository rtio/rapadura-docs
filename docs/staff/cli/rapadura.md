## rapadura

Publish and manage sites and apps on rapadura.space

### Synopsis

rapadura publishes static sites to live URLs on rapadura.space and manages
them and your apps: versions, rollback, logs. It is built for people and
their AI agents alike: every command has --json output, errors carry stable
codes, and 'rapadura mcp' exposes the same operations to any MCP client.

Start with:  rapadura login
Then:        rapadura publish ./site --site meetup-sobral --create

### Options

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
  -h, --help                 help for rapadura
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura app](rapadura_app.md)	 - Apps: code that runs in its own container (create, env, secret, cron, db, run, logs, caps, agent-code, review)
* [rapadura approvals](rapadura_approvals.md)	 - List approval requests (owner: everyone's; otherwise yours and your agents' code) and decide them
* [rapadura artisan](rapadura_artisan.md)	 - Laravel apps on the server (the phpcomrapadura.org site): run artisan
* [rapadura ops](rapadura_ops.md)	 - Follow the changes you made: show, list, cancel, wait
* [rapadura plan](rapadura_plan.md)	 - Show what a change would be, and whether it waits for a person, before you make it

