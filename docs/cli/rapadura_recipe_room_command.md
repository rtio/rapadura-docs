## rapadura recipe room command

Send a host command: start, pause, resume, advance, annul, remove, end, restart

### Synopsis

The command carries the session and version you last read, and a request id
that is this command's request key: --request-key on a retry sends the same
command again. A command the room has moved past is refused; read the room and
decide again, nothing here refreshes the version for you.

annul needs --question, remove needs --participant, restart needs --confirmed
(it ends the running session and keeps it).

```
rapadura recipe room command HOST ROOM COMMAND --session ID --version N [flags]
```

### Options

```
      --confirmed            confirm a restart (restart only)
  -h, --help                 help for command
      --participant string   the participant to remove (remove only)
      --question string      the question to annul (annul only)
      --session string       the session id you last read (required)
      --version int          the room version you last read (required)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe room](rapadura_recipe_room.md)	 - Trivia rooms: create, host, read results, delete

