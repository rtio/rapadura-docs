## rapadura telemetry

Inspect or toggle optional anonymous CLI telemetry (off by default)

### Synopsis

Optional Tier 2 telemetry sends a minimal, strictly allowlisted event after
a command finishes (including local commands and pre-flight failures) so the
gateway can measure friction without collecting personal data.

Telemetry is strictly OFF by default. Zero events are sent unless you run:

  rapadura telemetry on

Inspect the exact schema and sample payload before opting in:

  rapadura telemetry show

Turn it off at any time with 'rapadura telemetry off', or override the saved
preference in any shell with DO_NOT_TRACK=1 or RAPADURA_TELEMETRY=0.

### Options

```
  -h, --help   help for telemetry
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura telemetry off](rapadura_telemetry_off.md)	 - Turn off optional CLI telemetry
* [rapadura telemetry on](rapadura_telemetry_on.md)	 - Opt in to anonymous CLI telemetry
* [rapadura telemetry show](rapadura_telemetry_show.md)	 - Print the exact allowed telemetry schema and a sample payload
* [rapadura telemetry status](rapadura_telemetry_status.md)	 - Show whether optional CLI telemetry is enabled or disabled

