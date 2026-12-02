## rapadura recipe form create

Create a contact form on a site; the recipient is set later in the browser

```
rapadura recipe form create HOST [flags]
```

### Options

```
      --enabled         set whether the form takes submissions; left out, the gateway's default stands
  -h, --help            help for create
      --origin string   the origin allowed to submit (required)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe form](rapadura_recipe_form.md)	 - Contact forms: set up, inspect, export, retry, delete

