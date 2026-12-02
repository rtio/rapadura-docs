## rapadura artisan

Laravel apps on the server (the phpcomrapadura.org site): run artisan

### Synopsis

artisan runs Laravel's artisan on the Laravel apps the server hosts, such as
suite, the PHP Com Rapadura community site.

  rapadura artisan apps                          # the apps you can use
  rapadura artisan suite -- about
  rapadura artisan suite -- route:list --path=cfp
  rapadura artisan suite -- migrate:status
  rapadura artisan suite -- config:cache         # after the administrator changes .env
  rapadura artisan suite -- cache:clear
  rapadura artisan suite -- down --retry=60      # maintenance mode; up brings it back

The app can be named by its name or any of its hosts. Everything after "--"
goes to artisan, run as the app's user in its live release. A server-side
policy allows inspecting the app, rebuilding its caches and maintenance mode,
and refuses anything that runs code or changes the database, the code or the
secrets (tinker, migrate, db:seed, make:*, key:generate, config:show, ...);
the error says why. The owner uses every app; anyone else needs the owner's
grant (rapadura admin artisan-access).

```
rapadura artisan [flags]
```

### Options

```
  -h, --help   help for artisan
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura artisan apps](rapadura_artisan_apps.md)	 - List the Laravel apps you can run artisan on

