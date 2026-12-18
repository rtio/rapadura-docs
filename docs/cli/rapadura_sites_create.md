## rapadura sites create

Reserve a hostname for a new static hotsite

### Synopsis

Reserve a hostname for a new static hotsite. New static sites start private.

With a slug the site gets that name. Without one, a gateway that has a hosting
zone generates a fun name there (pipoca-dourada.rapadura.space) and prints it;
a retry with the same --request-key returns that same site.

```
rapadura sites create [slug] [flags]
```

### Options

```
  -h, --help           help for create
      --title string   human title
      --zone string    parent domain (default: the gateway's default for new sites)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura sites](rapadura_sites.md)	 - List, create, inspect, delete and restore hotsites

