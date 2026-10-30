# Conectando seu agente

Tudo que a CLI faz, o seu agente também faz, e funciona com qualquer agente:
o que roda comandos no terminal usa a CLI, o que fala MCP se conecta ao
servidor MCP do rapadura, no seu computador ou pela web. Em todos os casos o
agente age **com o seu usuário**: ele enxerga só os seus sites e cada ação
fica registrada no seu nome.

## O jeito mais rápido

Cole isto no seu agente. Ele lê as instruções de configuração, instala o que
o seu ambiente permitir, acompanha você no login do GitHub e se conecta
sozinho:

```prompt
Configure o rapadura para mim seguindo https://agents.rapadura.net/docs/setup.md. Instale a CLI se este ambiente permitir, me ajude a entrar com o GitHub e conecte o rapadura a este agente. No fim, me diga quem eu sou no rapadura e quais sites eu tenho.
```

Ele segue os passos abaixo; você também pode fazer à mão. As maneiras 1 e 2
precisam da CLI instalada e de um `rapadura login` ([Começando](comecando.md));
a terceira não precisa instalar nada.

## 1. Deixe o agente usar a CLI

Se o seu agente roda comandos no seu computador (Claude Code, Codex CLI,
Cursor em modo agente), basta a CLI estar instalada e logada. Peça em
português mesmo:

```prompt
Publique a pasta ./dist como o hotsite meetup-sobral no rapadura, crie se não existir, e me diga o endereço.
```

O agente vai rodar algo como `rapadura publish ./dist --site meetup-sobral --create --json`
e ler o recibo. Para ensiná-lo de uma vez, aponte para o arquivo de
habilidade: <https://agents.rapadura.net/skill.md>. No Claude Code, por
exemplo, salve o conteúdo em `.claude/skills/rapadura/SKILL.md` no projeto.

## 2. Ferramentas MCP locais (recomendado)

A própria CLI é um servidor MCP. Registre uma vez e o agente passa a ter as
ferramentas `publish_site`, `list_sites`, `rollback_site` e companhia, com
upload direto das pastas do seu disco.

**Claude Code**

```sh
claude mcp add --scope user rapadura -- rapadura mcp
```

`--scope user` deixa disponível em todos os projetos; sem ele, vale só no
projeto atual.

O `rapadura mcp` não usa o seu token de login: na primeira vez que inicia,
pede ao gateway um token de agente só dele (chamado `mcp:<hostname>`, todos
os seus apps, toda ação que um agente pode ter, 30 dias), guarda ao lado do
seu login e renova um dia antes de acabar. `rapadura agent list` mostra,
`rapadura agent revoke` ou `rapadura logout` encerra. Um `rapadura` mais
antigo que 0.17 recebe `426 client_outdated` até você atualizar.

**Cursor** (em `~/.cursor/mcp.json` ou no `.cursor/mcp.json` do projeto)

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

**Codex CLI** (em `~/.codex/config.toml`)

```toml
[mcp_servers.rapadura]
command = "rapadura"
args = ["mcp"]
```

**Claude Desktop** (em `claude_desktop_config.json`)

```json
{ "mcpServers": { "rapadura": { "command": "rapadura", "args": ["mcp"] } } }
```

**VS Code** (`.vscode/mcp.json` no projeto, ou **MCP: Add Server** para o
seu perfil)

```json
{ "servers": { "rapadura": { "type": "stdio", "command": "rapadura", "args": ["mcp"] } } }
```

**Gemini CLI** (`~/.gemini/settings.json`) e **Windsurf**
(`~/.codeium/windsurf/mcp_config.json`) usam o mesmo bloco do Cursor e do
Claude Desktop. **Qualquer outro cliente MCP**: um servidor stdio com o
comando `rapadura` e o argumento `mcp`.

Se o agente reclamar que não achou o comando, use o caminho completo
(`~/.local/bin/rapadura`).

## 3. MCP hospedado (sem instalar nada)

Para agentes que rodam fora do seu computador, o gateway oferece MCP por HTTP
em `https://agents.rapadura.net/mcp`. Você entra pelo navegador (OAuth, do
jeito que o claude.ai funciona) ou com o token que o `rapadura login` grava.

**claude.ai e Claude Desktop (conector personalizado)**

1. No claude.ai, abra **Settings → Connectors** e escolha **Add custom
   connector**.
2. Dê o nome `rapadura` e informe a URL `https://agents.rapadura.net/mcp`.
   Deixe o client id e o secret de OAuth (opções avançadas) em branco: o
   conector se registra sozinho no gateway.
3. Clique em **Add** e depois em **Connect**. Abre uma página do rapadura:
   entre com o GitHub (vale o mesmo convite da CLI) e aperte **Approve**.
4. De volta ao claude.ai, ative o conector numa conversa e peça o que
   quiser. O Claude Desktop mostra os mesmos conectores quando você está
   logado no claude.ai.

A aprovação cria um token chamado `oauth:Claude`, que aparece, e pode ser
cortado, na sua página <https://agents.rapadura.net/me> (o owner também o vê
em `rapadura admin tokens`); desconectar o conector no claude.ai também o
revoga. Ele se renova sozinho
por até 90 dias sem perguntar de novo. Cada renovação usa o refresh token
uma vez só: quando o mesmo refresh token volta depois de usado, mesmo no
mesmo instante (uma cópia dele em outras mãos), o gateway encerra essa
conexão, e você conecta de novo. O conector não ganha nada que o seu
próprio login da CLI não faça, e cada ação fica registrada no seu nome.

**Claude Code**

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
| `whoami` | quem está logado, papel, escopos, e a sua própria visão: sites, máquinas e agentes, ações recentes e recusas, pedidos |
| `list_zones` | domínios disponíveis, nomes reservados, limites |
| `list_sites`, `show_site` | seus hotsites e o estado de cada um |
| `create_site` | reserva um endereço sem publicar nada |
| `publish_site` | publica uma pasta (local) ou arquivos inline (hospedado); `create=true` cria antes |
| `list_versions`, `rollback_site` | histórico e volta de versão |
| `delete_site` | tira do ar; o agente deve confirmar com você antes |
| `restore_site` | traz de volta um site apagado |
| `request_domain`, `list_approvals` | pede ao owner um domínio próprio para um site estático e acompanha o pedido |
| `list_domains`, `remove_domain` | os domínios próprios ligados a um site estático, e desligar um na hora (sem aprovação; o agente deve confirmar com você antes) |
| `site_logs` | últimas linhas do log de acesso |
| `list_apps`, `artisan` | os apps Laravel que você pode operar (o site da comunidade é o `suite`) e um comando do `artisan` em um deles, dentro da política |

Toda escrita devolve um **recibo** lido de volta do servidor: endereço,
versão, o que mudou e avisos. Peça ao agente para te dizer o endereço e a
versão, não só "pronto".

## Prompts para testar

Depois de conectar, comece por um destes. Mais exemplos, com os comandos que
o agente vai rodar, em [Receitas: sites estáticos](receitas-estaticos.md)
e [Apps Laravel](laravel.md#prompts-para-testar).

```prompt
Quem sou eu no rapadura, e quais sites eu tenho? Mostre o endereço e a versão de cada um.
```

```prompt
O que os meus agentes fizeram no rapadura nos últimos 30 dias, algo foi recusado, e quais máquinas e agentes têm um token no meu nome?
```

```prompt
Crie um hotsite para o meetup PHP Sobral de novembro (data, local, tema e um link de inscrição), publique no rapadura como meetup-sobral-nov e me diga o endereço.
```
