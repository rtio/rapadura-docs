# Conectando seu agente

Conecte o agente de IA que você já usa. Ele recebe uma identidade própria e
atua dentro do seu acesso e da concessão dele. O login no GitHub, a entrada
de segredos e as aprovações humanas continuam com você.

## O jeito mais rápido

Cole isto no seu agente. Ele segue a configuração adequada
ao seu ambiente e para quando você precisa entrar ou aprovar uma mudança:

```prompt
Configure o rapadura para este agente seguindo https://agents.rapadura.net/docs/setup.md. Peça minha confirmação antes de instalar a CLI ou editar qualquer arquivo de configuração local, e mantenha todos os outros servidores MCP e configurações intactos. Não crie, publique nem altere sites, e nunca imprima ou me peça para colar um token ou credencial. Pare para eu concluir o login no GitHub ou a aprovação do conector MCP hospedado; se a conta responder not_invited, pare e avise para aguardar a aprovação do administrador. Ao terminar, confirme com whoami e liste meus sites com os endereços, ou diga que ainda não tenho nenhum.
```

## Configuração manual

- **Agente no seu computador:** o [MCP local](#2-ferramentas-mcp-locais-recomendado)
  usa a CLI e o login do GitHub já concluído.
- **Agente no navegador ou em um app hospedado:** o
  [MCP hospedado](#3-mcp-hospedado-sem-instalar-nada) conecta pelo navegador,
  sem instalar nada.

Depois de conectar, [teste uma consulta somente de leitura](#prompts-para-testar).
A referência de permissões abaixo explica os limites quando precisar de detalhes.

## Dono e permissões

Ao criar um site ou app, o Rapadura grava o ID do seu usuário como dono.
Um agente cria o app para a pessoa dele. Conhecer o endereço de outro app
não dá acesso de gerenciamento. Uma concessão limita o acesso que a pessoa
já tem. Usuários comuns não podem conceder apps de outras pessoas aos seus
agentes. O dono da plataforma é uma exceção: seu agente pode gerenciar apps
de outros usuários e apps compartilhados quando a concessão permitir. Uma
concessão ampla desse agente não se limita aos apps criados pelo dono.
Ações exclusivas de pessoas continuam recusadas.

| Tarefa | Pessoa dona do app | Agente dela | Membro do app da comunidade | Dono da plataforma |
|---|---|---|---|---|
| Inspecionar, publicar ou voltar um app pessoal | Próprios apps | Apps e ações da concessão; revisão e aprovação continuam valendo | Ser membro não dá acesso a apps pessoais | Pode administrar todos os apps |
| Operar o app compartilhado da comunidade | Precisa ser membro, exceto o dono da plataforma | A pessoa precisa ser membro ou dona da plataforma; a concessão precisa cobrir app e ação | Artisan dentro da política; não é uma cópia pessoal | Pode operar dentro da política do artisan |
| Alterar variáveis | Próprios apps | Com `env.write`; pode esperar aprovação | Ambiente compartilhado só quando habilitado; alterações de membros esperam aprovação | Dentro da política do destino |
| Definir ou remover segredos | Próprios apps; entrada protegida | Não pode; pode pedir o link de entrada protegida | Valem as regras e aprovações do ambiente compartilhado | Dentro da política; chaves exclusivas de root continuam protegidas |
| Aprovar pedidos ou marcar código revisado | Pedidos/código dos próprios apps | Não pode | Ser membro não concede aprovações da plataforma | Pode decidir/revisar dentro da política |
| Gerenciar tokens, concessões ou a plataforma | Apenas as próprias credenciais de agentes | Não pode | Apenas as próprias credenciais de agentes | Administração da plataforma |
| Ler ou apagar as mensagens guardadas por um formulário de receita; gerenciar uma sala de trivia | Próprios sites | Só com uma ação de receita explícita no host exato | Ser membro não dá nada | Não pode: os dados são só do dono do site |

### Permissões de receitas são opcionais

As receitas que coletam dados ou rodam uma sala ao vivo usam três ações
separadas: `recipe.form.manage` (criar e configurar um formulário, ver o
status sem conteúdo), `recipe.form.read` (ler, exportar e apagar as
mensagens guardadas) e `recipe.room.manage` (criar, ler, comandar e apagar
uma sala). Nunca fazem parte do padrão. Um token só tem uma delas quando
você a lista e nomeia o site exato:

```sh
rapadura agent create --name bio-reader --apps bio.rapadura.space --actions recipe.form.read
```

- Sem `--actions`, vale o conjunto padrão, sem ação de receita. O mesmo vale
  para tokens de antes das concessões e para o login de conectores
  (`rapadura mcp`, claude.ai): nenhum deles lê mensagens de formulário nem
  roda uma sala, e nenhum vai ler até você criar um token que diga isso.
- `*` nunca vale. Uma ação de receita com `--apps '*'`, ou com `*` ao lado de
  um host, é recusada ao criar o token; uma concessão guardada assim também
  não abre nada.
- `rapadura agent grant` e `rapadura agent list` mostram uma ação de receita
  só no token que a tem.
- `recipe.form.read` também apaga uma mensagem, porque apagar é uma mudança:
  exige token com escopo de publicação e mudanças de agentes ligadas. Só
  configurar o formulário (`recipe.form.manage`) nunca lê nem apaga mensagens.
- O papel de dono da plataforma não abre os dados de receitas de outra
  pessoa. Só o dono atual do site (ou o agente dele com a ação acima) abre;
  qualquer outra pessoa recebe `403 forbidden` e nenhum dado.

Tokens de agente sempre têm escopo de publicação hoje; um agente autorizado
com `recipe.form.read` pode apagar mensagens enquanto as mudanças de agentes
estiverem ligadas. Não há opção para criar um token de agente apenas de
leitura. Para consultar operações, conceda também `operation.read`
explicitamente.

A API de gerenciamento nunca devolve valores de segredos, nem ao dono da
plataforma. Organizadores e equipe com acesso a apps em contêiner ou ao site
Laravel da comunidade podem ler os guias públicos em [/docs/staff/](/docs/staff/) para os
guias de segredos, revisão de código e planos exatos.

```prompt
Mostre os sites e apps que este agente pode acessar, os donos quando disponíveis e as ações permitidas pela concessão. Diferencie apps pessoais do app compartilhado da comunidade. Não altere nada nem revele credenciais ou segredos. Explique qual permissão falta e qual pessoa pode ajustá-la.
```

## 1. Deixe o agente usar a CLI

Um agente de terminal pode usar a CLI instalada com um token de agente
próprio, ou usar o MCP local abaixo, que cria esse token sozinho. Seu login
salvo é uma credencial humana: rodar um comando por um agente não reduz suas
permissões. Não entregue o token de login a ele. Veja
[credenciais de agentes (EN)](../agents.md#an-agent-has-an-identity-of-its-own).

```prompt
Publique apenas a pasta ./dist como o hotsite meetup-sobral no rapadura, criando o site se ainda não existir. Confira primeiro o acesso e os limites deste agente e peça minha confirmação antes de criar ou publicar o site. Use um token próprio de agente e uma chave de pedido; não use meu token de login pessoal, não publique arquivos fora de ./dist nem altere outro site. Se o rapadura recusar arquivos, negar acesso ou acusar limite, pare e me diga o que falhou e o que preciso corrigir ou conceder. Aguarde a operação terminar e informe a URL no ar e a versão confirmadas no recibo.
```

O agente vai rodar algo como `rapadura publish ./dist --site meetup-sobral --create --json`
e ler o recibo. Para ensiná-lo de uma vez, aponte para o arquivo de
habilidade: <https://agents.rapadura.net/skill.md>. No Claude Code, por
exemplo, salve o conteúdo em `.claude/skills/rapadura/SKILL.md` no projeto.

## 2. Ferramentas MCP locais (recomendado)

A própria CLI é um servidor MCP. Registre uma vez e o agente passa a ter as
ferramentas `publish_site`, `list_sites`, `rollback_site` e companhia, com
upload direto das pastas do seu disco.

### Claude Code

```sh
claude mcp add --scope user rapadura -- rapadura mcp
```

`--scope user` deixa disponível em todos os projetos; sem ele, vale só no
projeto atual.

O `rapadura mcp` não usa o seu token de login: na primeira vez que inicia,
pede ao gateway um token de agente só dele (chamado `mcp:<hostname>`, todos
os seus apps, as ações padrão de agente, 30 dias), guarda ao lado do
seu login e renova um dia antes de acabar. `rapadura agent list` mostra,
`rapadura agent revoke` ou `rapadura logout` encerra. Um `rapadura` mais
antigo que 0.17 recebe `426 client_outdated` até você atualizar.

### Cursor

Adicione esta entrada em `~/.cursor/mcp.json` ou no `.cursor/mcp.json` do projeto.

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

### Codex CLI

Adicione esta entrada em `~/.codex/config.toml`.

```toml
[mcp_servers.rapadura]
command = "rapadura"
args = ["mcp"]
```

### Claude Desktop

Adicione esta entrada em `claude_desktop_config.json`.

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

### VS Code

`.vscode/mcp.json` no projeto, ou **MCP: Add Server** para o
seu perfil.

```json
{ "servers": { "rapadura": { "type": "stdio", "command": "rapadura", "args": ["mcp"] } } }
```

### Gemini CLI

Adicione a entrada do rapadura do [exemplo do Cursor](#cursor) em `~/.gemini/settings.json`.

### Windsurf

Adicione a entrada do rapadura do [exemplo do Cursor](#cursor) em `~/.codeium/windsurf/mcp_config.json`.

### Zed

Nas configurações de MCP do Zed, escolha **Add Local Server**. Dê o nome `rapadura` ao servidor, com o comando `rapadura` e o argumento `mcp`. [Guia de MCP do Zed](https://zed.dev/docs/ai/mcp).

### Outros clientes MCP

Configure um servidor stdio com o comando `rapadura` e o argumento `mcp`.

Se o agente reclamar que não achou o comando, use o caminho completo
(`~/.local/bin/rapadura`).

## 3. MCP hospedado (sem instalar nada)

Para agentes que rodam fora do seu computador, o gateway oferece MCP por HTTP
em `https://agents.rapadura.net/mcp`. Você entra pelo navegador (OAuth, do
jeito que o claude.ai funciona) ou com um token próprio criado por
`rapadura agent create`. O token pessoal de `rapadura login` é recusado
nesse endpoint com `agent_token_required`.

### claude.ai

No claude.ai ou no Claude Desktop, use o conector personalizado.

1. No claude.ai, abra **Settings → Connectors** e escolha **Add custom
   connector**.
2. Dê o nome `rapadura` e informe a URL `https://agents.rapadura.net/mcp`.
   Deixe o client id e o secret de OAuth (opções avançadas) em branco: o
   conector se registra sozinho no gateway.
3. Clique em **Add** e depois em **Connect**. Abre uma página do rapadura:
   entre com o GitHub (vale o mesmo convite da CLI), desmarque o que o
   conector não deve fazer (veja abaixo) e aperte **Approve**.
4. De volta ao claude.ai, ative o conector numa conversa e peça o que
   quiser. O Claude Desktop mostra os mesmos conectores quando você está
   logado no claude.ai.

A aprovação cria um token chamado `oauth:Claude`, que aparece, e pode ser
cortado, na sua página <https://agents.rapadura.net/me> (o owner também pode
vê-lo e revogá-lo); desconectar o conector no claude.ai também o revoga.
Ele se renova sozinho
por até 90 dias sem perguntar de novo. Cada renovação usa o refresh token
uma vez só: quando o mesmo refresh token volta depois de usado, mesmo no
mesmo instante (uma cópia dele em outras mãos), o gateway encerra essa
conexão, e você conecta de novo. O conector não ganha nada que o seu
próprio login da CLI não faça, e cada ação fica registrada no seu nome.

### O que um conector pode fazer

A página de consentimento lista o que o cliente pediu, uma caixa por escopo,
todas marcadas. Desmarque o que você não quer que o conector faça antes de
apertar **Approve**: ele recebe só o que ficou marcado.

| Escopo | O conector pode | Ações |
|---|---|---|
| `mcp:read` | Ver seus hotsites e apps, as variáveis deles (nunca o valor de um secret), os limites e as operações. Sempre incluído; não dá para desmarcar. | `site.read`, `env.read`, `caps.read`, `operation.read` |
| `mcp:publish` | Criar, publicar, voltar versão e restaurar seus hotsites e apps, e abrir pedidos de domínio e de aprovação para o owner. | `site.create`, `site.publish`, `site.rollback`, `site.restore`, `domain.request`, `approval.request` |
| `mcp:write` | Definir as variáveis e os cron jobs dos seus apps. | `env.write`, `cron.write` |
| `mcp:admin` | Apagar seus hotsites e apps, e rodar artisan nos apps Laravel que você recebeu. | `site.delete`, `artisan.run` |

O claude.ai e a maioria dos clientes pedem `mcp`, que vale pelos quatro. Um
cliente pode pedir menos nomeando escopos, por exemplo
`scope=mcp:read mcp:publish`; o `mcp:read` sempre vem junto. Um escopo `mcp:`
que o gateway não conhece é recusado com `invalid_scope`; os outros
(`openid`, `offline_access`) são ignorados. O que o conector tentar
além do que você aprovou é recusado com `403 grant_denied`, com o nome da
ação. A renovação mantém exatamente o que você aprovou e nunca acrescenta
nada. Para mudar, desconecte o conector e conecte de novo.

### Claude Code via HTTP

Adicione o servidor sem cabeçalho e entre pelo navegador:

```sh
claude mcp add --transport http rapadura https://agents.rapadura.net/mcp
```

Depois, dentro do Claude Code, rode `/mcp`, escolha `rapadura` e siga o link
de login. Ou pule o navegador e passe um token feito para o agente
(`rapadura agent create --name claude-code`; o endpoint recusa o seu token
de login com `agent_token_required`):

```sh
claude mcp add --transport http rapadura https://agents.rapadura.net/mcp \
  --header "Authorization: Bearer SEU_TOKEN"
```

Nessa modalidade o gateway não lê o seu disco: o `publish_site` recebe os
arquivos inline (`files: [{path, content}]`). Serve bem para o agente que
escreve o HTML na hora.

O login pelo navegador exige que o OAuth app do GitHub do gateway esteja
configurado para a web (o owner define `RAPADURA_GITHUB_CLIENT_SECRET`, como
para a página de aprovações). Sem isso, a página de login responde 503 e
explica o motivo; o cabeçalho com token continua funcionando.

## O que as ferramentas fazem

| ferramenta | para quê |
|---|---|
| `whoami` | quem está logado, papel, escopos do token e limites da concessão do agente, além da visão geral da sua conta: tokens e conectores no seu nome, uso nos últimos 30 dias, ações recentes e recusas da política, e próximos passos de entrada (use `list_sites`, `show_site`, `list_approvals`, `list_operations` e `show_limits` para detalhes específicos) |
| `list_zones` | domínios disponíveis, nomes reservados, limites |
| `list_sites`, `show_site` | seus hotsites e o estado de cada um |
| `create_site` | reserva um endereço sem publicar nada |
| `publish_site` | publica uma pasta (local) ou arquivos inline (hospedado); `create=true` cria antes |
| `list_versions`, `rollback_site` | histórico e volta de versão |
| `delete_site` | tira do ar; o agente deve confirmar com você antes |
| `restore_site` | traz de volta um site apagado |
| `request_domain`, `list_approvals` | pede ao owner um domínio próprio para um site estático e acompanha o pedido |
| `list_domains`, `remove_domain` | os domínios próprios ligados a um site estático, e desligar um na hora (sem aprovação; o agente deve confirmar com você antes) |
| `show_limits` | seus limites, quanto você usa deles (sites, armazenamento, mudanças em andamento, envios) e o que está reservado; 0 é sem limite |
| `plan_change` | o que uma mudança seria antes de fazê-la: o plano e o digest dele, se espera uma pessoa e por quê, sob o que fica retida e o que não pode ser desfeito; nada é gravado |
| `site_traffic` | contagem recente por classe de status HTTP de um site estático no ar, sem dados dos visitantes |
| `site_logs` | linhas do log que podem incluir endereços dos visitantes e parâmetros da URL |

Para resumir o tráfego, peça `site_traffic` com o `host` do site e, se quiser,
o número de linhas em `lines` (padrão de 200, máximo de 2.000). A ferramenta
agrupa as respostas de 1xx a 5xx. O tamanho da amostra inclui as linhas
ignoradas por falta de um status válido. A amostra não indica o número de
visitantes nem cobre um período específico. Se a ferramenta estiver
indisponível, evite enviar os logs brutos no lugar do resumo.

Toda escrita devolve um **recibo** lido de volta do servidor. Ele traz o
endereço, a versão, o que mudou, avisos e a operação. Uma operação aceita ou
em andamento não está concluída. Peça o ID da operação, o estado e o próximo
passo. O agente acompanha com `get_operation`. (Organizadores e equipe também
têm ferramentas para apps em contêiner e para o site da comunidade,
documentadas em [/docs/staff/](/docs/staff/).)

## Prompts para testar

Depois de conectar, comece por um destes. Mais exemplos, com os comandos que
o agente vai rodar, em [Receitas: sites estáticos](receitas-estaticos.md).

```prompt
Verifique quem eu sou no rapadura e liste os sites que este agente pode acessar, mostrando o endereço, o estado e a versão no ar de cada um. Use apenas leituras; não altere nada nem imprima tokens ou credenciais. Se o agente não estiver autenticado ou faltar acesso, pare e me diga se preciso entrar novamente ou ajustar a concessão do agente.
```

```prompt
Usando a visão geral da minha conta no rapadura (whoami), resuma o que os meus agentes fizeram nos últimos 30 dias, se alguma ação foi recusada e quais máquinas e agentes têm um token no meu nome. Apenas leitura: não altere nada, não tente revogar tokens e nunca imprima valores de tokens ou credenciais. Se algum token precisar ser revogado ou faltar acesso a este agente, pare e me diga o que fazer em https://agents.rapadura.net/me ou na CLI.
```

```prompt
Crie um hotsite estático para o meetup PHP Sobral de novembro (data, local, tema e link de inscrição) na pasta ./meetup-sobral-nov e prepare a publicação no rapadura como meetup-sobral-nov. Se faltar algum detalhe do evento, pergunte antes em vez de inventar. Mostre os arquivos gerados e peça minha confirmação antes de criar ou publicar o site. Publique apenas ./meetup-sobral-nov com uma chave de pedido; não altere outro site nem inclua segredos ou scripts de servidor. Se o nome não estiver disponível, algum arquivo for recusado ou o acesso/limite impedir a publicação, pare e me diga o que preciso mudar ou conceder. Ao concluir, informe a URL no ar e a versão confirmadas no recibo.
```

### Prontidão das receitas

Antes de montar uma receita, execute `rapadura recipe readiness ID --site HOST`
para um site existente, ou omita `--site` para um projeto novo. A prontidão
observada é separada da maturidade da receita. Formulários de contato e salas
de trivia são experimentais e ficam desligados até o operador ativá-los.
