## rapadura update

Check for a newer rapadura CLI and install it

### Synopsis

update installs the recommended stable release of this CLI, in place. It keeps
your login and configuration, never asks for elevated privileges, and never
touches servers, containers or your apps.

  rapadura update --check   say what is recommended; change nothing
  rapadura update           download, verify and install it

The download comes only from the release host this build was released for,
over HTTPS, and must match both the release metadata and the published
SHA256SUMS before anything is replaced (--pin adds a digest you got some
other way). The previous binary is kept beside the new one as
rapadura.previous. A package-managed or service binary is not overwritten:
the command says what to run instead.

--notices=off stops the short notice other commands print when an update
exists (RAPADURA_NO_UPDATE_CHECK=1 does the same for one shell).

```
rapadura update [flags]
```

### Options

```
      --check            only check: report the installed and recommended versions, change nothing
  -h, --help             help for update
      --notices string   on|off: whether other commands may check for updates and print a notice
      --pin string       the SHA-256 the downloaded binary must have (default RAPADURA_SHA256)
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space

