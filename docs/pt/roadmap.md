# O que vem por aí

Esta página existe para você não procurar o que ainda não está pronto. Hoje o
rapadura tem **três trilhas: hotsites estáticos, sites WordPress e apps
Laravel** (veja [Sites WordPress](wordpress.md) e [Apps Laravel](laravel.md)). Tudo que está nas outras
páginas funciona agora. O que está aqui **ainda não existe**; se o seu agente
tentar, vai receber `not_found` ou `invalid_request`.

## Entregue: trilha WordPress e wp-cli

Criação de subsites a partir de modelos, senha de aplicativo para a API
REST, `wp-cli` pelo agente com lista de permissões: está no ar. A
documentação está em [Sites WordPress](wordpress.md). O que ainda falta
dessa trilha: domínio próprio para subsites (com aprovação).

## Entregue: artisan no site da comunidade

O site do PHP Com Rapadura roda em Laravel, e o `rapadura artisan` opera ele
sem SSH: inspeção, caches e modo de manutenção, dentro de uma política e com
acesso por app liberado pelo owner. Veja [Apps Laravel](laravel.md). O
deploy continua passando pelo repositório do app.

## Entregue: aprovações e domínio próprio para sites estáticos

Operações que só o owner pode liberar ficam pendentes até ele aprovar na
página `/approvals` ou com `rapadura approvals approve`. A primeira delas
está no ar: `rapadura domain add` mapeia um domínio seu para um hotsite
**estático**. Veja [Administração](admin.md#aprovacoes) e
[Regras e limites](regras.md#nomes). Domínio próprio para subsites
WordPress continua no plano.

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

A lista está vazia por enquanto. Mande ideias e pedidos para o
administrador; a ordem segue o que a equipe mais precisar.
