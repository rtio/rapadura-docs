# rapadura: hotsites para a comunidade

O **rapadura** é a rede de hospedagem da comunidade tech. Todo membro
convidado publica hotsites estáticos em endereços como
`https://meetup-sobral.rapadura.space`, começa de uma receita pronta, mostra
o que faz num [perfil público](perfil.md) em `https://<handle>.rapadura.net` e
inscreve projetos no [Explore](https://rapadura.net/explore). O rapadura
cuida das versões, da volta de versão e dos logs. Foi feito para você usar
direto no terminal **ou pelo seu agente de IA** (Claude Code, Cursor, Codex,
Claude Desktop, claude.ai).

Prefere ver antes? Este filme de três minutos mostra o que você pode pedir ao
seu agente no rapadura.

<figure class="film" id="filme" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-pt-2.jpg" aria-label="rapadura: É só pedir." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--rp-radius-card);background:#000">
<source src="../media/rapadura-pt-2.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-pt-2.vtt" srclang="pt-BR" label="Português">
<a href="../media/rapadura-pt-2.mp4">Baixe o filme (MP4, 28 MB, 3 min)</a>
</video>
</figure>

**Quero…**

- [Conectar um agente](agentes.md) com uma credencial própria.
- [Entender donos e permissões](agentes.md#dono-e-permissoes).
- [Publicar um site](comecando.md#4-publique) e [acompanhar a operação (EN)](../en/operations.md#following-a-change).
- [Começar de uma receita](/docs/pt/receitas.html): a galeria de receitas iniciais.
- [Ligar o meu perfil público e listar projetos no Explore](perfil.md).
- [Resolver uma recusa ou um resultado incerto](problemas.md).
- [Ver o plano exato de uma mudança (EN)](../en/plans.md) ou usar os [exemplos de API (EN)](../en/api-examples.md).

Os guias de tarefas incluem exemplos com o botão **Copiar prompt**. Você
pode copiar sem abrir o texto. Em tarefas exclusivas de pessoas, o agente
inspeciona e explica; a decisão ou a entrada de um segredo continua com você.

## Em três passos

1. **Instale a CLI**

   ```sh
   curl -fsSL https://agents.rapadura.net/install.sh | sh
   ```

2. **Entre com o GitHub** (precisa de convite do administrador)

   ```sh
   rapadura login
   ```

3. **Publique uma pasta com `index.html`**

   ```sh
   rapadura publish ./meu-site --site meetup-sobral --create --title "Meetup Sobral"
   ```

   Em segundos o site está em `https://meetup-sobral.rapadura.space`.

Quer que o seu agente faça isso por você? Veja [Conectando seu agente](agentes.md).

## O que você ganha

- **Endereço próprio e HTTPS automático** em `rapadura.space`.
- **Versões imutáveis.** Cada publicação vira uma versão com endereço
  próprio; voltar é um comando, e trazer de volta um site apagado também.
- **O domínio do seu evento**, como `www.meuevento.com.br`, ligado a um
  hotsite depois da aprovação do owner.
- **Receitas iniciais**: uma [galeria](/docs/pt/receitas.html) pesquisável
  de pontos de partida (57 no lançamento), cada uma com maturidade, limites
  e um prompt para copiar.
- **Perfil público e Explore**, os dois opcionais: o seu perfil em
  `<handle>.rapadura.net` lista os projetos que você escolher, e
  [rapadura.net/explore](https://rapadura.net/explore) lista os que você
  inscrever ([como](perfil.md)).
- **Sem servidor para cuidar.** Você não acessa máquina nenhuma, só a CLI.
- **Seguro por padrão.** Login pelo GitHub, token por máquina (revogável), e o
  seu agente só enxerga os seus sites.
- **Feito para agentes.** Toda saída tem `--json`, os erros têm códigos
  estáveis, e as mesmas operações existem como ferramentas MCP.

## Para onde ir

- [Começando](comecando.md): instalar, entrar, publicar, atualizar, voltar versão.
- [Conectando seu agente](agentes.md): Claude Code, Cursor, Codex e MCP hospedado.
- [Receitas: sites estáticos](receitas-estaticos.md): HTML puro, Astro e outros geradores, redirecionamentos, GitHub Actions.
- [Galeria de receitas](/docs/pt/receitas.html): o catálogo pesquisável das receitas iniciais, com o índice bruto em [recipes/index.json](/docs/recipes/index.json). Uma receita é um ponto de partida, não uma promessa: a maturidade e os limites estão no cartão dela.
- [Perfil público e Explore](perfil.md): a sua página em `<handle>.rapadura.net` e a vitrine da comunidade em [rapadura.net/explore](https://rapadura.net/explore).

Para organizadores (a equipe da organização, não todo membro):

- [Apps](apps.md): um app PHP, Laravel ou Node num contêiner só dele, publicado como um hotsite. Também: [revisar uma mudança do agente](apps.md#seus-agentes-e-seus-segredos) e [gerenciar a configuração do app](apps.md#variaveis-e-segredos).
- [Site Laravel da comunidade](laravel.md): artisan no site da comunidade (phpcomrapadura.org) sem SSH.

Para todos:
- [Regras e limites](regras.md): o que pode ir no site, nomes, tamanhos, segurança.
- [Problemas comuns](problemas.md): o que fazer quando algo dá errado.
- [O que vem por aí](roadmap.md): o que chegou há pouco e o que ainda falta.
- [Referência da CLI](../cli/rapadura.md) (em inglês) e [códigos de erro](../errors.md).
