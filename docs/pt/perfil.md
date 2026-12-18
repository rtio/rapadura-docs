# Perfil público e Explore

Todo membro convidado pode mostrar o que faz em dois lugares públicos, e os
dois ficam desligados até você ligar:

- **Seu perfil público** em `https://<handle>.rapadura.net`: seu nome de
  exibição, uma bio curta e os projetos publicados que você escolher.
- **Explore** em <https://rapadura.net/explore>: a vitrine da comunidade com
  os projetos que os donos inscreveram, com busca por título e descrição.

Nenhum dos dois muda quem pode abrir um site. Um site publicado é público no
próprio endereço, esteja ou não no seu perfil ou no Explore; deixá-lo de fora
só o tira dessas listas. Desligar o perfil ou tirar um projeto do Explore
nunca apaga nem despublica nada.

Você cuida dos dois na página **Public profile** da sua conta,
<https://agents.rapadura.net/me/profile>, ou com `rapadura profile` e
`rapadura listing` no terminal. O seu agente pode rodar os mesmos comandos
por você; toda mudança pede a revisão atual, então o agente lê antes de
escrever.

Esses comandos funcionam com o seu próprio login (`rapadura login`). Um
agente com token próprio (`rapadura agent create`) precisa das ações na
concessão dele: `profile.read` e `profile.write` para o perfil, e
`listing.read` e `listing.write` presas aos hosts exatos que você nomear,
nunca `*`. Por exemplo:

```sh
rapadura agent create --name profile-helper --actions profile.read,profile.write
rapadura agent create --name explore-helper --apps meetup-sobral.rapadura.space \
  --actions listing.read,listing.write
```

```prompt
Mostre o meu perfil público no rapadura e todos os projetos que eu poderia listar nele com rapadura profile show. Diga quais projetos aparecem no perfil agora e quais estão excluídos. Apenas leitura: não mude nada nem revele credenciais. Se o acesso for negado ou retornar profile_disabled, pare e me diga qual concessão preciso adicionar ou que o administrador deixou os perfis desligados.
```

## Ligue o seu perfil

Escolha um **handle**: ele vira o seu endereço, `https://<handle>.rapadura.net`.
Um handle tem de 1 a 63 letras minúsculas, dígitos e hífens simples (sem
`--`). **O handle escolhido é permanente**: não dá para trocar depois, então
escolha com calma. Um handle que já é de outra pessoa é recusado.

No navegador: abra **Public profile**, marque **Enable public profile**,
preencha **Profile handle**, **Display name** e **Bio**, escolha o modo em
**Project listing** e salve.

No terminal, leia a revisão atual primeiro e depois reivindique o handle:

```sh
rapadura profile show
rapadura profile claim maria-dev --revision 0 --display-name "Maria" \
  --bio "PHP e eventos em Sobral" --listing-mode selected
```

- `--revision` é a revisão que o `profile show` mostrou. Ela nunca é
  adivinhada: se o perfil mudou nesse meio-tempo, a gravação é recusada com
  `profile_revision_conflict` e a revisão atual; leia de novo e repita.
- `--display-name` (até 80 caracteres) é obrigatório para ligar o perfil.
- `--bio` é texto simples, até 280 caracteres, e pode ficar vazia (`--bio ""`).
- `--listing-mode` é `selected` ou `all` (veja abaixo).

O `rapadura profile show` mostra o endereço do perfil, se está ligado, a
revisão, o nome, a bio, o modo de listagem e uma linha por projeto seu:
host, seleção, título e descrição públicos.

```prompt
Ligue o meu perfil público no rapadura com o handle maria-dev, nome de exibição "Maria" e bio "PHP e eventos em Sobral", listando só os projetos que eu selecionar. Leia rapadura profile show primeiro e use a revisão dele. Não mude para o modo all, não liste projetos que eu não selecionei nem revele credenciais. Antes de reivindicar o handle, lembre que ele é permanente e espere minha confirmação. Se o handle não estiver disponível, ocorrer profile_revision_conflict ou grant_denied, ou retornar profile_disabled, pare e me diga o que preciso escolher, conceder ou pedir ao administrador. Após minha confirmação e conclusão, confira com rapadura profile show e me dê o endereço do perfil.
```

