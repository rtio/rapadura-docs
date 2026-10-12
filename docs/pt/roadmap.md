# O que vem por aí

Esta página existe para você não procurar o que ainda não está pronto. Hoje o
rapadura tem **uma trilha: hotsites estáticos**. Tudo que está nas outras
páginas funciona agora. O que está aqui **ainda não existe**; se o seu agente
tentar, vai receber `not_found` ou `invalid_request`.

## Trilha WordPress no multisite de rapadura.net

O rapadura.net é um WordPress multisite. A próxima etapa é criar hotsites
**dentro dele**, para quem prefere editar conteúdo no WordPress em vez de
gerar HTML:

- `rapadura wp create <nome> --blueprint evento` cria um subsite
  `nome.rapadura.net` a partir de um modelo (evento, meetup, curso, em
  branco), já com páginas e menu.
- O recibo traz uma **senha de aplicativo** do WordPress só para aquele
  subsite, para o agente usar a API REST (páginas, mídia, menus).
- Trocar tema e ativar plugins fica restrito a uma lista aprovada pelo
  administrador, que o próprio multisite impõe.
- Mapear um domínio próprio para o subsite, com aprovação do administrador.

## wp-cli pelo agente

O `wp-cli` continua sendo a ferramenta mais prática para mexer num WordPress,
então ele vai funcionar **através da CLI**, preso ao seu subsite e ao seu
usuário:

```sh
rapadura wp <nome> -- post create --post_title "Programação" --post_status publish
rapadura wp <nome> -- menu item add-post principal 42
rapadura wp <nome> -- option update blogdescription "Meetup de Sobral"
```

O gateway fixa `--url` e `--user`, executa sem shell, com limite de tempo e
memória, e permite por lista: `post`, `page`, `term`, `menu`, `media`,
`option`, `comment`, `widget`, `transient`, `cron`, `rewrite flush`,
`cache flush`, `search-replace` nas tabelas do site, `export`, `import`,
`user` restrito aos membros do site. O que não está na lista é recusado com
explicação, em especial `eval`, `eval-file`, `shell`, `db`, `config`, `core`,
instalação e remoção de plugin/tema, `site`, `network`, `super-admin`, e
flags globais que carregam código ou trocam identidade. Comandos
desconhecidos ficam bloqueados até o administrador liberar.

## Também no plano

- **Aprovações.** Operações sensíveis (apagar o site de outra pessoa, mapear
  domínio, subir cota) pausam até o administrador aprovar numa página
  própria. Publicação do dia a dia nunca pede aprovação.
- **URL imutável por versão** (`nome--v3.rapadura.net`), quando os
  certificados curinga estiverem no ar.
- **Restaurar** um site apagado pela própria CLI.
- **`_redirects`** para redirecionamentos simples em sites estáticos.
- **Conectores do claude.ai** (login OAuth) para quem não quer instalar nada.

A ordem pode mudar conforme o que a equipe mais precisar. Peça.
