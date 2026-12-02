## rapadura mcp

Run an MCP server over stdio for local agents (Claude Code, Cursor, Codex)

### Synopsis

mcp speaks the Model Context Protocol on stdin/stdout. Register it with your
agent, for example:

  claude mcp add rapadura -- rapadura mcp

It runs on an agent token of its own, never on your login: the first time it
starts it asks the gateway for one with your login (30 days, default actions,
recipe permissions excluded, on all your apps) and keeps it in the credentials file beside
your token; a day before it ends it asks for a new one. 'rapadura agent list'
shows it, 'rapadura agent revoke' or 'rapadura logout' ends it. It can upload
local directories.

```
rapadura mcp [flags]
```

### Options

```
  -h, --help   help for mcp
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