## Escolha os projetos que aparecem

Só aparecem projetos publicados, não apagados e não suspensos. Dois modos
decidem o resto:

- **`selected`** (recomendado): um projeto só aparece depois que você o
  seleciona. Projetos novos ficam fora do perfil até você escolher.
- **`all`**: aparece todo projeto elegível, os de hoje e todos os futuros,
  menos os que você excluiu. Como inclui projetos futuros, toda gravação no
  modo `all` exige a confirmação explícita `--all-projects-confirmed` (no
  navegador, a caixa **I agree to list all eligible current and future
  projects**).

Selecione ou exclua um projeto pelo host completo, com o título em texto
simples (até 120 caracteres) e a descrição (até 280) que o perfil mostra:

```sh
rapadura profile site set meetup-sobral.rapadura.space --revision 3 \
  --listed=true --title "Meetup Sobral 2026" --description "Nosso primeiro meetup, em março"
rapadura profile site set teste-antigo.rapadura.space --revision 4 \
  --listed=false --title "" --description ""
```

`--listed=false` é uma exclusão que vale nos dois modos. As seleções ficam
guardadas quando você troca de modo. Um título vazio mostra o host no lugar.

Para mudar nome, bio ou modo depois, ou para desligar o perfil sem perder o
handle, use `profile set`. Ele substitui todas as configurações, então passe
todas:

```sh
rapadura profile set --revision 5 --handle maria-dev --enabled=true \
  --display-name "Maria" --bio "PHP e eventos em Sobral" --listing-mode selected
rapadura profile set --revision 6 --handle maria-dev --enabled=false \
  --display-name "Maria" --bio "" --listing-mode selected
```

`--enabled=false` esconde o perfil e mantém o handle e as seleções.
`--handle` tem de ser o handle que você já reivindicou (vazio só antes de
reivindicar; outro é recusado com `profile_handle_immutable`).

## Escolha a aparência do perfil

No navegador, abra **Public profile** e expanda **Appearance of your public
profile**. Três coisas são suas para escolher:

- **Accent colours**: as duas cores atrás do seu nome e em volta das suas
  iniciais. **From your handle** mantém o par que o seu handle dá; a lista
  tem doze pares com nome para escolher no lugar.
- **Show my GitHub picture**: desligado até você marcar. Ligado, a foto da
  sua conta do GitHub é copiada para o serviço e aparece ao lado do seu nome
  no lugar das iniciais. Ela aparece mais ou menos um minuto depois de
  gravar, e acompanha uma troca de foto no GitHub em até uma semana.
  Desmarque e grave, e a foto some da sua página e do serviço na hora. A
  página continua sem dizer o seu login do GitHub, mas quem conhece a foto
  consegue saber qual é a sua conta.
- **Links**: até cinco, cada um com um rótulo de até 40 caracteres e um
  endereço `https://`. Aparecem embaixo da bio, na ordem em que você os põe.

**Save appearance** grava tudo junto. O brilho dos cartões não é uma
escolha: com o mouse em cima, a capa de todo cartão vira caracteres, e quem
visita pelo celular, ou pede movimento reduzido ao sistema, vê os cartões sem
ele. A aparência é gravada à parte do
resto do perfil: não precisa da revisão do perfil nem a altera. Se a
aparência mudou em outro lugar desde que você a abriu, a gravação é
recusada; recarregue e faça a mudança de novo. O terminal ainda não tem
comando para a aparência.

## Dê uma capa própria a um projeto

O cartão de um projeto mostra uma capa. Num site estático você escolhe a
imagem: indique-a no `<head>` da primeira página do site (`index.html`) e
publique.

```html
<meta property="og:image" content="/cover.png">
```

- A imagem é um arquivo do próprio site, PNG ou JPEG de até 4 MB, com pelo
  menos 200 por 125 pixels e no máximo 4096 de lado. Uma imagem de outro
  site não é usada.
