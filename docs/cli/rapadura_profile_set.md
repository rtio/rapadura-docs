## rapadura profile set

Replace profile settings with explicit revision and copy

```
rapadura profile set [flags]
```

### Options

```
      --all-projects-confirmed   explicitly include all current and future eligible projects; required for every all-mode write
      --bio string               plain-text bio; may be empty
      --display-name string      public display name
      --enabled                  enable public collection; false preserves the claim and selections
      --handle string            immutable claimed handle, or empty for an unclaimed draft
  -h, --help                     help for set
      --listing-mode string      selected or all
      --revision int             current profile revision (required; not inferred)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura profile](rapadura_profile.md)	 - Manage your own opt-in public profile

