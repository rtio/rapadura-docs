# Serviços das receitas: configuração e operação

Última atualização: 2026-11-04

Duas receitas precisam de mais do que páginas estáticas: o **formulário de contato** (a mensagem de um visitante
chega à caixa de entrada de quem é dono do site) e o **trivia** (uma sala hospedada em que os jogadores entram
pelo celular). Ambas são **Experimentais**. Vêm desligadas, nada aqui é uma promessa de produto Suportado, e cada
limite abaixo é uma proposta até que quem opera tenha medido na máquina em que roda.

Esta página é para quem opera o gateway e para quem é dono do site. Agentes recebem a mesma informação das duas rotas de prontidão, `GET /v1/recipe-readiness` e
`GET /v1/recipe-sites/{host}/readiness` (um comando `rapadura recipe readiness` chega com o pacote do cliente).

## Ligar (quem opera)

Os dois interruptores ficam em `/etc/rapadura/gateway.env` e são lidos na partida. Qualquer palavra que não seja
`on`/`off` (ou `1`/`0`) impede o gateway de subir, com uma mensagem que cita a configuração.

| Configuração | Significado |
|---|---|
| `RAPADURA_RECIPES_FORMS=on` | Formulários de contato. Exige as três coisas abaixo, ou o gateway se recusa a subir. |
| `RAPADURA_RECIPES_TRIVIA=on` | Salas de trivia. Não exige mais nada. |
| `RAPADURA_APPS_ENV_KEY` | A chave de selagem (64 dígitos hexadecimais, `openssl rand -hex 32`). A mensagem do visitante e o endereço do destinatário são selados com ela. É a mesma chave, e a mesma rotação, do ambiente dos apps. |
| `RAPADURA_SMTP_HOST`, `_USER`, `_PASSWORD`, `_FROM` | O transporte de e-mail, as mesmas configurações das notificações do dono. `_FROM` é o único remetente fixo e, se vazio, usa `_USER`. |
| `RAPADURA_RECIPES_SMTP_TLS` | `starttls` (padrão) ou `implicit`. Não existe modo sem criptografia nem retorno a ele; o certificado do servidor é sempre verificado. |
| `RAPADURA_PUBLIC_URL` | Precisa ser uma origem `https` com os formulários ligados: o link de confirmação do e-mail é feito a partir dela. |

Nenhuma configuração das receitas é segredo de linha de comando: a senha SMTP vem do ambiente, como nas
notificações, nunca é impressa, registrada nem posta em erro, e as únicas flags novas são os dois interruptores e
o modo de TLS.

Com um interruptor **desligado**, o serviço pausa só o que é novo: nenhum formulário, sala, entrada, envio,
e-mail de verificação ou entrega novos. Tudo que já foi aceito continua legível pelo dono, apagável e sujeito à
retenção (30 dias para mensagens, 7 dias depois do fim de uma sala). As tabelas existem de qualquer jeito, e a
recuperação e a limpeza rodam em toda partida, então uma cópia restaurada é limpa antes de qualquer resposta. Um
gateway que guarda dados selados de formulário e não tem a chave se recusa a subir, mesmo com o interruptor
desligado.

## O que o dono do site faz

Um agente pode criar e configurar um formulário, mas só uma pessoa diz para onde as mensagens vão.

1. O agente cria o formulário com `POST /v1/recipe-sites/{host}/forms` (o comando de CLI, `rapadura recipe form create`, chega com o pacote do cliente; até lá use a API). A
   resposta traz `destination.status: "unverified"` e `accepting: false`.
2. A pessoa abre `/apps/{host}/forms/{form_id}` no navegador, entrando com o GitHub. A página mostra o estado e uma
   caixa: o endereço que deve receber as mensagens.
3. A pessoa envia. O Rapadura enfileira um e-mail de confirmação; um trabalhador o envia; o link leva a uma
   página que pede mais um clique (para que um antivírus que abre o link não confirme nada). Só então o formulário
   passa a aceitar mensagens.
4. A mesma página lista as mensagens por referência e estado de entrega, nunca o texto. Depois que o provedor de
   e-mail *aceita* uma mensagem, a pessoa pode apertar "Recebi". É uma declaração dela e fica registrada como tal;
   aceitação pelo provedor não é entrega.

