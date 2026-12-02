## rapadura domain

Custom domains for static hotsites: request one (owner approves), list, remove

### Synopsis

domain maps a domain you own, like www.example.com.br, to one of your static
hotsites. Adding one files a request the owner approves on the approvals page;
the receipt tells you which DNS record to create. Removing needs no approval.

### Options

```
  -h, --help   help for domain
```

### Options inherited from parent commands

```
      --gateway string       gateway URL (default from credentials, RAPADURA_GATEWAY or http://127.0.0.1:8090)
      --json                 machine-readable JSON output
      --request-key string   a key (1 to 128 printable characters) that makes sending this change again safe: the gateway answers the first attempt's operation (default: a fresh random key per command)
```

### SEE ALSO

* [rapadura](rapadura.md)	 - Publish and manage sites and apps on rapadura.space
* [rapadura domain add](rapadura_domain_add.md)	 - Ask the owner to map a custom domain to a static hotsite
* [rapadura domain list](rapadura_domain_list.md)	 - List the custom domains of a hotsite
* [rapadura domain remove](rapadura_domain_remove.md)	 - Detach a custom domain from a hotsite (no approval needed)