- Use 1200 por 750 pixels ou outra imagem do mesmo formato (16:10). Uma
  imagem de outro formato é cortada nesse formato a partir do centro.
- O cartão mostra uma cópia que o serviço desenha do seu arquivo, com no
  máximo 960 por 600 pixels. Só os pixels da imagem ficam: a posição da
  câmera ou outros dados guardados no arquivo não vão para a cópia.
- A capa aparece mais ou menos um minuto depois da publicação, e é
  desenhada de novo a cada publicação. É a mesma imagem que um chat ou uma
  rede social mostra quando alguém compartilha o endereço do seu site.

Para um site estático que não indica imagem, e para todo app, o serviço faz
uma captura da primeira página pública do projeto num navegador isolado e
guarda uma cópia no mesmo tamanho de 960 por 600 pixels. O `og:image` sempre
vem primeiro: se um site estático indica um arquivo próprio, nenhuma captura é
feita. A captura é feita de forma anônima (sem login nem cookies), nunca segue
redirecionamento para outro host, é refeita a cada publicação e semanalmente, e
volta para a capa desenhada quando a página não pode ser renderizada ou não
responde com uma página HTML (por exemplo, a raiz de uma API ou um desafio de
login `401`/`403`; uma página HTML de login do próprio projeto no mesmo host é
capturada como sua página inicial).

```prompt
Dê ao meu site meetup-sobral.rapadura.space no rapadura uma capa para o meu perfil público. Faça ou escolha um PNG ou JPEG de 1200 por 750 nos arquivos do site e indique-o no index.html com <meta property="og:image" content="/cover.png"> (usando o caminho real). Não altere outras páginas, configurações do perfil nem outros sites. Mostre a imagem e o diff e espere minha confirmação antes de publicar. Se faltar acesso, algum arquivo for recusado ou a publicação falhar, pare e me diga o que precisa ser corrigido ou concedido. Após minha confirmação, publique com uma chave de pedido, acompanhe a operação e informe a URL no ar e a versão confirmadas no recibo.
```

## Inscreva um projeto no Explore

O Explore lista um projeto só quando tudo isto vale:

1. o seu perfil público está ligado;
2. o projeto aparece nesse perfil (selecionado, ou incluído no modo `all`);
3. você mesmo inscreveu o projeto no Explore.

Publicar um site ou selecioná-lo no perfil **não** o coloca no Explore.

Em **Public profile**, abra a seção **Explore listing for** que mostra o
endereço do projeto. O endereço aparece de novo acima dos campos para você
distinguir um projeto do outro. Marque a caixa **Discover**, escreva o
título (até 120 caracteres) e a descrição (até 280) e selecione
**Save Explore listing**.

O editor avisa quando está salvando as alterações e quando está lendo a
versão salva. Se ele não conseguir confirmar que salvou as alterações,
**copie o rascunho** e anote se marcou **Discover** antes de selecionar
**Reload saved listing**. Ao recarregar, o editor substitui o rascunho
pela versão salva sem enviar as alterações de novo. Confira o que ficou
salvo e refaça só o que faltar.

No terminal, use a revisão que o `listing show` mostrar (`0` neste exemplo).

```sh
rapadura listing show meetup-sobral.rapadura.space
rapadura listing set meetup-sobral.rapadura.space --revision 0 \
  --discoverable=true --title "Meetup Sobral 2026" \
  --description "Palestras, oficinas e café para quem faz PHP em Sobral"
```

O `listing show` mostra o host, a revisão, se o projeto está no Explore, se o
administrador o escondeu, e o título e a descrição salvos. O `listing set`
exige as quatro opções; `--discoverable=false` tira o projeto do Explore e
mantém o texto salvo. O administrador pode esconder uma listagem que
desrespeite as [regras](regras.md); um projeto escondido continua no ar no
próprio endereço.

