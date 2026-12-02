## rapadura recipe readiness

Say whether a recipe can be built: its maturity and this request's state, separately

### Synopsis

Reads the gateway's observations for a recipe: for a new project, or with
--site for an existing one. Maturity is a property of the recipe; the request
state is about you and this gateway. Neither implies the other.

--check-local-pdf measures, on this machine and only when asked, the one
capability the gateway cannot: export:local-pdf. It runs the helper named by
--pdf-helper (default testing/recipes/export/pdf.mjs, relative to the current
directory), which needs Node, the pinned Playwright and Chromium, and Poppler.
It changes only that observation, only when the gateway left it unknown with
client_check_required, and never a refusal or the recipe's maturity.

```
rapadura recipe readiness ID [flags]
```

### Options

```
      --check-local-pdf     also measure export:local-pdf on this machine
  -h, --help                help for readiness
      --pdf-helper string   the PDF helper --check-local-pdf runs (default "testing/recipes/export/pdf.mjs")
      --site string         read the readiness for this existing site (full host); default is a new project
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe](rapadura_recipe.md)	 - Check and manage the recipe services: contact forms and trivia rooms

