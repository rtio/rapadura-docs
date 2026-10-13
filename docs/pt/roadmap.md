# O que vem por aí

Esta página existe para você não procurar o que ainda não está pronto. Hoje o
rapadura tem **duas trilhas: hotsites estáticos e sites WordPress**
(veja [Sites WordPress](wordpress.md)). Tudo que está nas outras
páginas funciona agora. O que está aqui **ainda não existe**; se o seu agente
tentar, vai receber `not_found` ou `invalid_request`.

## Entregue: trilha WordPress e wp-cli

Criação de subsites a partir de modelos, senha de aplicativo para a API
REST, `wp-cli` pelo agente com lista de permissões: está no ar. A
documentação está em [Sites WordPress](wordpress.md). O que ainda falta
dessa trilha: domínio próprio para subsites (com aprovação), lista de
plugins por site e restauração pela CLI.

## Entregue: aprovações e domínio próprio para sites estáticos

Operações que só o owner pode liberar ficam pendentes até ele aprovar na
página `/approvals` ou com `rapadura approvals approve`. A primeira delas
está no ar: `rapadura domain add` mapeia um domínio seu para um hotsite
**estático**. Veja [Administração](admin.md#aprovacoes) e
[Regras e limites](regras.md#nomes). Domínio próprio para subsites
WordPress continua no plano.

## Também no plano

- **URL imutável por versão** (`nome--v3.rapadura.net`), quando os
  certificados curinga estiverem no ar.
- **Restaurar** um site apagado pela própria CLI.
- **Conectores do claude.ai** (login OAuth) para quem não quer instalar nada.

A ordem pode mudar conforme o que a equipe mais precisar. Peça.
