# Serviços das receitas: configuração e operação

Última atualização: 2026-11-04

Duas receitas precisam de mais do que páginas estáticas: o **formulário de contato** (a mensagem de um visitante
chega à caixa de entrada de quem é dono do site) e o **trivia** (uma sala hospedada em que os jogadores entram
pelo celular). Ambas são **Experimentais**. Vêm desligadas, nada aqui é uma promessa de produto Suportado, e cada
limite abaixo é uma proposta até que quem opera tenha medido na máquina em que roda.

Esta página é para quem opera o gateway e para quem é dono do site. Agentes recebem a mesma informação das duas rotas de prontidão, `GET /v1/recipe-readiness` e
`GET /v1/recipe-sites/{host}/readiness` (`rapadura recipe readiness` as lê; veja Comandos abaixo).

## Ligar (quem opera)

Os dois interruptores ficam no ambiente do gateway (Secret `gateway-env-*` em
`rapadura-web`, documentado em `deploy/gateway.env.example`) e são lidos na
partida. Qualquer palavra que não seja `on`/`off` (ou `1`/`0`) impede o
gateway de subir, com uma mensagem que cita a configuração.

| Configuração | Significado |
|---|---|
| `RAPADURA_RECIPES_FORMS=on` | Formulários de contato. Exige as três coisas abaixo, ou o gateway se recusa a subir. |
| `RAPADURA_RECIPES_TRIVIA=on` | Salas de trivia. Não exige mais nada. |
| `RAPADURA_APPS_ENV_KEY` | A chave de selagem (64 dígitos hexadecimais, `openssl rand -hex 32`). A mensagem do visitante e o endereço do destinatário são selados com ela. É a mesma chave, e a mesma rotação, do ambiente dos apps. |
| `RAPADURA_SMTP_HOST`, `_USER`, `_PASSWORD`, `_FROM` | O transporte de e-mail, as mesmas configurações das notificações do dono. `_FROM` é o único remetente fixo e, se vazio, usa `_USER`. |
| `RAPADURA_RECIPES_SMTP_TLS` | `starttls` (padrão) ou `implicit`. Não existe modo sem criptografia nem retorno a ele; o certificado do servidor é sempre verificado. |
| `RAPADURA_PUBLIC_URL` | Precisa ser uma origem `https` com os formulários ligados: o link de confirmação do e-mail é feito a partir dela. |
| `RAPADURA_RECIPES_MAX_IN_FLIGHT_PER_ADDRESS` | Quantos pedidos das receitas um endereço pode ter em andamento ao mesmo tempo: um número inteiro de 1 a 128, padrão 16. Qualquer outro valor impede o gateway de subir. Veja "Limites, num lugar só". |

Nenhuma configuração das receitas é segredo de linha de comando: a senha SMTP vem do ambiente, como nas
notificações, nunca é impressa, registrada nem posta em erro, e as únicas flags novas são os dois interruptores,
o modo de TLS e o limite por endereço.

Com o interruptor de formulários **desligado**, o serviço interrompe novos formulários, envios, e-mails de
verificação e entregas. Com o interruptor de trivia **desligado**, interrompe novas salas e entradas. Tudo que
já foi aceito continua legível pelo dono, apagável e sujeito à
retenção (30 dias para mensagens, 7 dias depois do fim de uma sala). As tabelas existem de qualquer jeito, e a
recuperação e a limpeza rodam em toda partida, então uma cópia restaurada é limpa antes de qualquer resposta. Um
gateway que guarda dados selados de formulário e não tem a chave se recusa a subir, mesmo com o interruptor
desligado.

## O que o dono do site faz

Um agente pode criar e configurar um formulário, mas só uma pessoa diz para onde as mensagens vão.

1. O agente cria o formulário com `POST /v1/recipe-sites/{host}/forms` (`rapadura recipe form create HOST --origin ORIGEM`; a rota é `POST /v1/recipe-sites/{host}/forms`). A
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

## Comandos

`rapadura recipe` tem três grupos. Os hosts são hosts completos, usados como digitados (um nome curto não é
completado com uma zona). `--json` imprime a forma de máquina; `--request-key CHAVE` é a chave de todas as
tentativas de uma mesma mudança.