O endereço nunca aparece em resposta de API, argumento, registro ou na página depois de digitado. Trocá-lo
desliga o formulário até o novo endereço ser confirmado, e as mensagens já recebidas continuam presas ao endereço
que estava confirmado quando chegaram.

O trivia não tem etapa humana: `POST /v1/recipe-sites/{host}/rooms` cria a sala (uma por site, cinco por gateway),
e o console de quem apresenta é `/recipes/host/sites/{host}/rooms/{room_id}` no navegador com sessão. O projetor é
a página `/display` da mesma sessão; não existe endereço público de resultados nem de projetor.

## Permissões

Três ações explícitas, nunca concedidas por padrão, nunca por `*`, sempre para um host exato:
`recipe.form.manage` (criar, configurar, apagar formulário), `recipe.form.read` (ler, exportar, apagar mensagens,
repetir ou cancelar uma entrega) e `recipe.room.manage` (criar, ler, comandar, apagar sala). Uma pessoa no
navegador é dona do próprio site e não precisa de nenhuma. O papel de dono da plataforma não abre nenhuma delas:
os dados são só de quem é dono do site. Para dar isso a um agente, a pessoa gera um token com a ação e o host:
`rapadura agent create --apps bio.exemplo.org --actions recipe.form.manage`.

Uma mudança que um agente pede também pode esperar por uma decisão: ele registra o pedido com `POST
/v1/approvals` (`action: "recipe.form.configure"` etc.) e o dono aprova. Quando roda, roda como o agente que
pediu, e tudo é verificado de novo naquele momento: o token, a pessoa, a concessão, o site e seu dono atual. Um
pedido cujo mundo mudou não faz nada.

## Operações

Toda mudança é uma operação: `recipe.form.configure`, `recipe.form.delete`, `recipe.submission.delete`, `.retry` e
`.cancel`, `recipe.room.create`, `recipe.room.delete`. Envie um `Idempotency-Key` (ou `request_key` no corpo) e uma
repetição devolve a resposta da primeira operação; a mesma chave com outro corpo é `409 request_key_conflict`. Ler
uma operação exige a concessão separada `operation.read`; as ações das receitas nunca a implicam. Os comandos de
quem apresenta numa sala em andamento têm identidade própria (sessão, id do pedido, versão) e não são operações.

Um pedido que demora demais responde `503` e **pode ter sido concluído**: pergunte de novo com a mesma chave antes
de fazer qualquer outra coisa.

## Chaves, backups e restaurações

* Os valores selados (mensagens, endereços, tokens de confirmação) são selados de novo por `rapadura admin
  env-reseal`, junto com o resto, e aparecem em `rapadura admin env-keys inventory`.
* Apagar uma mensagem deixa uma lápide com chave e sem conteúdo por 30 dias, para que uma repetição seja recusada
  em vez de aceita de novo. Os contadores contra abuso e o resumo do destinatário verificado também usam chave.
  Eles **não podem ser selados de novo**. Uma chave que fez algum deles fica até que expirem: `env-keys retire`
  conta os vivos por chave e se recusa, citando-os, e libera quando acabaram. Não é um prazo contado da rotação.
* O manifesto do backup lista essas chaves também, então um backup retido mantém as suas chaves. Restaurar uma cópia
  roda a limpeza antes de servir: uma mensagem com mais de 30 dias já não existe quando o gateway responde ao
  primeiro pedido.
* Os conjuntos de perguntas do trivia carregam as respostas e ficam como linhas privadas no arquivo SQLite do
  gateway. A aplicação não os criptografa: trate o arquivo e seus backups como privados.
* Apagar um site cancela o e-mail ainda não enviado e apaga as salas e seus tokens de convidado na hora. Restaurar o
  site não traz nada disso de volta. Eliminar (purge) um site remove toda linha que cita o site.

## Limites, num lugar só

128 pedidos simultâneos das receitas e prazo de 10 segundos por pedido, por processo do gateway; dois envios de
e-mail por vez, 15 segundos cada; dez mensagens aceitas por cliente a cada dez minutos e 200 por site por dia; 50
jogadores por sala, cinco salas ativas. São propostas. Uma exportação privada é transmitida sob o mesmo prazo e
falha de modo visível (um download quebrado, nunca um documento mais curto que ainda é válido) se não terminar.
