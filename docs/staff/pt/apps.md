# Apps

> **Para organizadores.** Apps são para a equipe e os organizadores da
> organização, não um recurso de toda conta de membro. Como membro
> convidado, você publica [hotsites estáticos](/docs/pt/comecando.html) em
> `rapadura.space`, começa pela [galeria de receitas](/docs/pt/receitas.html)
> e mostra o que faz no seu [perfil público e no Explore](/docs/pt/perfil.html).

Além dos hotsites, o rapadura roda **apps**: código seu (um app Laravel
ou PHP puro, um app Node) num namespace e contêiner isolados no **runtime
Kubernetes de tenants**, alcançado num endereço `https://` próprio como um
hotsite, publicado com o mesmo `rapadura publish` e revertido com o mesmo
`rapadura rollback`. A plataforma constrói no runtime, roda sob limites e
guarda o fonte de cada versão para voltar.

Se você listar um app no seu perfil público, ele pode aparecer no
[destaque](/docs/pt/perfil.html#o-destaque) do perfil quando está entre os seus quatro primeiros projetos, com um link para o app.

Para mostrar o app no Explore, [faça a inscrição separadamente](/docs/pt/perfil.html#inscreva-um-projeto-no-explore).
Depois, [procure pelo título](/docs/pt/perfil.html#encontre-projetos-no-explore)
com **Apps** selecionado em **Project kind**.

Depois de entrar, cada membro pode [curtir o app](/docs/pt/perfil.html#curta-um-projeto)
uma vez por conta. Um clique no coração adiciona ou remove a curtida sem
sair da página. O perfil e o Explore mostram o mesmo total de curtidas.
Nenhuma das páginas mostra quem curtiu o app.

App é para a equipe; quem liga a pista é o dono. Enquanto ela está
desligada, todo comando desta página responde `apps_unavailable`. Em
agents.rapadura.net ela está ligada desde 2026-10-21.

## O que você recebe

- **Um runtime**: `php8.4` (Debian 13, PHP 8.4 FPM atrás do nginx,
  composer, node para os assets) ou `node22` (Node 22). A imagem é da
  plataforma; você manda seu fonte, nada mais.
- **Um build no servidor**: `composer install --no-dev` quando há
  `composer.json`, `npm ci && npm run build` quando o `package.json` tem o
  script `build` (php8.4); `npm ci` (ou `npm install`) e `npm run build`
  (node22). O build roda num contêiner descartável sem acesso à rede
  local, sob limites próprios de memória, CPU e tempo (10 minutos).
- **Um contêiner por versão**, iniciado ao lado do antigo, checado na
  saúde (precisa responder em `/` com qualquer código abaixo de 500,
  seguindo redirecionamentos internos do app: um 401 ou 404 indica um app
  no ar; um 500 ou 503 mantém a versão anterior servindo e é reportado),
  então trocado; o antigo só para quando o novo responde. O sistema de
  arquivos é só leitura; `/data` é seu (2 GB por padrão), `/tmp` é um
  tmpfs. **Limites**: 512 MB de memória, 1 vCPU, 256 processos. Nenhuma
  capability, nenhum privilégio novo, um user namespace só dele (root lá
  dentro é ninguém aqui fora), uma rede só sua: o app de outra pessoa
  está tão longe quanto outro servidor, e a rede local é inalcançável.
- **Variáveis e segredos**: configuração que você define com `rapadura
  app env` (listada com o valor, entregue ao build) e segredos que você
  define com `rapadura app secret` (nunca mostrados de volta, fora do
  build). O contêiner recebe os dois como variáveis de ambiente.
- **Comandos agendados** (`rapadura app cron`), rodados no namespace do seu
  app como CronJobs do Kubernetes, com pelo menos cinco minutos entre eles.
- **Logs**: o que o app imprime (`rapadura app logs`), lidos do runtime de
  tenants.
- **Versões**: cada publicação guarda o fonte; `rapadura rollback` roda de
  novo a imagem guardada, ou a reconstrói do fonte se o runtime não a
  tem mais. `rapadura versions` lista.

Ainda não: domínios próprios em apps, um servidor de banco (o SQLite em
`/data` é o padrão; um MariaDB ao lado é decisão do dono, depois), prévias
por versão.

## Criar e publicar

Confira [os limites da sua conta](index.md#cotas-e-padroes-de-organizador)
com `rapadura limits`. Para criar um app, você precisa de uma vaga de
projeto e uma de app em contêiner. O acesso a apps Laravel compartilhados
é separado.

```prompt
Prepare a publicação do meu código ./agenda como um app chamado agenda com runtime php8.4. Confira primeiro o acesso deste agente, os limites de apps e se será necessária aprovação, e peça minha confirmação antes de criar ou publicar o app. Não peça segredos, não inclua arquivos .env ou de credenciais nem altere outro app. Se faltar acesso, os limites impedirem a publicação, algum arquivo for recusado ou o resultado for incerto, pare e me diga o que falhou e quem precisa agir. Após minha confirmação, use uma chave de pedido e acompanhe a operação; se precisar de aprovação, informe a versão compilada e o número do pedido sem dizer que está no ar; caso contrário, informe a URL e a versão confirmadas no recibo.
```

```sh
rapadura app create agenda --runtime php8.4
rapadura publish ./agenda --site agenda
```

Ou de uma vez: `rapadura publish ./agenda --site agenda --create --runtime
php8.4`. O recibo diz quanto o build levou, quando o contêiner ficou
saudável e quanto durou a troca:

```text
Agenda is live at https://agenda.rapadura.net (version 1).
  live: https://agenda.rapadura.net
  version: 1 (212 files, 0.9 MB)
  build: 41.3s in the tenants runtime, healthy after 1830 ms, switched in 620 ms
```

A CLI exclui `.git`, `node_modules` e `vendor` ao empacotar o envio. O
servidor também recusa `.git` em um arquivo criado por outro meio. O envio
recusa `.env*`, chaves e arquivos de credenciais. Veja [Regras e limites](/docs/pt/regras.html).
O build recria `vendor/` e `node_modules/`.

Em [Sites](https://agents.rapadura.net/me/sites), os apps aparecem ao lado
dos hotsites com o estado, a versão, a data da última publicação, os domínios
e, quando disponível, o tamanho da versão no ar. No celular, confira o título
ou o endereço público alternativo que corresponde à busca antes de apagar
ou restaurar um projeto. Para gerenciá-lo, selecione o endereço original.

**Pública** e **Privada** indicam quem pode ver uma página estática.
**Not yet published** significa que ainda não há versão para compartilhar.
O link **Open live site** abre o site ou app público já publicado em outra
aba. Projetos apagados ficam sem esse link.

Ao selecionar **Next** ou **Previous**, você vê os novos resultados e o
foco do teclado vai para o endereço do primeiro site. O leitor de tela
anuncia o intervalo exibido. O endereço da lista guarda os filtros e a
página. Você pode recarregar a lista ou voltar dos detalhes de um app
sem perder o lugar. Se mudar a busca ou um filtro, você volta à primeira
página. Se a página deixar de existir, a lista mostra a última disponível.

A página **Sites** avisa quando você atinge ou ultrapassa o limite de
sites. Você ainda pode publicar nos apps e hotsites que já tem e restaurar
os apagados. Um hotsite só ocupa uma vaga de projeto. Projetos apagados
continuam contando para os limites até o dono da plataforma removê-los de vez.

### php8.4 e Laravel

Seu `public/` é a raiz do site (ou a árvore inteira, sem ele). Um app
Laravel recebe, no build, `storage/` e `bootstrap/cache` ligados a `/data`
(a imagem é só leitura), e na partida os diretórios criados,
`DB_CONNECTION=sqlite` com `DB_DATABASE=/data/database.sqlite` a menos
que seu ambiente diga outra coisa, `LOG_CHANNEL=stderr` (para o `app logs`
ter os logs), cache e sessões em arquivo, `QUEUE_CONNECTION=sync`, e `php
artisan migrate --force` quando `database/migrations` existe (defina a
variável `RAPADURA_MIGRATE=0` para impedir). Defina `APP_URL` (uma
variável) e `APP_KEY` (um segredo) antes da primeira visita:

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net
php artisan key:generate --show | rapadura app secret set agenda APP_KEY
```

### node22

`npm start` (ou `node server.js`, `index.js`, `app.js`) com `PORT=8080`,
`NODE_ENV=production` e `DATA_DIR=/data`. Escute em `process.env.PORT`.

## Variáveis e segredos

O ambiente de um app tem dois tipos de chave. Os dois chegam ao
contêiner como variáveis de ambiente; a diferença é quem vê, quem define
e se o build recebe.

| | variável | segredo |
|---|---|---|
| para | configuração: `APP_URL`, `MAIL_HOST`, `MAIL_FROM_ADDRESS`, uma flag | uma senha, um token, uma chave privada, `APP_KEY`, uma URL com senha |
| quem define | você ou seu agente | só você: num prompt, por pipe, ou na página de segredos |
| na listagem | com o valor | nunca com o valor, para ninguém (nem o dono): você vê uma impressão digital, um agente só que ele existe |
| o build | recebe na próxima publicação (`VITE_*`, `NEXT_PUBLIC_*`) | nunca: arquivos de build costumam ser públicos |

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net   # uma variável
rapadura app env set agenda VITE_PUSHER_APP_KEY=4f2a1c --not-secret
rapadura app env unset agenda APP_URL

rapadura app secret set agenda MAIL_PASSWORD                # pedido no terminal, sem eco
pass show smtp | head -n1 | rapadura app secret set agenda MAIL_PASSWORD
rapadura app secret unset agenda MAIL_PASSWORD

rapadura app env list agenda      # todas as chaves: o valor da variável, a impressão do segredo
rapadura app secret list agenda   # só os segredos, e o endereço da página de segredos
```

```text
agenda.rapadura.net: 3 environment keys
KEY                  KIND      VALUE                        BY     WHEN
APP_URL              variable  https://agenda.rapadura.net  maria  2026-10-23 14:02
MAIL_PASSWORD        secret    fingerprint 3f9a1c0b2e4d     maria  2026-10-23 14:05
VITE_PUSHER_APP_KEY  variable  4f2a1c                       maria  2026-10-23 14:06
Applied: version 4 was redeployed with this environment.
```

**A página de segredos.** `https://agents.rapadura.net/apps/<host>/secrets`
faz no navegador o que `app secret` faz no terminal: entre com o GitHub,
informe o nome e o valor, e a página responde com a impressão digital.
Um agente não consegue usá-la (ele tem um token, não a sua sessão no
navegador), e é essa a ideia: quando seu agente precisa de um segredo,
ele chama `request_app_secret` e te dá esse link, com o nome preenchido,
e o comando da CLI. Cole o valor lá, não na conversa. Sua página `/me`
tem o link da página de segredos de cada app. Cada mudança ali publica o
app de novo, então um login faz no máximo 10 por minuto; passando disso,
a página responde 429 "Too many changes", diz quantos segundos esperar,
e nada muda.

**Aplicado na hora.** Cada mudança é selada no armazenamento do gateway
(os dois tipos; só o gateway tem a chave) e entregue ao servidor com o
ambiente inteiro; quando há uma versão no ar, a mesma versão roda de
novo num contêiner novo com o arquivo novo, pela mesma checagem e troca.
A mudança de uma variável só chega aos arquivos do build (um bundle do
Vite) no próximo `rapadura publish`; o recibo avisa. Quando esse redeploy
falha (o contêiner novo não responde, ou o web recusa o bloco dele), o
contêiner novo é removido e o que está no ar continua servindo como
estava, com os comandos agendados; o arquivo de ambiente anterior é enviado
de volta e verificado (veja "Quando não sobe" abaixo); o comando falha, a
mudança fica guardada como o ambiente desejado, e a próxima mudança aplica o
ambiente inteiro de novo.
Uma publicação cujas variáveis não abrem (uma chave que o gateway não tem
mais, depois que o dono a trocou) falha antes de qualquer build:
`app_env_unavailable` diz qual chave, a versão fica `failed` no
`rapadura versions`, o upload é removido e o servidor não é tocado;
defina a variável de novo (ou peça ao dono a chave antiga) e publique de
novo.

**Durante uma publicação.** Uma mudança feita enquanto uma publicação ou
um rollback do app roda, antes de o contêiner novo começar (o upload, o
build), é guardada e entregue ao servidor, e esse contêiner começa com
ela: a resposta diz isso em vez de "aplicada", e o `rapadura app env
history` mostra a revisão `pending` até a versão nova estar no ar, e
depois aplicada. Se essa versão não for ao ar, o app continua com o
ambiente que tinha, a listagem diz que a revisão não foi aplicada e por
quê, e a próxima publicação ou mudança a aplica. Uma mudança feita
enquanto o contêiner novo está subindo espera a troca (segundos) e
depois reimplanta como sempre. Uma mudança nunca é recusada porque uma
publicação está rodando.

**Importar um arquivo .env.** `rapadura app env import agenda .env`
define as variáveis de um arquivo numa mudança só: o gateway confere cada
chave antes e grava todas ou nenhuma, faz uma revisão (`import 5
variables`) e reimplanta um app no ar uma vez. O arquivo tem linhas
`CHAVE=valor`, `export CHAVE=valor`, comentários com `#` e valores entre
aspas simples ou duplas; nada é expandido (`${APP_NAME}` fica como está),
um valor em mais de uma linha é recusado (passe-o para base64), e quando
uma chave aparece duas vezes vale a última linha. Segredos nunca são
importados: uma chave com cara de segredo (as regras abaixo) ou que já é
um segredo do app não sai da sua máquina, e o comando lista cada uma no
fim com `rapadura app secret set agenda CHAVE`, que pede o valor.
`--not-secret CHAVE,CHAVE` garante nomes públicos, como no `env set`.
`--prune` também remove as variáveis do app que não estão no arquivo
(nunca um segredo). `--dry-run` mostra o que a importação definiria,
deixaria como está, removeria e recusaria, e não muda nada. `-` lê o
arquivo da entrada padrão. Uma recusa (`app_env_import_refused`) lista
cada chave recusada com o motivo.

```sh
rapadura app env import agenda .env --dry-run   # o plano; nada muda
rapadura app env import agenda .env             # uma revisão, uma reimplantação
```

### Alterar várias variáveis e conferir o resultado

**Um lote.** `PUT /v1/sites/{host}/env` (a ferramenta MCP `apply_app_env`,
`rapadura app env apply-batch`) altera várias chaves, variáveis e segredos,
em um pedido. O corpo é `{"set": [{"key", "value", "kind"}], "unset":
[{"key", "kind"}], "not_secret": ["KEY"], "dry_run": false, "request_key":
"..."}`; um corpo com `variables` é a importação anterior e funciona como
antes. As ferramentas de chave única (`env set`, `env unset`, `secret set`,
`set_app_env`, `unset_app_env`) são um lote de uma entrada.

- **Tudo ou nada.** Cada entrada é conferida antes de qualquer gravação: o
  formato da chave, o tipo (`kind`), quem pode definir (segredo é de uma
  pessoa; segredo enviado por agente é recusado com `forbidden`), as chaves
  reservadas da plataforma, os tamanhos, os limites do ambiente inteiro após
  o lote (100 chaves, 64 KiB) e a trava abaixo. Uma entrada recusada recusa
  o lote inteiro (`app_env_import_refused` lista cada uma com o motivo), e a
  configuração desejada não muda: nenhuma chave, nenhuma revisão, nenhuma
  operação. `dry_run` devolve o mesmo plano sem gravar nada.
- **Uma revisão, uma operação.** Um lote que passa gera uma revisão (`batch:
  set variable A, unset secret B`, só nomes) e uma operação `env.apply`: a
  resposta traz a operação (`rapadura ops show`), e o plano dela nomeia as
  variáveis com os valores e os segredos só pelo nome. Nenhum valor de
  segredo entra em plano, nota de progresso, resultado, linha de auditoria
  ou linha de log. Repetir com o mesmo `request_key` (ou `Idempotency-Key`)
  devolve a operação criada.
- **Um no-op não faz nada.** Um lote cujo resultado é o ambiente que o app
  já tem não cria revisão nem reinicia, e responde `changed: false`. Definir
  uma chave para o valor que ela já tem é esse caso.
- **A trava não é o classificador.** Uma variável cujo nome parece segredo
  (`PASSWORD`, `TOKEN`, `KEY`...) ou cujo valor é uma URL com senha é
  recusada. A trava só pega engano: ela nunca decide o que é confidencial. O
  tipo decide: o que você define como segredo é segredo qualquer que seja o
  nome, e uma variável é mostrada a todos que gerenciam o app qualquer que
  pareça ser o valor. Quando um nome só parece segredo e o valor é público,
  `not_secret` (a chave da entrada na lista, `--not-secret CHAVE`) libera a
  trava para aquela chave; uma URL com senha é recusada de qualquer jeito.

```sh
rapadura app env apply-batch agenda --set APP_URL=https://agenda.rapadura.net --unset OLD_FLAG --dry-run
rapadura app env apply-batch agenda --file .env.production --secret MAIL_PASSWORD --request-key deploy-42
```

```prompt
Prepare um lote em dry-run para definir APP_URL como https://agenda.example.com e remover OLD_FLAG no meu app agenda. Confira a concessão deste agente e mostre o plano sem aplicar; não peça nem altere segredos nem mexa em outro app. Explique qualquer aprovação necessária e, se faltar concessão ou alguma chave for recusada, pare e me diga quem precisa conceder ou corrigir. Informe o plano exato do dry-run e espere minha confirmação antes de aplicar qualquer mudança.
```

**Três ponteiros.** O ambiente tem três ponteiros. Toda resposta e
`rapadura app env list` os mostram em `state`:

- `desired`: a revisão mais nova.
- `applied`: a revisão que a pista de apps confirmou.
- `healthy`: a última revisão que passou na checagem de saúde.

Concordam (`in_sync`) quando a última mudança funcionou. Quando uma mudança
salva não foi aplicada, `desired` fica à frente (`pending`). O app não roda
o ambiente salvo; `rapadura app env apply` tenta de novo. Um banco anterior
aos ponteiros devolve a revisão aplicada mais nova para os três. O histórico
(`env history`) mantém o texto por revisão.

**Verificado, não só gravado.** A aplicação em um app no ar só conclui com
sucesso quando a pista de apps, relida depois da troca, informa que o
contêiner que serve iniciou com o arquivo de ambiente aplicado (o SHA-256 do
arquivo é carimbado no contêiner como rótulo) e respondeu abaixo de 500 na
troca. Os comandos agendados rodam dentro desse mesmo contêiner, então um
redeploy que trocou cobre eles também. A resposta traz
`verified: {container_env, fingerprint, healthy}`; os dois valores são tags
com chave do SHA-256 do arquivo, iguais quando o contêiner roda o que foi
aplicado (o próprio digest permitiria a quem lê a operação testar palpites
de uma senha fraca). O runtime de tenants precisa estar pelo menos no
protocolo 2 (o agentd dele informa as impressões); um mais antigo faz a
aplicação falhar em vez de pular a checagem.

**Quando não sobe.** Se a execução, a troca ou a verificação falhar depois
que o runtime de tenants recebeu o arquivo novo, o gateway envia de volta o
ambiente aplicado antes e o verifica do mesmo jeito. Então o app serve a
revisão anterior, a operação falha com motivo `health_failed` ou
`activation_failed`, e o resultado diz que aquela revisão foi enviada de
volta; a revisão nova continua gravada como `desired`. A chamada responde
com o erro; a operação com falha, com o progresso dela, fica na lista de
operações do app. Se enviar de volta também falhar, o estado fica
**degradado** (`degraded`): a operação falha com motivo `degraded` (erro
`env_degraded`), o histórico e a listagem dizem isso, e nada diz
"restaurado". Até uma pessoa olhar e aplicar uma revisão que passe
(`rapadura app env apply`, ou `rollback`), qualquer outra mudança é recusada
com `env_degraded` (409). Uma mudança que um agente protocolou e uma pessoa
aprovou nesse meio tempo é encerrada do mesmo jeito, com as palavras
"nothing ran" ("nada rodou"): o reparo é uma revisão própria, então o agente
pede de novo depois e o novo pedido é decidido contra o ambiente como está.
Se o resultado for `uncertain_result`, não foi possível confirmar o efeito;
não repita a mudança às cegas, inspecione a operação e procure o dono da
plataforma. Veja [Operações (EN)](../en/operations.md#when-the-apps-lane-does-not-answer).

```prompt
Inspecione o estado do ambiente e a operação mais recente do meu app agenda. Informe as revisões desejada, aplicada e saudável. Não altere nada, não repita a mudança nem revele segredos. Se faltar acesso, diga qual concessão falta; se o resultado for incerto ou degradado, explique os fatos disponíveis e o que o dono da plataforma precisa verificar.
```

**Histórico e volta.** Cada mudança (um set, um unset, uma importação, um
lote, uma volta) é uma revisão do ambiente inteiro: o gateway guarda as
últimas 50 de cada app, além das revisões antigas necessárias ao ambiente no
ar ou à recuperação, seladas como as chaves, cada uma com o que mudou (`set
variable APP_URL`, `unset secret MAIL_PASSWORD`, nunca um valor), quem,
quando e se foi aplicada. Voltar põe de novo cada chave de uma revisão com
o tipo e o valor dela, reimplanta um app no ar e é uma revisão também,
então você desfaz do mesmo jeito. Antes de gravar qualquer coisa, o gateway
abre cada valor da revisão com as chaves que possui; um valor que não abriu
quando a revisão foi feita (a chave de selagem mudou) recusa a volta com
`env_rollback_unreadable`, que nomeia as chaves. Defini-las de novo não
limpa isso, porque o valor ilegível fica naquela revisão para sempre: volte
para uma revisão feita depois que as chaves foram definidas (o histórico as
lista), ou defina as chaves à mão e siga com o ambiente que você tem. Uma
volta nunca coloca de volta parte de uma revisão.

```sh
rapadura app env history agenda       # as revisões; * marca a aplicada agora
rapadura app env rollback agenda 3    # a revisão 3 de volta, reimplantada
```

Só você volta o ambiente, nunca as ferramentas de um agente: uma volta
pode remover um segredo ou fazer dele uma variável de novo.
`list_app_env` com `history: true` mostra as revisões ao seu agente, e ele
te dá o comando.

`rapadura app env apply agenda` manda de novo o ambiente, como o gateway o
guarda, para a pista de apps e reimplanta um app no ar, como uma revisão
`apply`: comando seu, nunca de um agente.

**O site da comunidade.** Os mesmos comandos aceitam `suite`, o app
Laravel do site da comunidade, como nome: as variáveis e os segredos dele
vão para um bloco do `.env`, a mudança de um membro espera o owner, e
algumas chaves são só do owner. Veja
[Apps Laravel](laravel.md#variaveis-e-segredos-do-site-da-comunidade).

**A impressão digital** são os 12 primeiros dígitos hex do SHA-256 do
valor: `printf %s "$valor" | sha256sum` diz se é o valor que você
queria, e uma impressão nova diz que ele mudou. A CLI e a página de
segredos mostram para você; as ferramentas de um agente não (dizem quem
definiu o segredo e quando), porque doze dígitos de um hash sem sal
permitem testar palpites de uma senha fraca.

**O que isso não cobre.** O código do seu app lê o ambiente dele: é para
isso que o ambiente existe. Um agente que publica código no app pode,
portanto, chegar aos segredos por esse código. Segredos mantêm valores
fora das ferramentas, da API, das listagens, dos logs e dos builds; não
tornam confiável o código que você publica. Por isso, num app com
segredos, o código dos seus agentes espera por você: veja a próxima seção.

**As regras.**

- Uma variável nunca substitui um segredo (`app_env_kind_conflict`):
  remova o segredo antes (`app secret unset`). Um segredo pode substituir
  uma variável; o recibo diz que o tipo mudou.
- Uma variável com cara de segredo é recusada (`app_env_looks_secret`):
  um nome com `PASSWORD`, `PASS`, `PWD`, `SECRET`, `TOKEN`, `PRIVATE`,
  `CREDENTIAL(S)` ou `APIKEY` como palavra, ou que termina em `KEY`.
  Quando o valor é público (uma chave publicável), diga com
  `--not-secret`. Uma URL com senha é segredo, diga você o que disser.
- `app env set CHAVE` sem `=valor` é recusado: antes de os segredos terem
  comando próprio, isso pedia um, e um hábito não pode transformar um
  segredo numa variável visível.
- `app secret set CHAVE=valor` é recusado: a linha de comando vai para o
  histórico do shell, para o `ps` e para a conversa de um agente.
- `PORT`, `RAPADURA_APP` e `RAPADURA_VERSION` são da plataforma;
  `RAPADURA_MIGRATE` é seu.
- Chaves são `A-Z`, dígitos e `_`; um valor é uma linha de até 4 KiB (um
  certificado vai em base64). No máximo 100 chaves. `app secret set`
  recusa uma entrada de mais de uma linha em vez de guardar a primeira:
  `head -n1` quando a primeira linha é o valor (como no `pass`),
  `base64 -w0` quando o valor é o todo.

## Seus agentes e seus segredos

Se um pedido é "do seu agente" depende do token que ele leva
(`rapadura agent list` mostra os tokens dos seus agentes), não do nome que
o cliente se dá: um script com o seu token de login é você, e um agente
com token próprio fica sob as regras abaixo.

Para conferir uma mudança, abra [Activity](https://agents.rapadura.net/me/activity).
Em **Actions by you and your agents**, **Actor type** indica se o Rapadura
registrou uma pessoa ou um agente. **Via** mostra o canal, como `cli` ou
`mcp`. Cada campo pode mostrar **Not recorded** mesmo quando o outro tem
valor. Um login pelo navegador pode mostrar `web` em **Via** e
**Not recorded** em **Actor type**.

Um agente pode ser guiado pelo que lê: uma página da web, uma issue, um
arquivo num repositório. Num app com segredo, código novo de um agente
poderia ler esse segredo e mandá-lo para fora. Por isso, quando um app
tem **pelo menos um segredo**, estes pedidos dos seus agentes (MCP:
`rapadura mcp` ou um conector como o claude.ai) **esperam a sua
decisão**:

- uma publicação (`publish_site`): o gateway guarda o envio como uma
  versão com o status `pending`. Primeiro faz o build isolado de uma imagem,
  só com variáveis e sem segredos de execução. Depois espera aprovação para
  iniciar ou promover essa imagem; a versão no ar continua no ar;
- uma lista de comandos agendados com um comando que o app ainda não roda
  (`set_app_cron`). Remover uma tarefa ou mudar a agenda dela não espera;
- **cada mudança no ambiente**: `set_app_env`, `unset_app_env` e uma
  importação pelo canal de um agente. Nada é gravado até você decidir.

Por que o ambiente também: ele guia o código do app e diz para onde o
código manda os seus segredos. `NODE_OPTIONS=--import=data:text/javascript,...`
faz o Node rodar o código do valor quando o app inicia, e esse código pode
ler cada segredo e mandá-lo para fora; `LD_PRELOAD`, `PHPRC`, `PYTHONPATH`,
`BASH_ENV` ou `PATH` fazem o mesmo em outros runtimes. E sem código
nenhum: um agente que aponta `MAIL_HOST` para o servidor dele faz o seu
app mandar a sua `MAIL_PASSWORD` para lá ao entrar para enviar e-mail (o
mesmo vale para `DB_HOST`, `REDIS_HOST` ou um `*_URL`). Nenhuma lista de
nomes pega o segundo caso, por isso toda mudança de um agente espera.

O agente recebe um recibo, não um erro: o número do pedido, o comando para
você e a página. Aprove só o que você pediu ao seu agente. Um pedido para
o ambiente mostra cada variável que ele define, com o valor, e cada uma
que ele remove: confira para onde aponta um host ou uma URL.

```sh
rapadura approvals                 # o que espera, com o conteúdo de cada pedido
rapadura approvals approve 12      # promove a imagem registrada se o plano ainda vale
rapadura approvals deny 12         # não promove; remove o código guardado
```

Em [Operations](https://agents.rapadura.net/me/operations), a lista compacta
de operações recentes mostra primeiro as mudanças em espera, os pedidos de
aprovação pendentes, as falhas e as operações que exigem atenção.
Selecione o nome da ação para ver os detalhes e acompanhar o andamento.

Se o link tiver um filtro repetido ou inválido, corrija o campo indicado.
Em **Full hostname**, informe um único nome de host completo. Em
**Operation state**, escolha o estado exato. O painel mantém o filtro
válido. Use **Filter operations** para aplicar a correção ou
**Clear filters** para recomeçar.

- Para encontrar **Built, waiting for approval**, escolha `succeeded`.
  O build terminou com o motivo `held`, sem colocar a nova versão no ar.
- Para encontrar **Waiting for approval**, escolha `awaiting_approval`.
  A operação precisa de aprovação para começar.

Se você iniciou a mudança, os detalhes mostram como cancelar a operação
antes do início ou pedir que ela pare no próximo ponto seguro. O que já
foi feito continua valendo. Se a operação exigir atenção, confira o
andamento e fale com o dono da plataforma antes de tentar de novo.

Para os comandos de recuperação exclusivos do dono da plataforma, use
`rapadura admin` no pod do gateway e `rapadurad admin` no devbox.
A versão disponível para membros não inclui o comando `admin`.

Em **Operations**, selecione **Review request #12** para o exemplo acima.
Quando aparecer **Waiting for owner approval**, use **Track request #12**
para acompanhar o pedido. Os dois links abrem
[Requests](https://agents.rapadura.net/me/requests) em `/me/requests?request=12`.
Sem número, **Open Requests** abre a lista. Só o dono da plataforma pode
decidir um pedido que exige a aprovação dele. Ele usa **Review owner request #12**
ou **Open owner review** para abrir [Approvals](https://agents.rapadura.net/approvals).

Se a página não carregar após o envio de uma decisão, selecione
**Reload this page**. O painel mantém o número válido do pedido atual ou os
filtros de **Operations**. Confira se o Rapadura registrou a decisão antes
de enviá-la de novo.

A página **Requests** confere seu acesso atual e traz o número do pedido
para a tela. Se uma mudança do agente espera sua decisão, **Linked request**
marca a linha em **Code from your agents**, mesmo que o número também apareça
em **My requests**. Se a marca ficar em **My requests**, confira o resultado
ali. Não há decisão para você tomar nesse pedido.

Se a verificação falhar, as decisões continuam desabilitadas. Selecione
**Check current requests** e confira o resultado antes de tentar de novo.
Se o número não aparecer ou for inválido, veja
[Acompanhar um pedido](../../pt/problemas.md#acompanhar-um-pedido).

Abrir o link não seleciona nem envia uma decisão. Confira se o número, o
app e a mudança exata batem com o recibo, principalmente se houver vários
builds para o mesmo app. Você ou o dono da plataforma pode escolher
**Approve** ou **Deny** e confirmar. Agentes não podem aprovar nem negar
pedidos.

- **Aprovar** promove a imagem registrada no envio, com checagem de saúde
  e troca; não refaz o build. O plano exato é conferido de novo: se a versão
  no ar, o ambiente, os segredos ou as tarefas mudaram, a aprovação ficou
  antiga (`stale_approval`) e nada é promovido. Peça um novo plano e uma
  nova aprovação. Uma imagem registrada que sumiu também invalida a
  aprovação: publique uma nova versão, sem reconstruir silenciosamente a
  aprovada. Só versões guardadas antes do registro de imagens são
  compiladas na aprovação, com aviso no log. Veja
  [Planos (EN)](../en/plans.md#an-approval-is-bound-to-its-plan). Uma mudança no
  ambiente guardada é feita como uma mudança sua: as mesmas checagens (se
  uma chave virou segredo nesse meio tempo, o pedido falha com esse
  motivo), uma revisão como `set variable MAIL_HOST (approved #12)` e o
  redeploy.
  **Se o app estiver ocupado** quando você aprova uma publicação (outra
  publicação ou mudança dele em andamento, ou a vaga de build do servidor
  tomada), o pedido continua aprovado. A resposta, a página **Requests** e
  o registro de auditoria explicam a espera. O Rapadura tenta de novo a cada
  minuto e aplica a mudança assim que puder com a sua aprovação. Para tentar
  na hora, selecione **Try now** em **Requests** ou aprove de novo.
  **Deny** descarta o pedido.
- **Negar** marca a versão como `denied` e remove o código dela. Uma lista
  de tarefas guardada nunca roda, e uma mudança no ambiente guardada não é
  feita.
  O build isolado já pode ter rodado; negar impede a promoção.
- **Ninguém decide em 7 dias:** o pedido é negado do mesmo jeito. Um pedido
  aprovado que ainda não pôde ser aplicado até lá é descartado do mesmo
  jeito, e o resultado diz por quê.
- **Apagar ou expurgar o app:** os pedidos abertos dele são negados.

**Antes do primeiro segredo: revise o que os seus agentes fizeram.**
Enquanto um app não tem segredo, nada espera: o seu agente pode criar o
app, publicá-lo e agendar as tarefas dele. Depois o agente te pede um
segredo (`request_app_secret`). O segredo iria na hora para esse código,
e ninguém o leu. Por isso o gateway sabe quem fez cada versão e cada
tarefa, e quem as revisou: as suas publicações e tarefas são revisadas
por você quando você as faz, e as de um agente que você aprova são
revisadas por você ao aprovar. Um segredo espera até a versão no ar e
cada tarefa estarem revisadas (`app_code_unreviewed`, também na página de
segredos):

```sh
rapadura versions agenda           # AGENT e REVIEWED de cada versão
rapadura app cron list agenda
rapadura app review agenda         # você leu: a versão no ar e as tarefas ficam revisadas por você
rapadura app secret set agenda MAIL_PASSWORD
```

Uma versão ou tarefa de antes de alguém registrar quem a fez tem o estado de
revisão `unknown`, não `reviewed`, e espera revisão do mesmo jeito;
`rapadura versions` e `list_versions` mostram `review_state`. O dono da
plataforma pode cobrir o código antigo de um app com uma exceção nomeada e
com prazo (`rapadurad admin exception add`; veja
[estados de revisão (EN)](../en/plans.md#review-states-and-named-exceptions)):
o app então informa que roda sob uma exceção, o que não é uma revisão.

```prompt
Mostre a versão publicada e as tarefas do meu app agenda, seus estados de revisão e os pedidos pendentes. Explique o que eu preciso revisar antes de adicionar um segredo. Não marque código como revisado, não decida pedidos e não solicite o valor do segredo; forneça o link protegido quando for apropriado.
```

`rapadura app review agenda --version 3` não marca nada se a versão 3
não for mais a que está no ar. Só você revisa: pelo canal de um agente o
gateway responde 403. Com `agent-code allow` (abaixo) um segredo não
espera revisão.

**O que nunca espera.** As suas publicações (a CLI, a API) rodam na hora,
também enquanto um pedido espera; elas não mexem na versão pendente.
`rapadura rollback` e `rapadura sites restore` rodam código que já rodou
no app e não esperam (um rollback para uma versão pendente é recusado:
aprove-a). Um `rollback_site` de um agente para uma versão que um agente
publicou e ninguém revisou é recusado num app com segredo
(`app_code_unreviewed`); você mesmo pode voltar para ela. As suas variáveis e os seus segredos, as listagens do ambiente
e do histórico, `request_app_secret` (ele não grava nada) e as exclusões
não esperam. Um app sem segredo nunca espera.

**Desligar para um app.** Se você confia aos seus agentes os segredos de
um app:

```sh
rapadura app agent-code agenda allow   # o código dos seus agentes roda na hora
rapadura app agent-code agenda ask     # volta ao padrão
```

Só você pode mudar isso: pelo canal de um agente o gateway responde 403.
O recibo do primeiro segredo de um app te lembra disso. `show_site` diz a
um agente a opção (`app.agent_code`) e se o código dele vai esperar
(`app.code_gate`).

## Comandos agendados

```prompt
Inspecione as tarefas agendadas atuais do meu app agenda e planeje uma tarefa chamada schedule para rodar php artisan schedule:run a cada cinco minutos, preservando todas as outras tarefas. Mostre a lista proposta e qualquer exigência de aprovação e espere minha confirmação antes de aplicar. Não mexa em outros apps, não peça segredos nem decida uma aprovação por mim. Se faltar acesso ou o plano for recusado, pare e me diga o que é necessário. Após minha confirmação, aplique a lista com uma chave de pedido, acompanhe a operação e informe se foi aplicada ou se aguarda minha aprovação.
```

```sh
rapadura app cron set agenda schedule "every 5m" -- php artisan schedule:run
rapadura app cron set agenda report "daily at 03:30" -- php artisan report:send
rapadura app cron list agenda
rapadura app cron unset agenda report
```

Agendas: `hourly`, `daily`, `weekly`, `every Nm` (N de 5 a 1440), `every
Nh` (1 a 24), `daily at HH:MM`. O comando roda dentro do contêiner que
está no ar, como o usuário do app, com limite de dez minutos; no máximo
10 tarefas. O agendador de um app Laravel é a primeira tarefa acima.

## Logs, versões, voltar, apagar

```prompt
Mostre as últimas 50 linhas de log e as versões guardadas do meu app agenda usando só as leituras permitidas a este agente. Identifique a versão no ar e o estado de revisão de cada versão. Não altere o app, não mexa em outros apps nem revele segredos. Se faltar acesso ou os logs não estiverem disponíveis, pare e me diga qual concessão falta e quem pode atualizá-la.
```

```prompt
Planeje voltar meu app agenda para a versão 3. Explique as exigências de revisão ou aprovação e o que a reversão não desfaz, e não aplique antes da minha confirmação. Não altere outro app, não publique código novo nem revele segredos. Se a versão 3 não estiver revisada, não estiver disponível, faltar acesso ou o resultado for incerto, pare e me diga o que eu ou o dono da plataforma precisamos fazer. Após minha confirmação, faça a reversão com uma chave de pedido, acompanhe a operação e informe a versão no ar e o resultado confirmados no recibo.
```

```prompt
Quero tirar meu app agenda do ar. Confira primeiro as permissões deste agente, explique o que a exclusão mantém (versões, ambiente e /data até o dono da plataforma expurgar) e peça minha confirmação antes de apagar. Não expurgue nada nem mexa em outro app. Se faltar acesso ou a exclusão falhar, pare e me diga o erro e quem precisa agir. Após minha confirmação, apague o agenda com uma chave de pedido, acompanhe a operação e informe o estado offline confirmado e como posso restaurá-lo.
```

```prompt
Restaure meu app agenda apagado se os arquivos guardados ainda existirem e este agente tiver permissão. Use uma chave de pedido; não recrie um app ausente, não publique código novo nem mexa em outro app. Acompanhe a operação e informe a versão e a URL confirmadas no recibo; se o app foi expurgado, faltar acesso ou o resultado for incerto, pare e informe a recusa e quem precisa tomar o próximo passo autorizado.
```

```sh
rapadura app logs agenda -n 200     # o que o contêiner imprimiu, o mais novo por último
rapadura versions agenda
rapadura rollback agenda 1
rapadura sites delete agenda --yes  # parado no servidor, uma página 410 no endereço, tudo guardado
rapadura sites restore agenda       # a última versão no ar volta a rodar
```

Os logs de um app são de quem é dono dele: o runtime de tenants também
confere que o app é seu antes de ler os logs, e responde `not_found` (404)
se não for, como para qualquer app que não é seu. Eles começam quando o app
foi posto no runtime (o primeiro build, a primeira mudança de ambiente ou o
primeiro comando agendado): um app que pega o nome de outro que o dono
expurgou nunca vê as linhas daquele, e não tem nenhuma até lá.

Um app apagado guarda versões, ambiente e `/data` até o dono expurgar
(`rapadurad admin purge-site`), o que remove as imagens e os dados de vez.
Apps apagados contam na sua cota de apps (1 por padrão) e na sua cota de
projetos de organizador (10 por padrão).

### O que uma reversão não desfaz

Uma reversão coloca de volta o **código** de uma versão anterior: a imagem
guardada volta a rodar, ou é reconstruída a partir do fonte se o servidor
não a tem mais. Ela não desfaz o que o código mais novo fez:

- **Migrations.** A imagem `php8.4` roda `php artisan migrate --force` em
  toda partida, então uma reversão para código mais antigo roda o comando
  sobre o esquema que o código mais novo deixou, e a próxima partida migra
  de novo. Uma migration que a versão mais nova rodou não é revertida.
  Planeje para isso: escreva migrations com as quais o código anterior
  consiga conviver, e faça uma cópia de `/data` antes de uma arriscada.
- **Uma migration que falha.** O contêiner não sobe (ele encerra e a
  checagem de saúde da troca falha), então a versão anterior continua
  servindo e o recibo diz que a nova não está no ar. O que a migration com
  falha já alterou continua alterado. `RAPADURA_MIGRATE=0` no ambiente pula
  as migrations; a partir daí elas ficam por sua conta.
- **Dados e mundo externo.** `/data` (SQLite, uploads) pertence ao app, não
  a uma versão. E-mails enviados, pagamentos cobrados e chamadas feitas a
  outros serviços não são desfeitos por nenhuma reversão.

Todo recibo e o `rapadura plan` trazem a mesma declaração: `recovery` tem
`code`, `data` e `external`. Veja [Planos (EN)](../en/plans.md).

## Limites

O dono pode aumentar os limites de um app dentro do teto do servidor (4
GB, 4 vCPU, 20 GB, 1024 processos, até 3 réplicas); valem a partir da próxima
publicação ou rollback:

```sh
rapadura app caps agenda --memory 1024 --cpus 2 --disk 4096 --replicas 2
```

### Alta disponibilidade com múltiplas réplicas (`--replicas 2..3`)

Definir `--replicas` acima de `1` distribui os pods entre os nós do cluster
atrás do proxy round-robin/failover `tenants-ingress`, com `PodDisruptionBudget`
(`minAvailable: 1`) e `RollingUpdate` (`maxUnavailable: 0, maxSurge: 1`):

- **Pré-requisitos**: banco PostgreSQL gerenciado ativo (`db.provision`), zero
  arquivos `.sqlite*` ativos em `/data` (execute `rapadura app db migrate-sqlite`
  antes) e distribuição HA de releases no runtime de tenants (`app_ha`).
- **Contabilização de cota**: os limites por usuário (`RAPADURA_MAX_CPUS_PER_USER`,
  `RAPADURA_MAX_MEMORY_MB_PER_USER`) e o orçamento do runtime multiplicam
  `cpus` e `memory_mb` pelo número de réplicas.
- **`/data` efêmero e Cloudflare R2**: pods multi-réplica **não** montam o PVC
  compartilhado em `/data` (`emptyDir` por pod). Armazene uploads e arquivos
  mutáveis em armazenamento de objetos externo (como Cloudflare R2 via
  `FILESYSTEM_DISK=s3`, `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY`,
  `AWS_BUCKET`, `AWS_ENDPOINT`, `R2_*` com `rapadura app env` / `secret`).

## Bancos PostgreSQL gerenciados e comandos avulsos

Apps podem anexar um banco PostgreSQL gerenciado mediante aprovação do dono
(`db.provision`), contabilizado no orçamento da pista e nos limites de CPU e
memória do dono do app (`256 MiB / 0,5 vCPU / 2048 MiB` por padrão, até o teto de
`1024 MiB / 1 vCPU / 4096 MiB`).

- Ao provisionar (direto para o dono da plataforma; por pedido de aprovação para
  staff ou agentes), a plataforma injeta `DB_CONNECTION`, `DB_HOST`, `DB_PORT`,
  `DB_DATABASE`, `DB_USERNAME`, `DB_PASSWORD` e `DATABASE_URL` no ambiente de
  execução do contêiner, e nunca na etapa de build.
- Essas sete chaves passam a ser gerenciadas pela plataforma: `env set`,
  `secret set`, `unset`, `apply-batch`, `import` e `rollback` recusam alterar ou
  remover essas chaves, e anexar um banco recusa se alguma delas já estiver
  definida no app.
- Ao apagar um app, o workload do banco é parado mantendo o PVC e o registro; ao
  restaurar, o banco sobe antes de colocar o app no ar; no expurgo, os objetos
  do banco e as credenciais guardadas são removidos.
- Apps de staff ativos (`/data`, com cópia consistente de bancos SQLite via
  `VACUUM INTO`, e qualquer PostgreSQL gerenciado ativo via
  `pg_dump --format=custom`) recebem backup diário criptografado fora do
  cluster via restic. Enquanto o app estiver apagado antes do expurgo, o último
  snapshot é preservado; após o expurgo pelo dono, os snapshots expiram na
  retenção normal.

```sh
rapadura app create agenda --runtime php8.4 --db postgres --rationale "banco transacional"
rapadura app db create agenda --memory 512 --cpus 0.5 --disk 2048
rapadura app db status agenda --size
rapadura app db caps agenda --memory 512 --cpus 1 --disk 4096   # só o dono; disco não reduz
rapadura app db rotate-password agenda
rapadura app db dump agenda -o agenda.dump                     # stream verificado (SHA-256 + bytes); só pessoa
rapadura app db sqlite agenda                                  # inspeciona bancos SQLite e quarentenas em /data
rapadura app db migrate-sqlite agenda --create-schema          # cutover cercado: linhas, PKs, SHA-256, pg_dump, quarentena
rapadura app db cleanup-sqlite agenda --confirm-backup         # só o dono após janela de quarentena (padrão 24h)
rapadura app run agenda -- php artisan migrate --force
```

## Agentes

As ferramentas MCP espelham a CLI: `create_app`, `publish_site` (com
`runtime` ao criar), `list_app_env`, `set_app_env` e `unset_app_env`
(variáveis), `request_app_secret`, `list_app_cron`, `set_app_cron`,
`show_app_db`, `request_app_db`, `run_app_command`, e as
ferramentas de hotsite `list_versions`, `rollback_site`, `site_logs`,
`delete_site`, `restore_site` num app. `list_zones` diz se a pista está
ligada (`apps.enabled`) e quais runtimes existem.

Agentes precisam de ações opt-in explícitas na concessão para bancos
gerenciados e comandos avulsos (`db.read`, `db.request`, `app.run`), e todo app
com banco gerenciado ativa a barreira de código de agentes exatamente como um
segredo. Num app com segredo ou banco gerenciado, `publish_site`, um
`set_app_cron` com comando novo, `run_app_command`,
`set_app_env` e `unset_app_env` esperam a sua decisão ([Seus agentes e
seus segredos](#seus-agentes-e-seus-segredos)); `list_approvals` mostra
os pedidos.

Nenhuma ferramenta recebe o valor de um segredo, e nenhuma remove um
segredo. `request_app_secret` recebe o nome e responde com o link da
página de segredos e o comando para você rodar (e, quando código feito
por um agente não está revisado, que você o revise e rode `rapadura app
review` antes); depois disso, `list_app_env` mostra a chave como segredo,
com quem definiu e quando. `list_versions` mostra `by_agent` e `reviewed`
de cada versão.
Quem é agente é o token, não a ferramenta: o `rapadura mcp` roda com um
token de agente só dele (pede um na primeira vez que inicia), o token que
o seu cliente MCP recebeu quando você o conectou (o login OAuth do
claude.ai, do Claude Desktop ou do Claude Code) também é um, e um token
de agente, em qualquer rota, a API REST inclusive, não define nem remove
um segredo, não vê uma impressão digital, não decide um pedido e faz só
o que a concessão dele cobre (`rapadura agent grant`, [Conectando seu
agente](/docs/pt/agentes.html)). O seu token de login é você com qualquer nome de
cliente ou rota, então um programa que você roda com ele é você; dê a um
programa um token próprio com `rapadura agent create`.
