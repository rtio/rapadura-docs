# Problemas comuns

Todo erro vem com um **código estável**, uma mensagem e, quase sempre, uma
dica. A lista completa, em inglês, está em [errors.md](../errors.md). Aqui vão os
que mais aparecem.

## Precisa de ajuda?

Para problemas de acesso, participação ou publicação, use o
[contato de suporte documentado (EN)](../en/assistant-pages.md#availability-and-help).
Informe seu usuário do GitHub e o ID da operação, se houver. Nunca envie
tokens, credenciais ou valores de segredos.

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

Um organizador ou administrador suspendeu a sua conta (`forbidden`). As
sessões do navegador, os seus tokens e os de seus agentes não funcionam e
você não consegue entrar até que ela seja retomada, seja qual for a sua
associação no GitHub. Seus sites não foram tocados. Fale com o administrador
para retomar o acesso.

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

- `archive_too_large`: o build passou do limite de 100 MB por envio.
  Reduza-o. `rapadura zones` mostra os limites em vigor.
- `quota_exceeded`: você já guarda todos os sites que a sua cota permite
  (5 por padrão para membros, mais vagas bônus), e nada foi criado. Um site
  apagado continua ocupando a vaga até o dono removê-lo de vez. Apague o que
  não usa mais e peça ao dono para remover de vez, que é o que libera a vaga;
  você também pode ganhar `+1` vaga na primeira publicação e até `+3`
  convidando pessoas novas que entram ([Regras e limites](regras.md#limites)).
  `rapadura limits` mostra os seus números e vagas bônus.
- `storage_quota_exceeded`: as versões que você guarda em disco, somando
  todos os seus sites e os apagados, passariam do seu orçamento de 500 MB.
  `rapadura whoami --full` mostra quanto está em uso. Publique um build menor,
  ou apague sites e peça ao dono para removê-los de vez.

`capacity_exhausted` é uma quarta coisa: as vagas compartilhadas do gateway
ou os limites de taxa estão ocupados por agora. Não quer dizer que a sua
contagem de sites acabou, e liberar uma vaga não resolve (veja abaixo).

## `disk_space_low`

O disco do servidor chegou ao espaço livre que ele preserva para todo
mundo; a sua publicação foi recusada antes de qualquer mudança. Tente mais
tarde. O administrador vê isso no log do gateway; avise se persistir.

## `rate_limited`

Pedidos demais em pouco tempo. Espere os segundos do cabeçalho `Retry-After`
(a dica diz o mesmo) e tente de novo. O gateway conta os pedidos de login e as
tentativas com token inválido por endereço; um endereço IPv6 conta como o
/64 inteiro dele, então trocar de endereço dentro da mesma rede não renova a
cota. Um endereço IPv6 que carrega um IPv4 (`::ffff:203.0.113.7`) conta como
o IPv4 que ele carrega, não como um /64. Os logins iniciados no gateway
inteiro também têm um teto por minuto: se muita gente entra ao mesmo tempo,
`rapadura login` pode pedir para esperar alguns segundos.

## `publish_in_progress`

Uma mudança no ambiente segura a trava local deste site. Espere e confira o
resultado antes de enviar outra mudança. A concorrência geral usa
`operation_conflict` abaixo. Os outros sites não são afetados.

## Acesso, operações e configuração

Em [Operations](https://agents.rapadura.net/me/operations), a lista compacta
de operações recentes mostra primeiro as mudanças em espera, os pedidos de
aprovação pendentes, as falhas e as operações que exigem atenção.
Selecione o nome da ação para ver os detalhes e acompanhar o andamento.

Se você iniciou a mudança, os detalhes mostram como cancelar a operação
antes do início ou pedir que ela pare no próximo ponto seguro. O que já
foi feito continua valendo. Se a operação exigir atenção, confira o
andamento e fale com o dono da plataforma antes de tentar de novo.

### Confira antes de enviar de novo

Mesmo que a página não carregue, o Rapadura pode ter registrado sua
solicitação. Selecione **Reload this page**. O painel mantém o número
válido do pedido atual em **Requests** ou os filtros em **Operations**.
Confira o estado do pedido ou da operação antes de tentar de novo.

Se o link tiver um filtro inválido ou repetido, **Operations** aguarda a
correção para buscar os resultados. Corrija o campo indicado. O painel
mantém o filtro válido. Em **Full hostname**, informe um único nome de
host, como `meetup-sobral.rapadura.space`, sem `https://` nem caminho.
Em **Operation state**, escolha um estado da lista. Use **Filter operations**
para aplicar a correção ou **Clear filters** para limpar os dois filtros.

### Encontrar uma mudança que espera aprovação

O filtro **Operation state** usa o estado exato da operação. Escolha o
estado e selecione **Filter operations**.

- Para encontrar **Waiting for approval**, escolha `awaiting_approval`.
  A operação precisa de aprovação para começar.
- Para encontrar **Built, waiting for approval**, escolha `succeeded`.
  O build terminou com o motivo `held`, sem colocar a nova versão no ar.

### Acompanhar um pedido

Em **Operations**, siga o link com o número do pedido que aparece no recibo.
Por exemplo, **Review request #12** abre
[Requests](https://agents.rapadura.net/me/requests) em
`/me/requests?request=12`. Quando aparecer **Waiting for owner approval**,
use **Track request #12** para acompanhar o pedido na mesma página.
Sem número, **Open Requests** abre a lista.

A página **Requests** confere quais pedidos sua conta pode ver, traz o número
do pedido para a tela e o marca com **Linked request**. Se o número aparecer
duas vezes, a marca fica na linha em que você pode decidir. Abrir o link
não seleciona nem envia uma decisão. Uma pessoa precisa confirmá-la.

Só o dono da plataforma pode decidir um pedido marcado como
**Waiting for owner approval**.
Ele usa **Review owner request #12** ou, se não houver número,
**Open owner review** para abrir [Approvals](https://agents.rapadura.net/approvals).

Se não encontrar uma decisão, confira a mensagem no topo de **Requests**.

- *"Request #12 is in My requests. There is no decision for you on this
  request."* Confira o estado e o resultado em **My requests**. Não há
  decisão para você tomar nesse pedido.
- *"Request #12 is no longer in your current requests."* Esse número não
  consta na lista atual. Confira o recibo. Outro pedido para o mesmo
  site pode ser de outra mudança.
- *"This link has an invalid request number."* O número no link é inválido.
  Volte a **Operations** e abra o pedido por lá.

Se a verificação falhar, as decisões continuam desabilitadas. Selecione
**Check current requests** e confira se a decisão anterior foi registrada
antes de tentar de novo.

### Quem fez a ação?

Abra [Activity](https://agents.rapadura.net/me/activity) e procure a seção
**Actions by you and your agents**. **Actor type** indica se o Rapadura
registrou uma pessoa ou um agente. **Via** mostra o canal. Cada campo pode
mostrar **Not recorded** mesmo quando o outro tem valor. Um login pelo
navegador pode mostrar `web` em **Via** e **Not recorded** em **Actor type**.

### Conferir um erro

Use o prompt abaixo para qualquer linha, sem credenciais nem valores de
segredos. O agente só inspeciona o que sua concessão permite.

| Código | Significado | Próximo passo seguro |
|---|---|---|
| `agent_token_required` | Um token pessoal foi usado no MCP hospedado | A pessoa conecta por OAuth ou cria um token próprio de agente. Não cole o token de login; veja a [configuração](agentes.md#3-mcp-hospedado-sem-instalar-nada). |
| `client_outdated` | Um cliente MCP local antigo usa um token pessoal | A pessoa roda `rapadura update` (ou o instalador) e reinicia o agente; o MCP local obtém um token de agente. Isso não é perda de login nem falta de permissão. |
| `grant_denied` | Falta acesso ao app/ação, o token expirou ou mudanças de agentes estão desligadas | Inspecione a concessão. A pessoa pode criar um substituto com o acesso necessário; o administrador controla se mudanças estão habilitadas. Não contorne a recusa. |
| `operation_conflict` | Outra operação ocupa este site | Acompanhe a operação indicada com `rapadura ops show` ou `wait` e confira o resultado. As leituras do agente continuam limitadas à concessão. |
| `capacity_exhausted` | Um limite de pedidos, builds, uploads, workers ou recursos foi atingido | Consulte `rapadura limits` / `show_limits`; espere o `retry_after` quando houver. A soma de CPU/memória pode exigir reduzir alocações ou uma decisão do dono; só esperar pode não resolver. |
| `stale_approval` | O artefato/ambiente mudou ou a imagem registrada sumiu | Peça outro plano e aprovação humana. Imagem ausente exige nova publicação; não reconstrua nem force a aprovação antiga. |
| `env_degraded` | A nova configuração falhou e a restauração da anterior não foi confirmada | Inspecione histórico e operação; uma pessoa corrige e aplica uma revisão válida. Não anuncie restauração nem continue alterando o app. |
| `uncertain_result` | A resposta do worker e as checagens não confirmaram o efeito | Leia a operação e pare as escritas. O dono da plataforma inspeciona a execução e resolve `needs_attention`; cancelar ou repetir às cegas não confirma o resultado. |

```prompt
Inspecione o erro e, se disponível, a operação op_EXAMPLE do meu site meetup-sobral, usando só as leituras permitidas a este agente. Explique o que está confirmado, o que continua incerto e o próximo passo autorizado. Não envie nem repita mudanças, decida aprovações, resolva a operação ou peça segredos. Se faltar acesso, explique a permissão e quem pode concedê-la.
```

Após perder uma resposta, a mesma mudança com a mesma chave recupera a
operação registrada; uma nova invocação com chave automática é outra
tentativa. Veja os [códigos completos (EN)](../errors.md). Organizadores e
equipe também encontram os guias de operações e planos em
[/docs/staff/](/docs/staff/).

## `publish_failed`

O servidor recusou a configuração ou a verificação pós-publicação falhou.
A versão anterior continua no ar. Tente de novo; se persistir, mande a
mensagem completa ao administrador.

## `forbidden` em apps ou `not_found` no site Laravel da comunidade

Confira as vagas de apps em contêiner com `rapadura limits` e o acesso ao
site Laravel da comunidade com `rapadura artisan apps`. Um organizador
pode ter um desses acessos sem ter o outro. Peça ao dono da plataforma o
acesso de que precisa.

## O site não abre em HTTPS logo depois de publicar

A primeira visita a um endereço novo emite o certificado e pode levar de 5 a
15 segundos. Recarregue. Se depois de um minuto ainda falhar, confira
`rapadura sites show <nome>` e avise o administrador.

## "command not found: rapadura"

O instalador coloca o binário em `~/.local/bin`. Adicione ao PATH
(`export PATH="$HOME/.local/bin:$PATH"` no seu `.bashrc`/`.zshrc`) ou chame
pelo caminho completo. No Windows, veja [Começando](comecando.md#2-instale-a-cli).

## "unknown command"

Erros como `unknown command "update" for "rapadura"` ou
`unknown command "agent" for "rapadura"` vêm do binário da CLI na sua máquina
antes de qualquer requisição chegar ao gateway. Eles significam que a CLI
instalada é anterior à `v0.19.0` (que trouxe o `rapadura update` e os
subcomandos mais novos).

Confira a versão instalada com `rapadura --version` (ou `rapadura -v`) e
reinstale com o instalador:

```sh
curl -fsSL https://agents.rapadura.net/install.sh | sh
```

A reinstalação troca só o binário e mantém o seu login e a sua configuração.
No Windows, baixe a versão mais recente manualmente em
<https://agents.rapadura.net/dl/> conforme [Começando](comecando.md#2-instale-a-cli).
Depois de atualizar, reinicie qualquer agente que rode `rapadura mcp`.

## O agente diz que não encontra o servidor MCP

Garanta que `rapadura` está no PATH que o agente usa, ou registre com o
caminho completo do binário. Teste no terminal: `rapadura whoami` tem que
funcionar antes de o MCP funcionar.

## Quero o site de volta depois de apagar

Enquanto os arquivos estiverem guardados, `rapadura sites restore <nome>`
traz o site de volta com a versão que estava no ar. Se a resposta for
`not_found`, ele foi removido de vez; fale com o administrador.
