## rapadura recipe room create

Create a trivia room from a question set file (or '-' for stdin)

```
rapadura recipe room create HOST --file PATH|- [flags]
```

### Options

```
      --file string   the question set JSON file, or - for standard input (required)
  -h, --help          help for create
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe room](rapadura_recipe_room.md)	 - Trivia rooms: create, host, read results, delete

