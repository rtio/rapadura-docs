# Error codes

Every error is `{"error":{"code","message","hint?","docs_url?"}}`. Codes never
change meaning.

| code | HTTP | meaning | what to do |
|---|---|---|---|
| <a id="unauthorized"></a>`unauthorized` | 401 | missing, expired or revoked token | `rapadura login` |
| <a id="forbidden"></a>`forbidden` | 403 | token lacks the scope, owner role required, or an agent's tool call for what only a person does (a secret, deciding a request, `app agent-code`, `app review`) | use a publish token / ask the owner / ask the person |
| <a id="login_unavailable"></a>`login_unavailable` | 503 | GitHub login not enabled on the gateway yet | ask the owner for a token (`RAPADURA_TOKEN`) |
| <a id="not_invited"></a>`not_invited` | 403 | GitHub user has no invite; the sign-in filed a request to join with the owner | sign in again once the owner approves it (`rapadura admin approve-access <login>`) |
| <a id="not_found"></a>`not_found` | 404 | no such site, version, token or Laravel app you can see | check `rapadura sites list` / `rapadura artisan apps` |
| <a id="invalid_request"></a>`invalid_request` | 400 | malformed input | read the message |
| <a id="invalid_slug"></a>`invalid_slug` | 400 | slug has bad characters, length or `--` | lowercase, digits, single hyphens |
| <a id="slug_reserved"></a>`slug_reserved` | 409 | slug is reserved (www, mail, panel, …), or is the name of a Laravel app on the server (`suite`): the env commands and the secret page take that name for the Laravel app | pick another |
| <a id="slug_taken"></a>`slug_taken` | 409 | hostname exists, is held after deletion, or belongs to another site on the server | pick another |
| <a id="zone_unknown"></a>`zone_unknown` | 400 | zone not served | `rapadura zones` |
| <a id="quota_exceeded"></a>`quota_exceeded` | 429 | too many retained sites for this user, including deleted sites | ask the owner to purge a deleted site or raise the limit |
| <a id="storage_quota_exceeded"></a>`storage_quota_exceeded` | 429 | the versions you keep on disk across all your sites, deleted ones included, plus this publish would pass your storage budget; nothing was changed | publish a smaller build, delete sites you no longer need and ask the owner to purge them, or ask for more; `rapadura whoami --full` shows the numbers |
| <a id="disk_space_low"></a>`disk_space_low` | 503 | the server's data disk is at the free-space reserve it keeps for everyone; nothing was changed | try again later and tell the owner (the gateway log has the numbers) |
| <a id="publish_in_progress"></a>`publish_in_progress` | 409 | another publish or rollback of this site is still running | wait for it to finish; `rapadura versions <site>` shows what went live |
| <a id="archive_forbidden_file"></a>`archive_forbidden_file` | 400 | credentials or server-side code in the upload | publish only the public output directory |
| <a id="archive_invalid"></a>`archive_invalid` | 400 | not a zip, unsafe paths, symlinks, or empty | rebuild the archive |
| <a id="archive_too_large"></a>`archive_too_large` | 413 | over the size limit | `rapadura zones` shows limits |
| <a id="publish_failed"></a>`publish_failed` | 500 | nginx refused the config or verification failed; previous version kept | read the message, retry, or report to the owner |
| <a id="artisan_refused"></a>`artisan_refused` | 403 | the artisan command or flag is outside the policy | read the message and hint; the list is in [Laravel apps](en/laravel.md#what-is-allowed) |
| <a id="artisan_unavailable"></a>`artisan_unavailable` | 503 | the Laravel lane is not enabled on this gateway, or the server's list of apps cannot be read (then an env command with a name without a dot gets it too: the name may be a Laravel app's) | ask the owner; an app answers by its full host meanwhile |
| <a id="apps_unavailable"></a>`apps_unavailable` | 503 | the apps lane is off on this gateway (no tenants VM named) | ask the owner; hotsites work as before |
| <a id="app_env_unavailable"></a>`app_env_unavailable` | 503 | the apps lane has no key to seal environment values with, a stored value no longer decrypts (500), or a change to the community site's environment (`suite`), which is not on yet; a publish whose variables do not decrypt fails with it before anything is built: the version is `failed` and its upload removed | ask the owner (`RAPADURA_APPS_ENV_KEY`, and after a key rotation `RAPADURA_APPS_ENV_KEY_PREV` and `rapadura admin env-reseal`); set the key again if no key the gateway has opens it, then publish again |
| <a id="app_env_kind_conflict"></a>`app_env_kind_conflict` | 409 | a variable for a key that is a secret, or an unset that names the other kind (a tool's unset of a secret) | only a person removes a secret: `rapadura app secret unset <host> KEY` or the secret page; then set the variable |
| <a id="app_env_looks_secret"></a>`app_env_looks_secret` | 400 | a variable whose name has `PASSWORD`, `SECRET`, `TOKEN`… or ends in `KEY`, or whose value is a URL with a password | set it as a secret (`rapadura app secret set`, or `request_app_secret` for an agent); if the value is public, `--not-secret` |
| <a id="app_env_import_refused"></a>`app_env_import_refused` | 400 | an import of variables (`rapadura app env import`) refused one key or more and wrote nothing; the error's `import.refused` lists each key with its reason: `looks_secret`, `kind_conflict` (a secret of the app now), `reserved` (`PORT`...), `invalid` (the key's form, a value not on one line or over 4 KiB), or `limit` (the whole environment after the import, over 100 keys or 64 KiB) | fix each key as its hint says (a secret: `rapadura app secret set <host> KEY`, then leave it out of the file) and import again; `--dry-run` shows the plan and changes nothing |
| <a id="app_code_unreviewed"></a>`app_code_unreviewed` | 409 | code an agent made in an app that no person reviewed would get the app's secrets: a person's secret (or an environment rollback that puts one back) on an app whose live version or a cron job came from an agent and is not reviewed, or an agent's `rollback_site` on an app with secrets to such a version; nothing was changed | read that code (`rapadura versions <host>`, `rapadura app cron list <host>`), then `rapadura app review <host>` and set the secret again; a rollback to it is the person's: `rapadura rollback <host> <N>` |
| <a id="app_build_busy"></a>`app_build_busy` | 503 | the tenants VM's one build slot was taken for the whole wait | try again in a few minutes; nothing was changed |
| <a id="rate_limited"></a>`rate_limited` | 429 | too many requests on one token, or too many failed sign-ins from one address | wait the seconds in the `Retry-After` header (the hint says it too) |
| <a id="device_pending"></a>`device_pending` | 202 | login not yet approved | keep polling |
| <a id="device_denied"></a>`device_denied` | 403 | login denied on GitHub | run login again |
| <a id="device_expired"></a>`device_expired` | 410 | login code expired or already used | run login again |
| <a id="internal"></a>`internal` | 500 | unexpected | report to the owner with the time |
