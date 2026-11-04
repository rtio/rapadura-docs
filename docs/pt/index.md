# rapadura: hotsites para a comunidade

O **rapadura** publica hotsites estáticos em endereços como
`https://meetup-sobral.rapadura.net` ou `https://php-sobral-2026.phpcomrapadura.org`,
e cuida deles depois: versões, volta de versão, logs. Também opera o site
Laravel da comunidade, phpcomrapadura.org. Foi feito para você usar direto no terminal **ou pelo
seu agente de IA** (Claude Code, Cursor, Codex, Claude Desktop, claude.ai).

Prefere ver antes? Este filme de três minutos mostra o que você pode pedir ao
seu agente no rapadura.

<figure class="film" id="filme" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-pt-2.jpg" aria-label="rapadura: É só pedir." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--radius);background:#000">
<source src="../media/rapadura-pt-2.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-pt-2.vtt" srclang="pt-BR" label="Português">
<a href="../media/rapadura-pt-2.mp4">Baixe o filme (MP4, 28 MB, 3 min)</a>
</video>
</figure>

**Quero…**

- [Conectar um agente](agentes.md) com uma credencial própria.
- [Entender donos e permissões](agentes.md#dono-e-permissoes).
- [Publicar um site](comecando.md#4-publique) e [acompanhar a operação (EN)](../en/operations.md#following-a-change).
- [Revisar uma mudança do agente](apps.md#seus-agentes-e-seus-segredos) antes de decidir como pessoa.
- [Gerenciar a configuração do app](apps.md#variaveis-e-segredos).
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

   Em segundos o site está em `https://meetup-sobral.rapadura.net`.

Quer que o seu agente faça isso por você? Veja [Conectando seu agente](agentes.md).

## O que você ganha

- **Endereço próprio e HTTPS automático** em `rapadura.net` ou `phpcomrapadura.org`.
- **Versões imutáveis.** Cada publicação vira uma versão com endereço
  próprio; voltar é um comando, e trazer de volta um site apagado também.
- **O domínio do seu evento**, como `www.meuevento.com.br`, ligado a um
  hotsite depois da aprovação do owner.
- **Seu próprio app** (Laravel, PHP ou Node) num contêiner só dele, com
  segredos que o seu agente nunca vê.
- **`artisan` no site da comunidade**, pelo seu agente, sem SSH.
- **Sem servidor para cuidar.** Você não acessa máquina nenhuma, só a CLI.
- **Seguro por padrão.** Login pelo GitHub, token por máquina (revogável), e o
  seu agente só enxerga os seus sites.
- **Feito para agentes.** Toda saída tem `--json`, os erros têm códigos
  estáveis, e as mesmas operações existem como ferramentas MCP.

## Para onde ir

- [Começando](comecando.md): instalar, entrar, publicar, atualizar, voltar versão.
- [Conectando seu agente](agentes.md): Claude Code, Cursor, Codex e MCP hospedado.
- [Receitas: sites estáticos](receitas-estaticos.md): HTML puro, Astro e outros geradores, redirecionamentos, GitHub Actions.
- Galeria de receitas: um build da documentação feito com `rapadura docs build --recipes recipes` acrescenta ao menu um catálogo pesquisável de receitas (`receitas.html`, com o índice bruto em `recipes/index.json`). Uma receita é um ponto de partida, não uma promessa: a maturidade e os limites estão no cartão dela.
- [Apps Laravel](laravel.md): artisan no site da comunidade (phpcomrapadura.org) sem SSH.
- [Apps](apps.md): seu próprio app PHP, Laravel ou Node num contêiner só dele, publicado como um hotsite.
- [Regras e limites](regras.md): o que pode ir no site, nomes, tamanhos, segurança.
- [Problemas comuns](problemas.md): o que fazer quando algo dá errado.
- [O que vem por aí](roadmap.md): o que chegou há pouco e o que ainda falta.
- [Referência da CLI](../cli/rapadura.md) (em inglês) e [códigos de erro](../errors.md).
