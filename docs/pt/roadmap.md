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
