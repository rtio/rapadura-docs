## rapadura limits

Show your limits, what you use of them and what is reserved (0 is no limit)

### Synopsis

Your limits and usage on the gateway: sites, apps, storage, changes in flight,
uploads, builds, requests per minute, the gateway's worker slots and the
retry bound, and your live reservations. An agent of yours sees the same
numbers. A change past a limit answers capacity_exhausted with a retry time
(or storage_quota_exceeded for storage); this is where to look first.

```
rapadura limits [flags]
```

### Options

```
  -h, --help   help for limits
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

