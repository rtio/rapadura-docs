## rapadura recipe

Check and manage the recipe services: contact forms and trivia rooms

### Synopsis

The recipe services are separate opt-ins. A token holds a recipe action
(recipe.form.manage, recipe.form.read, recipe.room.manage) only when a person
minted it with that literal action for the exact host; nothing here widens a
grant. A change prints a receipt: an accepted operation. Reading the operation
itself needs the operation.read action, which no recipe action implies.

The recipient of a form and the confirmation that a message reached the inbox
are the person's, in the signed-in browser ('recipe form setup' prints the link).

### Options

```
  -h, --help   help for recipe
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura recipe form](rapadura_recipe_form.md)	 - Contact forms: set up, inspect, export, retry, delete
* [rapadura recipe readiness](rapadura_recipe_readiness.md)	 - Say whether a recipe can be built: its maturity and this request's state, separately
* [rapadura recipe room](rapadura_recipe_room.md)	 - Trivia rooms: create, host, read results, delete

