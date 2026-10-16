# Problemas comuns

Todo erro vem com um **código estável**, uma mensagem e, quase sempre, uma
dica. A lista completa, em inglês, está em [errors.md](../errors.md). Aqui vão os
que mais aparecem.

## `not logged in` / `unauthorized`

Você ainda não entrou nesta máquina, ou o token expirou ou foi revogado.
Rode `rapadura login`.

## `not_invited`

Seu usuário do GitHub ainda não foi convidado. A entrada deixou um pedido
para o administrador, e a mensagem diz se ele ainda espera ou foi
recusado. Entre de novo quando for aprovado; se foi recusado, fale com o
administrador.

## `login_unavailable`

O login pelo GitHub está desligado no gateway no momento. Peça um token ao
administrador e use `RAPADURA_TOKEN`, ou aguarde.

## `slug_taken`, `slug_reserved`, `invalid_slug`

O nome já existe, é reservado ou tem caractere inválido. Use letras
minúsculas, dígitos e hifens simples, e escolha outro nome. Veja
[Regras e limites](regras.md#nomes).

## `archive_forbidden_file`

A pasta tem arquivo que não pode subir: código de servidor (`.php` e
similares) ou segredos (`.env`, chaves). A mensagem lista cada um. Publique
só a pasta de saída do build, ou remova os arquivos. Não existe opção para
forçar.

## `archive_too_large` / `quota_exceeded` / `storage_quota_exceeded`

Passou do tamanho, do número de sites ou do seu armazenamento (toda versão
guardada em disco, somando todos os seus sites, apagados inclusive).
`rapadura zones` mostra os limites e `rapadura whoami --full` quanto do seu
armazenamento está em uso. Reduza o build, apague um site antigo e peça ao
administrador para removê-lo de vez, ou peça mais. Um site apagado continua
contando até ser removido de vez.

## `disk_space_low`

O disco do servidor chegou ao espaço livre que ele preserva para todo
mundo; a sua publicação foi recusada antes de qualquer mudança. Tente mais
tarde. O administrador vê isso no log do gateway; avise se persistir.

## `publish_in_progress`

Outra publicação ou volta do mesmo site ainda está rodando, provavelmente de
outro terminal ou agente. Espere terminar (`rapadura versions <site>` mostra
o que foi ao ar) e tente de novo. Os outros sites não são afetados.

## `publish_failed`

O servidor recusou a configuração ou a verificação pós-publicação falhou.
A versão anterior continua no ar. Tente de novo; se persistir, mande a
mensagem completa ao administrador.

## `artisan_refused`

O comando do artisan rodaria código, mexeria no banco, na versão ou nos
segredos, ou não está na lista. Os casos mais comuns:

- `tinker`: não está disponível. Peça um comando a quem mantém o app, ou ao
  administrador o que você precisa saber.
- `migrate`: as migrations rodam sozinhas a cada deploy, depois de um dump
  do banco. O `migrate:status` mostra em que pé estão.
- `config:show`: mostra senhas. O `about` mostra a configuração sem segredos.
- Uma abreviação (`mig:st`, `tink`): escreva o nome inteiro do comando.

A lista completa está em [Apps Laravel](laravel.md#o-que-e-permitido).

## `not_found` em um app Laravel

Você não tem acesso a esse app, ou ele não existe (a resposta é a mesma).
`rapadura artisan apps` lista os seus; quem libera acesso é o owner.

## O site não abre em HTTPS logo depois de publicar

A primeira visita a um endereço novo emite o certificado e pode levar de 5 a
15 segundos. Recarregue. Se depois de um minuto ainda falhar, confira
`rapadura sites show <nome>` e avise o administrador.

## "command not found: rapadura"

O instalador coloca o binário em `~/.local/bin`. Adicione ao PATH
(`export PATH="$HOME/.local/bin:$PATH"` no seu `.bashrc`/`.zshrc`) ou chame
pelo caminho completo. No Windows, veja [Começando](comecando.md#2-instale-a-cli).

## O agente diz que não encontra o servidor MCP

Garanta que `rapadura` está no PATH que o agente usa, ou registre com o
caminho completo do binário. Teste no terminal: `rapadura whoami` tem que
funcionar antes de o MCP funcionar.

## Quero o site de volta depois de apagar

Enquanto os arquivos estiverem guardados, `rapadura sites restore <nome>`
traz o site de volta com a versão que estava no ar. Se a resposta for
`not_found`, ele foi removido de vez; fale com o administrador.
