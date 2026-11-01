# O que vem por aí

Esta página existe para você não procurar o que ainda não está pronto. Hoje o
rapadura tem **três trilhas: hotsites estáticos, apps e artisan no site da
comunidade** (veja [Apps](apps.md) e [Apps Laravel](laravel.md)). Tudo que está nas outras páginas funciona
agora. O que está aqui **ainda não existe**; se o seu agente tentar, vai
receber `not_found` ou `invalid_request`.

## Removida na 0.10.0: a trilha WordPress

O rapadura não cria mais sites WordPress. A trilha no multisite de
rapadura.net só teve conteúdo de exemplo, e ninguém da equipe criou um site
lá, então ela foi aposentada em vez de carregada adiante. Foram embora com
ela: `rapadura wp` (`create`, `blueprints`, `credentials`, `password` e
`rapadura wp <site> -- …`), `rapadura admin wp-account` e
`rapadura admin wp-plugins`, e as ferramentas MCP `list_blueprints`,
`create_wp_site`, `wp_cli`, `wp_credentials` e `wp_reset_password`
(veja o [inventário atual de ferramentas (EN)](../agents.md)). Um projeto que precisa de PHP ou banco não é um hotsite;
desde a 0.13.0 ele pode ser um app (abaixo), e o site da comunidade continua com a trilha dele.

## Entregue: artisan no site da comunidade

O site do PHP Com Rapadura roda em Laravel, e o `rapadura artisan` opera ele
sem SSH: inspeção, caches e modo de manutenção, dentro de uma política e com
acesso por app liberado pelo owner. Veja [Apps Laravel](laravel.md). O
deploy continua passando pelo repositório do app. Desde a 0.13.1 o
`db:show` é recusado: ele mostrava a URL de conexão do banco como está.

## Entregue: apps em contêiner (0.13.0) e os segredos deles (0.14.0)

Desde a 0.13.0 a equipe roda código próprio, um app Laravel, PHP puro ou
Node, num contêiner só dele na VM de tenants, publicado e revertido como
um hotsite (`rapadura app create`, depois `rapadura publish`). Desde a
0.14.0 um app tem dois tipos de ambiente: variáveis (`rapadura app env`) e
segredos (`rapadura app secret`). Você define um segredo no navegador ou
num prompt da CLI; ele nunca é mostrado de volta, nunca vai para o build e
nunca passa pelo seu agente. Veja [Apps](apps.md).

## Entregue: aprovações e domínio próprio para sites estáticos

Operações que só o owner pode liberar ficam pendentes até ele aprovar na
página `/approvals` ou com `rapadura approvals approve`. A primeira delas
está no ar: `rapadura domain add` mapeia um domínio seu para um hotsite
**estático**. Veja [Administração](admin.md#aprovacoes) e
[Regras e limites](regras.md#nomes).

Desde a 0.7.0 uma entrada com GitHub sem convite abre um **pedido de
acesso** na mesma página, e o owner é avisado de todo pedido novo no
Telegram e por e-mail. Veja [Administração](admin.md).

Desde a 0.8.0 a mesma página termina com **estatísticas de uso** e insights,
também disponíveis como `rapadura admin stats`; veja [Administração](admin.md).

Desde a 0.9.0 todo mundo tem uma **página pessoal**, `/me`: os seus sites,
as máquinas e agentes com um token no seu nome, o que os seus agentes
fizeram e o que a política recusou, e os seus pedidos; veja
[Começando](comecando.md#a-sua-pagina).

## Entregue: conectores do claude.ai

O MCP hospedado faz login por OAuth, então claude.ai, Claude Desktop e Claude
Code conectam sem token para colar. Veja
[Conectando seu agente](agentes.md#3-mcp-hospedado-sem-instalar-nada).

## Também no plano

Ainda não existe para apps, e pode vir depois: domínio próprio, um
servidor de banco (um MariaDB ao lado, decisão do dono) e prévia por
versão; veja [Apps](apps.md). Mande outras ideias e pedidos para o
administrador; a ordem segue o que a equipe mais precisar.