| Comando | O que faz |
|---|---|
| `recipe readiness ID [--site HOST]` | Maturidade e estado deste pedido, separados, com a observação do gateway para cada capacidade. Exige `site.read`. |
| `recipe readiness ID --check-local-pdf [--pdf-helper CAMINHO]` | Também mede `export:local-pdf` nesta máquina, só quando você pede (veja abaixo). |
| `recipe form create HOST --origin ORIGEM [--enabled]` | Cria um formulário. Mostra o destinatário não verificado, o endereço público e o link de configuração. Não existe opção de destinatário. |
| `recipe form configure HOST FORM [--origin O] [--enabled=true\|false]` | Muda a origem ou liga/desliga o formulário; o que você omite não muda. |
| `recipe form status HOST FORM` | Metadados, contagens de entrega e diagnósticos por referência. Sem texto de mensagem e sem estado "aceitando" que o gateway não tenha informado. |
| `recipe form setup HOST FORM` | Mostra `/apps/HOST/forms/FORM`. Uma pessoa abre com a sessão aberta; ali se define o destinatário e, depois, se aperta "Recebi". Um token não faz nenhuma das duas coisas. |
| `recipe form submissions HOST FORM [--cursor C] [--limit N]` | Uma página de mensagens guardadas; a lista para pessoas mostra referências e estado de entrega e imprime o próximo cursor (também em `--json`). |
| `recipe form view HOST FORM REFERÊNCIA` | Lê uma mensagem, conteúdo incluído: um ato explícito. |
| `recipe form export HOST FORM --output CAMINHO [--force]` | Grava a exportação privada (JSON) num arquivo 0600. É escrita ao lado de CAMINHO e só colocada no lugar quando o documento chegou inteiro; conexão interrompida ou erro de disco deixam o que havia em CAMINHO. Arquivo existente exige `--force`; link simbólico é recusado. |
| `recipe form delete HOST FORM --yes`, `delete-submission HOST FORM REFERÊNCIA --yes` | Apaga; exige `--yes`. |
| `recipe form retry HOST FORM REFERÊNCIA`, `cancel HOST FORM REFERÊNCIA` | Enfileira outra tentativa de entrega; cancela uma pendente (a mensagem fica). |
| `recipe room create HOST --file CAMINHO\|-` | Cria uma sala a partir de um JSON de perguntas, arquivo ou entrada padrão (até 256 KiB; campos desconhecidos são recusados). |
| `recipe room status HOST SALA [--display]`, `results HOST SALA` | A visão privada de quem apresenta e as pontuações, dizendo se a sala terminou. Nada é compartilhado em público. |
| `recipe room command HOST SALA COMANDO --session ID --version N` | Um comando de quem apresenta (`start`, `pause`, `resume`, `advance`, `annul --question`, `remove --participant`, `end`, `restart --confirmed`). A chave do pedido é o id do pedido. Um comando recusado por versão antiga não é atualizado e reenviado; leia a sala e decida. |
| `recipe room delete HOST SALA --yes` | Apaga a sala e seus resultados. |

Uma mudança imprime um **recibo**: o id da operação do cabeçalho `Rapadura-Operation`, estado `accepted`. Isso não é
conclusão, e o comando não lê a operação: `rapadura ops show ID` exige `operation.read`, que nenhuma ação de receita
implica. Depois de um tempo esgotado a mudança pode ter sido feita; o erro mostra a chave, e rodar o mesmo comando
com `--request-key CHAVE` devolve a primeira operação em vez de fazer uma segunda mudança. `retry` diz que a
entrega foi *enfileirada*; `provider accepted` em `status` significa que o provedor de e-mail pegou a mensagem, e
só o "Recebi" da pessoa no navegador registra que ela chegou à caixa de entrada.

**Verificação local de PDF.** O gateway não sabe se esta máquina imprime PDF, então uma receita que exige
`export:local-pdf` a mostra como `unknown` (`client_check_required`). `--check-local-pdf` executa o auxiliar que
você indicar (padrão `testing/recipes/export/pdf.mjs` a partir do diretório atual; nunca é baixado) com Node, o
Playwright fixado, um Chromium que realmente abre e as ferramentas do Poppler. Só substitui essa observação, e só
quando o gateway a deixou `unknown`: `ready` se uma página de teste foi impressa, senão `setup` com
`local_export_tool_missing` (o objeto `local_pdf` do JSON diz qual etapa falhou e as versões medidas). O estado é
recalculado pelo mesmo avaliador; uma recusa do gateway, qualquer outra observação e a maturidade Experimental
da receita não mudam. Sem a opção, nada roda.

## Chaves, backups e restaurações

* Os valores selados (mensagens, endereços, tokens de confirmação) são selados de novo por `rapadurad admin
  env-reseal`, junto com o resto, e aparecem em `rapadurad admin env-keys inventory`.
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

Um endereço pode ocupar 16 dessas 128 vagas ao mesmo tempo (`RAPADURA_RECIPES_MAX_IN_FLIGHT_PER_ADDRESS`). O
pedido seguinte desse endereço é recusado com `429 capacity_exhausted` e `Retry-After: 1`; os outros endereços
continuam atendidos. O limite impede que um endereço ocupe todas as vagas. Um local cujos convidados saem por um
endereço só precisa de mais: com 16, cinco salas de trivia de cinquenta convidados, cada sala atrás de um endereço e
consultando a cada dois segundos, tiveram 343 de cerca de 69.000 pedidos recusados e repetidos (medido em
2026-11-27 no devbox). Suba para 64 num evento assim. Cada vaga dada a um endereço é um endereço a menos de que
um cliente lento precisa para ocupar todas.

128 pedidos simultâneos das receitas e prazo de 10 segundos por pedido, por processo do gateway; dois envios de
e-mail por vez, 15 segundos cada; dez mensagens aceitas por cliente a cada dez minutos e 200 por site por dia; 50
jogadores por sala, cinco salas ativas. São propostas. Uma exportação privada permite 10 segundos entre escritas bem-sucedidas e até 60 segundos para cada escrita ou flush bloqueado na conexão.
Escritas e flushes vazios não renovam o prazo. Ela ocupa uma vaga até terminar. Com progresso contínuo, ela pode levar
mais de 10 segundos. Uma conexão parada falha de modo visível (um download interrompido, nunca um documento
menor que pareça completo).
