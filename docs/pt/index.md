# rapadura: hotsites para a comunidade

O **rapadura** publica hotsites estáticos em endereços como
`https://meetup-sobral.rapadura.net` ou `https://php-sobral-2026.phpcomrapadura.org`,
e cuida deles depois: versões, volta de versão, logs. Também cria sites
WordPress na rede de rapadura.net e opera o site Laravel da comunidade,
phpcomrapadura.org. Foi feito para você usar direto no terminal **ou pelo
seu agente de IA** (Claude Code, Cursor, Codex, Claude Desktop, claude.ai).

Prefere ver antes? Este filme de três minutos mostra o que você pode pedir ao
seu agente no rapadura.

<figure class="film" id="filme" style="margin:1.5rem 0">
<video controls preload="metadata" playsinline width="1920" height="1080" poster="../media/rapadura-pt.jpg" aria-label="rapadura: É só pedir." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:var(--radius);background:#000">
<source src="../media/rapadura-pt.mp4" type="video/mp4">
<track kind="captions" src="../media/rapadura-pt.vtt" srclang="pt-BR" label="Português">
<a href="../media/rapadura-pt.mp4">Baixe o filme (MP4, 30 MB, 3 min)</a>
</video>
</figure>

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
- **WordPress quando você quer um editor**, com `wp-cli` e API REST para o
  seu agente, e **`artisan`** no site da comunidade, sem SSH.
- **Sem servidor para cuidar.** Você não acessa máquina nenhuma, só a CLI.
- **Seguro por padrão.** Login pelo GitHub, token por máquina (revogável), e o
  seu agente só enxerga os seus sites.
- **Feito para agentes.** Toda saída tem `--json`, os erros têm códigos
  estáveis, e as mesmas operações existem como ferramentas MCP.

## Para onde ir

- [Começando](comecando.md): instalar, entrar, publicar, atualizar, voltar versão.
- [Conectando seu agente](agentes.md): Claude Code, Cursor, Codex e MCP hospedado.
- [Receitas: sites estáticos](receitas-estaticos.md): HTML puro, Astro e outros geradores, redirecionamentos, GitHub Actions.
- [Sites WordPress](wordpress.md): subsites no multisite de rapadura.net, API REST e wp-cli pelo agente.
- [Receitas: WordPress](receitas-wordpress.md): conteúdo, menu, rodapé, imagens e co-organizador, passo a passo.
- [Apps Laravel](laravel.md): artisan no site da comunidade (phpcomrapadura.org) sem SSH.
- [Regras e limites](regras.md): o que pode ir no site, nomes, tamanhos, segurança.
- [Problemas comuns](problemas.md): o que fazer quando algo dá errado.
- [O que vem por aí](roadmap.md): o que chegou há pouco e o que ainda falta.
- [Referência da CLI](../cli/rapadura.md) (em inglês) e [códigos de erro](../errors.md).
