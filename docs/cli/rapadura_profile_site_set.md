## rapadura profile site set

Select or exclude an owned project by its full host

```
rapadura profile site set HOST [flags]
```

### Options

```
      --description string   plain-text public description; may be empty
  -h, --help                 help for set
      --listed               explicit selection; false retains an exclusion in both listing modes
      --revision int         current profile revision (read it with profile show)
      --title string         plain-text public title; empty uses the host in the UI
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura profile site](rapadura_profile_site.md)	 - Manage public project selection and plain-text copy

