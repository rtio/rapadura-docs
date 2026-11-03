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

Num gateway que admite os membros de uma organização do GitHub, podem
aparecer mais duas mensagens. *"Accept your GitHub organization invitation,
then try again."* quer dizer que o organizador te convidou, mas o convite
ainda está pendente: aceite no GitHub e entre de novo. *"Community hosting
needs organizer approval."* quer dizer que você não é membro ativo da
organização; peça um convite a um organizador ou espere o pedido que a
entrada abriu.

## `login_unavailable`

O login pelo GitHub está desligado no gateway no momento. Peça um token ao
administrador e use `RAPADURA_TOKEN`, ou aguarde.

O mesmo código, com *"We could not check your membership. Please try
again."*, quer dizer que o GitHub não respondeu à verificação de
associação à organização (demorou, limitou o ritmo ou recusou o pedido).
Nada foi criado e nada foi decidido sobre você; entre de novo daqui a pouco.
Na CLI isso significa rodar `rapadura login` outra vez, porque o código
único do GitHub da primeira tentativa já foi usado.

## "Your access is paused"

Um organizador suspendeu a sua conta (`forbidden`). As sessões do navegador,
os seus tokens e os de seus agentes não funcionam e você não consegue entrar
até que ela seja retomada, seja qual for a sua associação no GitHub. Seus
sites e apps não foram tocados. Fale com um organizador; ele retoma com
`rapadura admin resume <seu-login>`.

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

São três limites diferentes, e cada um tem o seu conserto:

- `archive_too_large`: o build passou do tamanho. Reduza-o. `rapadura zones`
  mostra os limites.
- `quota_exceeded`: você já guarda todos os projetos que o seu limite
  permite, e nada foi criado. A mensagem diz qual é o máximo: "your project
  limit is 20 (sites and apps together)" (sites e apps juntos) ou "your app
  limit is 3" (só os apps), com quantos você guarda e quantos deles estão
  apagados. Um projeto apagado continua ocupando a vaga até o dono
  removê-lo de vez, e um app parado também. Apague o que não usa mais e
  peça ao dono para remover de vez, que é o que libera a vaga; para ter
  mais vagas, fale com um organizador da sua comunidade, que leva o pedido
  ao dono. `rapadura limits` mostra os seus números e se você ficou acima
  depois de uma redução ([papéis e limites (EN)](../en/admin.md#roles-and-allowances)).
- `storage_quota_exceeded`: as versões que você guarda em disco, somando
  todos os seus sites e os apagados, passariam do seu orçamento de
  armazenamento. `rapadura whoami --full` mostra quanto está em uso.
  Publique um build menor, ou apague sites e peça ao dono para removê-los
  de vez.

`capacity_exhausted` é uma quarta coisa: os servidores compartilhados, ou os
tetos de CPU e memória dos seus apps, estão curtos por agora. Não quer dizer
que a sua contagem acabou, e liberar uma vaga não resolve (veja abaixo).

## `disk_space_low`

O disco do servidor chegou ao espaço livre que ele preserva para todo
mundo; a sua publicação foi recusada antes de qualquer mudança. Tente mais
tarde. O administrador vê isso no log do gateway; avise se persistir.

## `publish_in_progress`

Uma mudança no ambiente segura a trava local deste site. Espere e confira o
resultado antes de enviar outra mudança. A concorrência geral usa
`operation_conflict` abaixo. Os outros sites não são afetados.

## Acesso, operações e configuração

Use o prompt abaixo para qualquer linha, sem credenciais nem valores de
segredos. O agente só inspeciona o que sua concessão permite.

| Código | Significado | Próximo passo seguro |
|---|---|---|
| `agent_token_required` | Um token pessoal foi usado no MCP hospedado | A pessoa conecta por OAuth ou cria um token próprio de agente. Não cole o token de login; veja a [configuração](agentes.md#3-mcp-hospedado-sem-instalar-nada). |
| `client_outdated` | Um cliente MCP local antigo usa um token pessoal | A pessoa atualiza a CLI; o MCP local obtém um token de agente. |
| `grant_denied` | Falta acesso ao app/ação, o token expirou ou mudanças de agentes estão desligadas | Inspecione a concessão. A pessoa pode criar um substituto com o acesso necessário; o administrador controla se mudanças estão habilitadas. Não contorne a recusa. |
| `operation_conflict` | Outra operação ocupa este site | Acompanhe a operação indicada com `rapadura ops show` ou `wait` e confira o resultado. As leituras do agente continuam limitadas à concessão. |
| `capacity_exhausted` | Um limite de pedidos, builds, uploads, workers ou recursos foi atingido | Consulte `rapadura limits` / `show_limits`; espere o `retry_after` quando houver. A soma de CPU/memória pode exigir reduzir alocações ou uma decisão do dono; só esperar pode não resolver. |
| `stale_approval` | O artefato/ambiente mudou ou a imagem registrada sumiu | Peça outro plano e aprovação humana. Imagem ausente exige nova publicação; não reconstrua nem force a aprovação antiga. |
| `env_degraded` | A nova configuração falhou e a restauração da anterior não foi confirmada | Inspecione histórico e operação; uma pessoa corrige e aplica uma revisão válida. Não anuncie restauração nem continue alterando o app. |
| `uncertain_result` | A resposta do worker e as checagens não confirmaram o efeito | Leia a operação e pare as escritas. O dono da plataforma inspeciona a execução e resolve `needs_attention`; cancelar ou repetir às cegas não confirma o resultado. |

```prompt
Inspecione o erro e, se disponível, a operação op_EXAMPLE do meu app agenda, usando só as leituras permitidas a este agente. Explique o que está confirmado, o que continua incerto e o próximo passo autorizado. Não envie nem repita mudanças, decida aprovações, resolva a operação ou peça segredos. Se faltar acesso, explique a permissão e quem pode concedê-la.
```

Após perder uma resposta, a mesma mudança com a mesma chave recupera a
operação registrada; uma nova invocação com chave automática é outra
tentativa. Uma operação encerrada com `held` ainda espera uma pessoa e não
está no ar. Veja [Operações (EN)](../en/operations.md),
[Planos (EN)](../en/plans.md) e os [códigos completos (EN)](../errors.md).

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