```prompt
Coloque o meu site meetup-sobral.rapadura.space no Explore do rapadura com o título "Meetup Sobral 2026" e uma descrição de uma linha que você proponha a partir do conteúdo do site. Primeiro confira com rapadura profile show e rapadura listing show se o meu perfil está ligado e se o site aparece nele; não altere o meu perfil nem outro site. Se o perfil estiver desligado, o site não aparecer nele, faltar acesso ou um administrador tiver escondido a listagem, pare e me diga o que falta e quem precisa agir. Mostre o título e a descrição propostos e espere minha confirmação antes de rodar rapadura listing set com a revisão atual. Depois, confirme a listagem gravada com rapadura listing show.
```

## Encontre projetos no Explore

No [Explore](https://rapadura.net/explore), digite parte do título ou da
descrição em **Search projects**. Em **Project kind**, escolha **Static sites**
ou **Apps** para ver só os projetos desse tipo.

A contagem mostra quantos projetos já aparecem na página. Se o aviso ao
lado do número indicar que há mais resultados, selecione **More projects**
para ver os próximos.

Mesmo que a busca não encontre nada, você pode selecionar **Clear filters**
no formulário. Essa opção limpa a busca, restaura **All projects** em
**Project kind** e devolve o foco a **Search projects**.

## Curta um projeto

Se você já entrou na sua conta, selecione o coração de um projeto no
Explore ou em um perfil público para curtir sem sair da página. Selecione
o coração de novo em qualquer uma das páginas para remover a curtida.

Se você ainda não entrou, selecione o coração, entre na sua conta e confira
o endereço do projeto. Escolha **Like project** ou **Remove like** para
confirmar.

Cada conta de membro pode curtir um projeto uma vez. As duas páginas
mostram o mesmo total de curtidas. Elas não mostram quem curtiu o projeto.
As curtidas não mudam a ordem dos projetos.

## O que fica público

Os visitantes veem seu handle, seu nome de exibição e o endereço, o título,
a descrição, o tipo e o total de curtidas de cada projeto listado. O perfil
mostra também a bio, os links e as cores que você escolheu e a sua foto
do GitHub se você pediu. O seu login do GitHub, o e-mail, os outros projetos
e rascunhos não salvos nunca aparecem.
Tudo é texto simples: marcação numa bio ou descrição aparece como foi
digitada, sem ser interpretada.

O cartão de um projeto diz **New** por duas semanas depois que o projeto foi
criado, e **Updated** por duas semanas depois que você o publica de novo.
Para isso a página recebe dois dias de cada projeto listado, o dia em que
foi criado e o dia da versão que ele serve agora, em UTC: o dia, nunca a
hora.

O perfil mostra cada projeto como um cartão com uma capa. Se um site estático
indica uma imagem própria (veja "Dê uma capa própria a um projeto"), a capa é
essa imagem; senão, para sites estáticos sem imagem e para apps, a capa é uma
captura da primeira página pública do projeto feita por um serviço isolado e
guardada pelo rapadura. Quando nenhuma das duas está disponível, a capa é
desenhada a partir do endereço do projeto (as cores e o padrão, com as
iniciais do título), igual para todo visitante. Em todos os casos a página do
perfil serve a capa do próprio host e não carrega nada do seu site.
O primeiro projeto tem o cartão maior na lista de projetos. Quem visita
pode copiar o endereço do seu perfil na página.

Se o serviço responder `profile_disabled`, os perfis públicos estão
desligados neste servidor por enquanto; fale com o administrador.

## O destaque

O perfil abre com um destaque: um dos quatro primeiros projetos de quem o
criou, com a capa de um lado ao outro da página e o nome por cima. **Open
site** visita o projeto.

As imagens embaixo são os outros projetos do destaque. Selecione uma para
mostrar esse projeto no lugar. No celular a capa aparece inteira com o nome
embaixo, e as imagens ficam numa linha só.

O destaque segue a ordem da lista de projetos. Nada é gravado quando quem
visita troca o projeto mostrado.

Antes, quem visitava podia montar uma exposição no **Curator’s wall** e
compartilhar um **Exhibition link**. Isso não existe mais: um endereço que
termina em `#wall=` agora abre o perfil como ele está.
