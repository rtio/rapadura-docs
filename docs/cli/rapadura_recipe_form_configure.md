## rapadura recipe form configure

Change a form's allowed origin or switch it on or off

```
rapadura recipe form configure HOST FORM [flags]
```

### Options

```
      --enabled         switch the form on (--enabled) or off (--enabled=false); left out, unchanged
  -h, --help            help for configure
      --origin string   the origin allowed to submit
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe form](rapadura_recipe_form.md)	 - Contact forms: set up, inspect, export, retry, delete

