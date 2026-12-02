## rapadura recipe form

Contact forms: set up, inspect, export, retry, delete

### Options

```
  -h, --help   help for form
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura recipe](rapadura_recipe.md)	 - Check and manage the recipe services: contact forms and trivia rooms
* [rapadura recipe form cancel](rapadura_recipe_form_cancel.md)	 - Cancel a message's pending delivery; the message stays
* [rapadura recipe form configure](rapadura_recipe_form_configure.md)	 - Change a form's allowed origin or switch it on or off
* [rapadura recipe form create](rapadura_recipe_form_create.md)	 - Create a contact form on a site; the recipient is set later in the browser
* [rapadura recipe form delete](rapadura_recipe_form_delete.md)	 - Delete a form and its stored messages
* [rapadura recipe form delete-submission](rapadura_recipe_form_delete-submission.md)	 - Delete one stored message
* [rapadura recipe form export](rapadura_recipe_form_export.md)	 - Write every stored message to a private file (JSON, mode 0600)
* [rapadura recipe form retry](rapadura_recipe_form_retry.md)	 - Queue another delivery attempt of a stored message
* [rapadura recipe form setup](rapadura_recipe_form_setup.md)	 - Print the browser page where a person sets the recipient and confirms the inbox
* [rapadura recipe form status](rapadura_recipe_form_status.md)	 - A form's metadata and delivery counts, with no message content
* [rapadura recipe form submissions](rapadura_recipe_form_submissions.md)	 - List stored messages, newest first, a page at a time (the human list hides their content)
* [rapadura recipe form view](rapadura_recipe_form_view.md)	 - Read one stored message, private content included

