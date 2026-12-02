## rapadura recipe form export

Write every stored message to a private file (JSON, mode 0600)

### Synopsis

Streams the private export into a temporary 0600 file beside PATH and puts it
in place only when the whole document arrived and was written. A dropped
connection, a bad document or a disk error leaves what was at PATH as it was.
An existing file needs --force; a symbolic link is never used. The content
goes only to the file, never to the terminal.

```
rapadura recipe form export HOST FORM --output PATH [flags]
```

### Options

```
      --force           replace an existing file once the new export is complete
  -h, --help            help for export
      --output string   the file to write (required)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe form](rapadura_recipe_form.md)	 - Contact forms: set up, inspect, export, retry, delete

