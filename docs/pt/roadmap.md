# O que vem por aí

Todo membro convidado publica hotsites estáticos em `rapadura.space`, começa
pela [galeria de receitas](/docs/pt/receitas.html) e pode ligar o
[perfil público e o Explore](perfil.md). Organizadores e equipe da organização
também operam apps em contêiner e o site Laravel da comunidade (documentados
em [/docs/staff/](/docs/staff/)). Esta página registra mudanças entregues e
recursos ainda planejados. Se um agente tentar usar um recurso indisponível,
receberá `not_found`, `forbidden` ou `invalid_request`.

## Entregue na v0.25.0: lançamento para membros em `rapadura.space`

- **Modelo em três papéis (`member`, `staff`/organizador, `owner`):** membros
  convidados publicam hotsites estáticos em `*.rapadura.space` (5 sites
  guardados, 500 MB de armazenamento, 100 MB por envio, `+1` vaga bônus na
  primeira publicação e até `+3` por convites aceitos); organizadores têm cota
  de 10 projetos, apps em contêiner no runtime Kubernetes de tenants e acesso
  ao site Laravel da comunidade.
- **CLI enxuta (`rapadura`) separada do binário de operação (`rapadurad`):**
  o binário distribuído por `/install.sh` e `/dl/` contém só a CLI de membro e
  o servidor MCP local, sem código de servidor nem de administração.
- **Perfis públicos, Explore e receitas iniciais:** perfis opcionais em
  `https://<handle>.rapadura.net`, descoberta em
  [rapadura.net/explore](https://rapadura.net/explore) e 57 receitas iniciais
  na [galeria](/docs/pt/receitas.html).
- **Produção 100% em Kubernetes:** gateway, site da comunidade e runtime de
  tenants rodam no cluster Talos Kubernetes.

## Entregue antes

- **Domínio próprio para hotsites estáticos** (`rapadura domain add`, com
  aprovação do dono) e certificados HTTPS automáticos. Veja
  [Regras e limites](regras.md#nomes).
- **Página pessoal (`/me`)**: seus sites, máquinas e agentes com tokens,
  ações recentes e recusas, e pedidos abertos. Veja
  [Começando](comecando.md#a-sua-pagina).
- **MCP hospedado com OAuth 2.1**: conecte claude.ai, Claude Desktop e Claude
  Code sem colar tokens. Veja
  [Conectando seu agente](agentes.md#3-mcp-hospedado-sem-instalar-nada).
- **Apps em contêiner e site Laravel da comunidade (equipe/organizadores)**:
  apps PHP 8.4, Laravel e Node 22 no runtime Kubernetes de tenants, além do
  `rapadura artisan` dentro da política em `phpcomrapadura.org`. Equipe
  autenticada acessa os guias em [/docs/staff/](/docs/staff/).
- **Trilha WordPress removida (0.10.0)**: aposentada em favor dos hotsites
  estáticos e (para organizadores) dos apps em contêiner.

## Também no plano

Entre as melhorias planejadas estão a qualificação de mais receitas iniciais,
formulários de contato e salas de trivia opcionais (hoje Experimentais e
desligados por padrão) e — para a trilha de apps da equipe — domínios
próprios, um servidor de banco e prévias por versão. Mande ideias e pedidos
para o administrador.
