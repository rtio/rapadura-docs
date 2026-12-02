## rapadura ops

Follow the changes you made: show, list, cancel, wait

### Synopsis

Every change (a publish, a rollback, a delete, the jobs, the caps...) is an
operation with an id, shown in its receipt and in the Rapadura-Operation
header. An operation is done only when its state is succeeded: queued and
running are not. Final operations are kept for seven days.

### Options

```
  -h, --help   help for ops
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura ops cancel](rapadura_ops_cancel.md)	 - Ask an operation to stop at its next safe point (what ran is not undone)
* [rapadura ops list](rapadura_ops_list.md)	 - List your operations, newest first
* [rapadura ops show](rapadura_ops_show.md)	 - Show one operation: state, reason, progress, next steps
* [rapadura ops wait](rapadura_ops_wait.md)	 - Wait until an operation is final; exit 0 succeeded, 1 failed or cancelled, 2 needs attention, 3 timed out

