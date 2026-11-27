# Site Laravel da comunidade

> **Para organizadores.** Operar o site Laravel da comunidade é para a
> equipe e os organizadores da organização que receberam acesso, não um
> recurso de toda conta de membro. Como membro convidado, você publica
> [hotsites estáticos](/docs/pt/comecando.html) em `rapadura.space` e mostra o que faz
> no seu [perfil público e no Explore](/docs/pt/perfil.html).

Além dos hotsites, o servidor roda **apps Laravel**.
O primeiro é o **`suite`**, o site da comunidade PHP Com Rapadura, em
<https://phpcomrapadura.org> (o antigo site WordPress foi removido em
2026-11-23: `legacy.phpcomrapadura.org`, `new.phpcomrapadura.org` e os antigos
endereços do WordPress redirecionam para a página inicial, como
`novo.phpcomrapadura.org` redireciona para o domínio principal).

O `rapadura artisan` dá a você e ao seu agente o `artisan` do app: sem SSH,
sem senha do servidor, com
uma política que deixa inspecionar e operar o app sem mexer no código, no
banco ou nos segredos dele, e com cada comando no log de auditoria.

Não é deploy. Mudança de código passa pelo repositório do app
([PHPcomRapadura/suite](https://github.com/PHPcomRapadura/suite)): um merge
na `main` publica sozinho, e é esse deploy que roda as migrations, logo
depois de um dump do banco. O `rapadura artisan` serve para olhar o app
rodando e cuidar dele.

## Quem pode usar

- O **owner** usa todos os apps.
- As demais pessoas usam os apps que o owner liberou para elas
  (`rapadurad admin artisan-access suite --grant <login>`).

```sh
rapadura artisan apps
```

```text
APP    URL                         ALSO                    MEMBERS  ENV
suite  https://phpcomrapadura.org  www.phpcomrapadura.org  -        3 keys, revision 7
```

`ENV` é quantas variáveis e segredos o gateway guarda para o `.env` do app
e a revisão deles aplicada agora ([abaixo](#variaveis-e-segredos-do-site-da-comunidade)).

Um app ao qual você não tem acesso responde `not_found`, igual a um que não
existe.

## Rodar o artisan

Tudo depois de `--` vai para o `artisan`. Ele roda no servidor como o
usuário do app, na versão que está no ar, sem perguntas
(`--no-interaction`), por no máximo 3 minutos.

```sh
rapadura artisan suite -- about
rapadura artisan suite -- route:list --path=cfp
rapadura artisan suite -- migrate:status
rapadura artisan suite -- db:table users
rapadura artisan suite -- config:cache
rapadura artisan suite -- cache:clear
rapadura artisan suite -- down --retry=60 --secret=pode-entrar
rapadura artisan suite -- up
```

```sh
rapadura artisan suite -- about --only=environment
```

```text
  Environment ................................................................
  Application Name .......................................... PHP com Rapadura
  Laravel Version .................................................... 13.34.0
  PHP Version ......................................................... 8.4.23
  Composer Version .................................................... 2.10.2
  Environment ..................................................... production
  Debug Mode ............................................................. OFF
  URL ..................................................... phpcomrapadura.org
  Maintenance Mode ....................................................... OFF
  Timezone ............................................................... UTC
  Locale ............................................................... pt_BR
```

Dá para chamar o app por qualquer um dos endereços dele também
(`rapadura artisan phpcomrapadura.org -- about`). O nome `suite` não muda
mesmo que os endereços mudem, então use ele em scripts e prompts.

A saída e o código de saída são os do artisan. Com `--json` você recebe
`stdout`, `stderr` e `exit_code` separados. Pelo MCP as ferramentas são
`list_apps` e `artisan` (`{"app": "suite", "args": ["route:list", "--json"]}`).

### O que é permitido

| para | comandos |
|---|---|
| olhar o app | `about`, `env`, `list`, `help`, `inspire`, `route:list`, `migrate:status`, `schedule:list`, `event:list`, `db:table` |
| caches | `optimize`, `optimize:clear`, `config:cache`, `config:clear`, `route:cache`, `route:clear`, `view:cache`, `view:clear`, `event:cache`, `event:clear`, `clear-compiled`, `cache:clear`, `cache:forget` |
| modo de manutenção | `down` (com `--retry=`, `--refresh=`, `--secret=`, `--with-secret` e `--redirect=/um-caminho-do-site`), `up` |
| limpeza | `auth:clear-resets`, `sanctum:prune-expired` |

Escreva o nome do comando inteiro: o artisan aceita abreviações (`tink` roda
o `tinker`), o rapadura não.

Recusados sempre, com o motivo no erro:

| comandos | por quê |
|---|---|
| `tinker`, `invoke-serialized-closure` | rodam PHP arbitrário |
| `migrate` e `migrate:*` (menos `migrate:status`), `db:seed`, `db:wipe`, `model:prune` | mexem no banco fora de um deploy; o deploy roda as migrations depois de um dump |
| `db` | shell interativo do banco; `db:table <tabela>` descreve uma tabela |
| `config:show`, `db:show`, `key:generate`, `env:encrypt`, `env:decrypt` | leem ou trocam segredos (o `config:show` mostra senhas; o `db:show` mostra host, usuário e o `DB_URL` da conexão como está, com a senha que estiver nele) |
| `make:*`, `install:*`, `vendor:publish` e os outros `*:publish`, `storage:link`, `schema:dump`, `package:discover` | escrevem código ou arquivos na versão; mudança passa pelo repositório |
| `serve`, `dev`, `queue:*`, `schedule:*` (menos `schedule:list`) | processos longos; quem roda o app é o servidor, e ele não tem workers de fila nem agendador |
| `model:show` | instancia qualquer classe pelo nome |
| qualquer argumento que comece com `--env` (`--env=local`, `schedule:list --environment=…`) | o Laravel lê como o ambiente, que o servidor define |
| `migrate:status --path`, `--realpath` | leem migrations de outro diretório |
| `down --redirect=<outro site>`, `down --refresh=<o que não for segundos>`, `down --render`, `down --status` | o site mandaria todo visitante para outro lugar; as opções vão com `=` |
| `cache:clear <store>`, `cache:clear --locks` | só o cache padrão; o `--locks` também esvazia o banco que guarda as sessões (todo mundo sai da conta) |

Comando que não está em nenhuma das listas é recusado até o owner liberar
(`artisan_refused`, com a lista na dica). A política vale para o owner
também: o que passar dela é feito no servidor.

## Variáveis e segredos do site da comunidade

O gateway guarda uma parte do `.env` do site da comunidade: as variáveis
(configuração que não é secreta, como uma feature flag) e os segredos
(senhas e chaves, que ninguém lê de volta) que você define com os comandos
dos [apps](apps.md#variaveis-e-segredos), com o nome `suite`.

> O aplicador roda com o agentd do site da comunidade, no Pod dele. Onde
> ele não está instalado, toda mudança responde `app_env_unavailable` (503)
> e nada é gravado. Listar funciona.

```sh
rapadura app env list suite                       # variáveis com valor, segredos com impressão digital
rapadura app env set suite FEATURE_X=on           # uma variável
rapadura app secret set suite PUSHER_APP_SECRET   # um segredo: pedido no prompt, nunca na linha de comando
rapadura app env unset suite FEATURE_X
rapadura app env import suite .env.suite          # várias variáveis numa mudança só
rapadura app env apply-batch suite --set FEATURE_X=on --unset OLD   # variáveis e segredos numa mudança só
rapadura app env history suite                    # cada mudança: quem, quando, se aplicou
rapadura app env rollback suite 6                 # só o owner
rapadura app env apply suite                      # só o owner: grava o bloco de novo
```

A página de segredos é <https://agents.rapadura.net/apps/suite/secrets>, e
o `request_app_secret` dá esse link com `?key=CHAVE` a um agente.

**O que uma mudança faz.** O gateway escreve um bloco no fim do
`shared/.env`, entre duas linhas de marcação, com todas as chaves que
guarda:

```text
# >>> rapadura env (revision 7) >>>
# Written by rapadura. An edit here is lost at the next apply.
FEATURE_X='on'
# <<< rapadura env <<<
```

O resto do arquivo, a parte do administrador, fica com os mesmos bytes.
Depois roda o `config:cache`, e o site tem de responder 200 em `/up` e em
`/` (em modo de manutenção, só `/up`). Cada mudança é uma revisão do
ambiente, com quem fez e se aplicou.

**Quando falha.** Se o bloco não é gravado, o `config:cache` falha ou o
site não responde 200 depois da mudança, o gateway põe o `.env` antigo de
volta, roda o `config:cache` de novo, confere o site de novo e devolve as
chaves antigas ao seu banco: nada mudou, e a resposta é
`app_env_apply_failed` (502) com o texto do artisan, o valor de cada
segredo trocado por `[secret CHAVE]`, também as formas escapadas ou
codificadas dele (entre aspas, em JSON, numa URL). O histórico mostra a tentativa como
`failed, reverted`. Só volta o que a mudança gravou: quando o bloco dela
nunca chegou ao `.env`, o arquivo fica como está, e um `.env` mais antigo
nunca volta. Depois que o gateway guardou uma mudança, ele termina o
apply, ou a volta, mesmo que a sua conexão caia. Uma chave que a parte do administrador também define é
recusada antes de qualquer mudança (`app_env_apply_failed`, 409): o root
tira ela de lá primeiro. As outras recusas do aplicador (um deploy
segurando o lock do `.env`, o dono ou o modo do arquivo, marcadores
danificados) também são 409, e a dica diz o que fazer em cada uma.

**Uma mudança, uma operação.** Uma mudança no ambiente do site da comunidade,
incluindo o lote (`PUT /v1/sites/suite/env` com `set` e `unset`,
`apply_app_env`, `apply-batch`), é validada por inteiro antes de qualquer
gravação, gerando uma revisão e uma operação `laravel.env` (`rapadura ops
show`). Um lote que deixa o ambiente como está não cria revisão nem grava
nada (`changed: false`). A mesma trava dos apps recusa uma variável cujo
nome ou valor pareça segredo, a menos que a chave seja liberada com
`not_secret`; o tipo que você escolhe decide o que é confidencial, nunca o
palpite. Uma mudança que espera o owner leva um segredo, ou apenas
variáveis: envie um segredo sozinho.

**Três ponteiros.** `state` aparece em toda resposta e em `rapadura app env
list`. Ele mostra a revisão desejada (`desired`, a mais nova), a revisão
aplicada (`applied`, o bloco foi gravado e `config:cache` rodou) e a revisão
saudável (`healthy`, `/up` e `/` responderam). Uma mudança só fica `healthy`
quando essas checagens passam. Os workers em execução carregam o bloco via
`config:cache`; o agendador roda o mesmo artisan.

**Degradado.** Quando uma mudança falha e a reversão não termina (o `.env`
antigo não voltou, `config:cache` ou a checagem depois da reversão falhou,
ou o banco não foi restaurado), a resposta é `env_degraded` (502), o
histórico diz `revert incomplete (DEGRADED, not restored)`, e `state` fica
`degraded` com o motivo: nunca "restaurado". Até o owner conferir `.env` e
`.env.rapadura-prev` no Pod do site da comunidade e aplicar o bloco de novo
(`rapadura app env apply suite`), qualquer outra mudança é recusada com
`env_degraded` (409).

**Quem pode o quê.**

| | o owner | o agente do owner | um membro | o agente de um membro |
|---|---|---|---|---|
| listar as variáveis | sim | sim | sim | sim |
| ver a impressão digital de um segredo | sim | não | sim | não |
| definir ou remover uma variável | aplica | aplica | espera o owner | espera o owner |
| definir ou remover um segredo | aplica | não | espera o owner | não |
| uma chave protegida | aplica | não | não | não |
| `APP_KEY`, `APP_ENV`, `APP_PREVIOUS_KEYS` | não | não | não | não |
| importar | aplica | aplica | espera o owner | espera o owner |
| voltar (rollback), aplicar (apply) | aplica | não | não | não |

Um **membro** é alguém a quem o owner deu acesso ao app
(`rapadurad admin artisan-access suite --grant <login>`).

**Chaves protegidas.** Só o owner, como pessoa (a CLI, a página), define;
os demais, o agente do owner também, recebem `app_env_protected` (403). Um
nome que termina em `*` vale para toda chave que começa com ele.

| chaves | o que decidem |
|---|---|
| `APP_*` | o próprio app: `APP_DEBUG=true` mostra o ambiente numa página de erro pública, `APP_URL` monta todo link |
| `ADMIN_*`, `AUTH_*` | a conta de admin, os logins e a troca de senha |
| `DB_*`, `REDIS_*`, `CACHE_*`, `SESSION_*`, `QUEUE_*`, `MEMCACHED_*`, `DYNAMODB_*`, `BEANSTALKD_*` | para onde vão os dados, as sessões e os jobs |
| `MAIL_*` | para onde vão os e-mails, a troca de senha também |
| `AWS_*`, `FILESYSTEM_*`, `CLOUDFLARE_*`, `R2_*` | para onde vão os uploads, e as chaves deles |
| `LOG_*`, `SLACK_*`, `SENTRY_*` | para onde vão os logs e os erros, com os dados das requisições |
| `VITE_*`, `ASSET_URL`, `MIX_ASSET_URL` | de onde uma página carrega os scripts (um endereço do build também) |
| `TRUSTED_PROXIES`, `SANCTUM_STATEFUL_DOMAINS` | em quem o site confia para o endereço do visitante e para o login por cookie |
| `TELESCOPE_ENABLED`, `DEBUGBAR_ENABLED` | ferramentas de debug que mostram as requisições, as queries e o ambiente |
| `BCRYPT_ROUNDS` | o quanto os hashes de senha são difíceis de quebrar |

- **`APP_KEY`, `APP_ENV` e `APP_PREVIOUS_KEYS`** ficam com o root, para
  todo mundo: não entram no bloco. O Laravel também decifra cookies e URLs
  assinadas com cada chave de `APP_PREVIOUS_KEYS`, então uma chave que
  outra pessoa conhece ali é tão ruim quanto um `APP_KEY` conhecido.
- **A mudança de um membro espera o owner.** Ela vira um pedido
  (`laravel.env`, 202 com o pedido): nada muda até o owner aprovar em
  <https://agents.rapadura.net/approvals>, na página `/me` dele ou com
  `rapadura approvals approve <id>`. O owner vê as chaves, o valor de cada
  variável e a impressão digital de cada segredo (os 12 primeiros dígitos
  hex do SHA-256; `printf %s "$valor" | sha256sum`). O valor do segredo
  espera selado no gateway; ele é apagado quando o owner nega o pedido ou
  depois de 7 dias. Aprovada, a mudança aplica como acima, e a revisão dela
  nomeia o membro e o pedido.
- Uma chave só tem efeito se algum arquivo de config do suite ler ela com
  `env()`.

## Bom saber

- **Mudar o resto do `.env`.** A parte do administrador (o banco, o
  `APP_KEY`, tudo fora do bloco) é editada pelo root no servidor; depois,
  quem tem acesso aplica com `rapadura artisan suite -- config:cache`.
- **Modo de manutenção.** O `down` tira o site do ar para todo mundo, com
  503. Com `--secret=<palavra>`, visitar `https://<endereço>/<palavra>` uma
  vez libera o seu navegador. Todo deploy termina com `up`, então um merge na
  `main` traz o site de volta mesmo que alguém tenha tirado do ar à mão.
- **Sem segredos na saída.** `about` e `db:table` mostram drivers,
  colunas, índices e tamanho das tabelas, não senhas nem dados de conexão.
- **Auditoria.** Todo comando, recusado ou não, vai para o log de auditoria
  como `artisan.run`, com os valores de `--secret=` e parecidos escondidos.

## O que uma reversão não desfaz

O deploy do site da comunidade faz dump do banco e roda `migrate` antes da
troca. Restaurar um release anterior restaura o código dele, mas não desfaz
uma migration do release mais novo. Restaure o dump anterior do banco para
revertê-la. A reversão também não desfaz ações externas como e-mails,
pagamentos ou chamadas a outros serviços. O mesmo vale para apps na pista de
apps: os contêineres deles rodam `migrate` em toda partida e não sobem se ela
falhar. Veja [Apps](apps.md#o-que-uma-reversao-nao-desfaz).

## Prompts para testar

```prompt
Verifique se o site da comunidade (suite) está saudável usando apenas comandos somente leitura do rapadura artisan (about e migrate:status). Informe o resumo do ambiente, se o modo de manutenção está ligado e se há alguma migration pendente. Não altere configuração, não limpe caches, não mude o modo de manutenção, não rode migrations, não mexa em outro app nem revele segredos. Se o acesso for negado (not_found ou grant_denied) ou retornar artisan_unavailable, pare e me diga o que falhou e que o dono da plataforma precisa conceder acesso ou verificar o serviço.
```

```prompt
O administrador mudou o .env do site da comunidade (suite). Confira primeiro meu acesso e peça minha confirmação antes de rodar rapadura artisan suite -- config:cache. Não rode nenhum outro comando do artisan, não altere variáveis de ambiente, não peça segredos nem mexa em outro app. Após minha confirmação, rode config:cache com uma chave de pedido, acompanhe a operação e confirme se https://phpcomrapadura.org continua respondendo normalmente. Se faltar acesso, o comando falhar, o resultado for incerto (uncertain_result) ou o site não responder, pare sem repetir às cegas e informe o erro exato e o ID da operação para o dono da plataforma investigar.
```

```prompt
Prepare para colocar o site da comunidade (suite) em modo de manutenção com uma palavra aleatória de uso único para passar (nunca reutilize uma senha, token ou credencial existente). Primeiro lembre que artisan down responde 503 para todos os visitantes em https://phpcomrapadura.org e peça minha confirmação antes de executar. Não altere nada além disso, não mexa em outros apps e só rode artisan up quando eu pedir explicitamente. Se faltar acesso, alguma opção for recusada ou o comando falhar ou retornar uncertain_result, pare e informe o erro exato e o ID da operação para eu ou o dono da plataforma agirmos. Após minha confirmação, rode artisan down com uma chave de pedido, acompanhe a operação, confirme que o modo de manutenção está ativo e me dê a URL de acesso.
```

```prompt
Liste as variáveis atuais e o estado do ambiente do site da comunidade (suite) e peça minha confirmação antes de definir FEATURE_X=on. Altere apenas FEATURE_X no suite: não mexa em chaves protegidas, segredos ou outros apps, e não tente aprovar pedidos nem reverter o ambiente. Após minha confirmação, envie a mudança com uma chave de pedido e acompanhe a operação. Se ficar esperando o owner, informe o número do pedido e não diga que foi aplicada; se aplicar diretamente, informe as revisões desired, applied e healthy confirmadas. Se o gateway responder app_env_protected, grant_denied, env_degraded ou uncertain_result, pare sem repetir às cegas e explique os fatos e o que o dono da plataforma precisa verificar ou aprovar.
```

## Erros

| código | quando |
|---|---|
| `artisan_refused` | o comando está fora da política; a mensagem diz por quê, a dica o que fazer |
| `not_found` | o app não existe, ou você não tem acesso a ele; `rapadura artisan apps` |
| `forbidden` | seu token é só de leitura |
| `artisan_unavailable` | a trilha Laravel está desligada neste gateway, ou a lista de apps do servidor está quebrada; avise o administrador |
| `app_env_unavailable` | o ambiente do site da comunidade não está ligado neste gateway (ou o aplicador não respondeu); nada foi gravado |
| `app_env_protected` | uma chave protegida, que só o owner define, ou `APP_KEY`, `APP_ENV` ou `APP_PREVIOUS_KEYS`, que ficam com o root |
| `app_env_apply_failed` | a mudança não aplicou: 502, o `.env`, o cache e as chaves antigas voltaram; 409, o bloco foi recusado e nada mudou |

Todos os códigos: [códigos de erro](/docs/errors.html).
