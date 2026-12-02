## rapadura recipe form submissions

List stored messages, newest first, a page at a time (the human list hides their content)

```
rapadura recipe form submissions HOST FORM [flags]
```

### Options

```
      --cursor string   the next-page cursor an earlier page printed
  -h, --help            help for submissions
      --limit int       messages per page (default: the gateway's)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe form](rapadura_recipe_form.md)	 - Contact forms: set up, inspect, export, retry, delete

