## rapadura invite

Invite someone to Rapadura; you earn a project slot when they join

### Synopsis

Say that a GitHub login is someone you invited. When that person joins
Rapadura you earn one extra project slot, once, up to a ceiling the gateway
sets (rapadura limits shows it). Sending this earns nothing by itself, and it
gives the person no access: they still join through the organization like
everyone else. A login that already has an account, your own, or one someone
else invited first is refused.

  rapadura invite joao          record the invitation
  rapadura invite --list        invitations still waiting for the person to join
  rapadura invite --withdraw joao

Publishing your first project earns a slot too. Neither raises the app
maximum.

```
rapadura invite [github-login] [flags]
```

### Options

```
  -h, --help              help for invite
      --list              list your invitations that wait for the person to join
      --withdraw string   withdraw your invitation of this GitHub login
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

