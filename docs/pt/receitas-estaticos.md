# Receitas: sites estáticos

Exemplos prontos para copiar, do site novo ao deploy automático. Cada receita
traz o comando, o que ele devolve e um prompt para pedir a mesma coisa ao seu
agente. As saídas abaixo são reais, tiradas do rapadura em produção.

Antes de começar: CLI instalada e `rapadura login` feito
([Começando](comecando.md)). Nos exemplos o site se chama `php-sobral-2026`;
troque pelo seu.

## Um site novo em HTML puro

Uma pasta com `index.html` na raiz já é um site. Nada para instalar, nada
para configurar.

```
site/
  index.html
  programacao.html
  palestrantes/index.html
  404.html
  style.css
  img/palco.png
```

```sh
rapadura publish ./site --site php-sobral-2026 --create --title "PHP Sobral 2026"
```

```text
Packed 7 files (0.0 MB), uploading...
Created php-sobral-2026.rapadura.space
PHP Sobral 2026 is live at https://php-sobral-2026.rapadura.space (version 1).
  live: https://php-sobral-2026.rapadura.space
  version: 1 (7 files, 0.0 MB)
  version url: https://php-sobral-2026--v1.rapadura.space
  next: Open https://php-sobral-2026.rapadura.space to confirm the result.
  next: Publish again to the same site to update it. Roll back any time with: rapadura rollback php-sobral-2026.rapadura.space 1
  next: Version 1 keeps its own address for as long as it is retained: https://php-sobral-2026--v1.rapadura.space
```

O que o servidor faz com essa pasta:

- `programacao.html` responde em `/programacao` e em `/programacao.html`.
- `palestrantes/index.html` responde em `/palestrantes/` (e `/palestrantes`
  redireciona para lá).
- `404.html` vira a página de "não encontrado".
- Imagens, CSS e JS ficam em cache por uma semana. Ao trocar um arquivo,
  troque o nome (`style.v2.css`) se precisar que todo mundo veja na hora.
  Páginas HTML, arquivos `.webmanifest` (servidos como
  `application/manifest+json`) e service workers (`sw.js`, `service-worker.js`)
  sempre respondem `Cache-Control: no-cache`, para que atualizações cheguem aos
  visitantes na próxima visita.

```prompt
Crie um hotsite de uma página para o PHP Sobral 2026 (14 de novembro, Sobral, Ceará) na pasta ./site: apresentação, programação, palestrantes e um botão de inscrição apontando para https://www.sympla.com.br/. Use apenas HTML e CSS puros, sem frameworks, segredos ou scripts de servidor, e não altere arquivos fora de ./site nem outros sites no rapadura. Mostre os arquivos planejados e peça minha confirmação antes de criar ou publicar php-sobral-2026. Se o nome não estiver disponível, faltar acesso ou algum limite impedir a publicação, pare e me diga o que preciso alterar ou conceder. Quando eu confirmar, publique ./site com uma chave de pedido, acompanhe a operação e informe a URL no ar, a versão e a URL da versão confirmadas no recibo.
```

## O selo da rede

Todo hotsite leva o selo "Powered by Rapadura Network": o "r" caramelo do
rapadura e duas linhas de texto, com link para https://rapadura.net. Ao
publicar, o gateway acrescenta o selo ao fim do `index.html` da raiz, logo
antes de `</body>`, e o CSS num `<style id="rpd-badge">` no `<head>`. Só
essa página muda, só uma vez, e só quando ela tem `</body>` e ainda não traz
um elemento `.rpd-badge`; os outros arquivos ficam byte a byte como você
enviou. O tom padrão é claro. Para um rodapé escuro, ou para desligar o
selo automático, diga no `<head>`:

```html
<meta name="rapadura-badge" content="dark">
<meta name="rapadura-badge" content="off">
```

Os valores são `light`, `dark` e `off`; outro valor recusa a publicação
dizendo o que aceita. Para colocar o selo onde quiser, no seu próprio
rodapé, use o trecho abaixo (classe `rpd-badge--light` ou `rpd-badge--dark`)
com a folha de estilo da rede; com ele na página, o gateway não acrescenta
outro.

```html
<link rel="stylesheet" href="https://agents.rapadura.net/docs/badge.css">
<a class="rpd-badge rpd-badge--light" href="https://rapadura.net" target="_blank" rel="noopener">
  <svg class="rpd-badge__mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><rect width="64" height="64" rx="15" fill="#e8884a"/><path d="M25 23h14l5 18H20z" fill="#2b1a10" stroke="#2b1a10" stroke-width="6" stroke-linejoin="round"/></svg>
  <span class="rpd-badge__text"><span class="rpd-badge__eyebrow">Powered by</span><span class="rpd-badge__name">Rapadura Network</span></span>
</a>
```

## Dicas de recursos para a página inicial

O navegador só descobre quais folhas de estilo e scripts uma página usa
quando o HTML chega. Ao publicar, o gateway lê o `<head>` do `index.html`
da raiz e repete essa lista num header de resposta `Link` na página
inicial, para que um proxy na frente do site possa adiantá-la antes da
própria página (o Cloudflare faz isso, como `103 Early Hints`, num domínio
que ele intermedeia). Seus arquivos não mudam.

| no `<head>` | no header |
|---|---|
| uma folha de estilo do site | `rel=preload; as=style` |
| um script do site | `rel=preload; as=script`, ou `rel=modulepreload` para `type="module"` |
| `<link rel="preload" as="font" crossorigin>` do site | o mesmo preload |
| uma folha de estilo ou script de outro host, ou `<link rel="preconnect">` | `rel=preconnect` para esse host |

No máximo 8 dicas, na ordem da página. Uma folha de estilo ou script do
site fica de fora quando tem `integrity` ou `crossorigin`, quando a folha
de estilo é para `print` ou para uma *media query*, quando o script é
`async` ou `nomodule`, e quando o caminho tem algo além de letras, dígitos,
`. _ ~ - /` e um `?nome=valor` simples. O preload de fonte é a única
referência que precisa de `crossorigin`: sem ele, ou com `integrity` ou
`media`, fica de fora, e o caminho segue a mesma regra. Para outro host só
o nome do host conta, venha o que vier depois: o endereço começa com
`https://` ou `//` e indica um domínio, sem porta. Com o
[fallback de SPA](#aplicacoes-de-pagina-unica-rotas-spa) só entram
referências que começam com `/`, porque a mesma página responde em qualquer
profundidade. Uma página com a tag `<base>`, um site que redireciona
`/index.html` e as prévias de versão não recebem o header. Para desligar as
dicas de um site, diga no `<head>` e publique:

```html
<meta name="rapadura-hints" content="off">
```

Confira o que um site envia com `curl -sI https://php-sobral-2026.rapadura.space/ | grep -i '^link'`.

## Com um gerador de sites

Rode o build e publique **a pasta de saída**, nunca a raiz do projeto.

| ferramenta | build | publique |
|---|---|---|
| Astro | `npm run build` | `./dist` |
| Vite (React, Vue, Svelte) | `npm run build` | `./dist` |
| Hugo | `hugo` | `./public` |
| Eleventy | `npx @11ty/eleventy` | `./_site` |
| Jekyll | `bundle exec jekyll build` | `./_site` |
| Next.js com `output: 'export'` | `npm run build` | `./out` |

```sh
npm run build && rapadura publish ./dist --site php-sobral-2026 --create
```

O site é servido na raiz do domínio. Se o gerador pede o endereço final
(`site` no Astro, `baseURL` no Hugo, `url` no Jekyll), use
`https://php-sobral-2026.rapadura.space/` e deixe o `base` vazio.

**O tropeço comum.** Publicar a raiz do repositório leva junto `.env`,
chaves ou arquivos `.php`, e o rapadura recusa tudo de uma vez, com a lista:

```text
error (archive_forbidden_file): 2 file(s) cannot be published:
  .env (credential-like file)
  contato.php (server-side code is never executed on the static lane)
hint: publish a generated output directory that holds only the public files
```

Não existe forma de forçar. Publique a pasta de saída ou tire os arquivos.
`.git`, `node_modules`, `vendor` e `.cache` são ignorados sem aviso.

```prompt
Faça o build deste projeto e identifique a pasta de saída estática gerada (nunca a raiz do repositório). Informe qual pasta de saída será enviada e peça minha confirmação antes de criar ou publicar php-sobral-2026 no rapadura. Não altere outros sites, não inclua arquivos .env ou código de servidor e não tente contornar nenhuma recusa. Se o build falhar, o rapadura recusar algum arquivo ou o acesso/limite impedir a publicação, pare e me mostre o erro exato e a lista de arquivos para que eu corrija ou conceda o que falta. Após minha confirmação, publique com uma chave de pedido, acompanhe a operação e informe a URL no ar e a versão confirmadas no recibo.
```

## Atualizar, conferir e voltar

Publicar de novo no mesmo site cria uma versão nova. `-m` guarda uma nota.

```sh
rapadura publish ./site --site php-sobral-2026 -m "inscrições abertas"
rapadura versions php-sobral-2026
```

```text
VERSION  STATUS    FILES  SIZE   BY    WHEN              URL                                       MESSAGE
v2       live      7      0.0MB  rtio  2026-10-13 11:54  https://php-sobral-2026--v2.rapadura.space  inscrições abertas
v1       archived  7      0.0MB  rtio  2026-10-13 11:54  https://php-sobral-2026--v1.rapadura.space
```

Cada versão guarda o próprio endereço (`php-sobral-2026--v1.rapadura.space`)
enquanto for mantida: compare duas versões lado a lado, ou mostre a alguém
uma versão que já não está no ar (depois de uma volta de versão, por
exemplo).

Algo quebrou? Volte para a versão anterior. Nada é reconstruído: a troca é
instantânea e atômica.

```sh
rapadura rollback php-sobral-2026 1
rapadura sites show php-sobral-2026
```

```text
php-sobral-2026.rapadura.space
  status: live
  version: v1
  owner: rtio
  live: https://php-sobral-2026.rapadura.space
  created: 2026-10-13 11:54
  title: PHP Sobral 2026
```

Para avançar de novo, rode `rollback` com o número da versão mais nova. As
últimas 20 versões ficam guardadas.

```prompt
A última publicação do php-sobral-2026 quebrou a página inicial. Liste as versões guardadas de php-sobral-2026 no rapadura, diga qual versão está no ar agora e para qual versão anterior você pretende voltar, e peça minha confirmação antes de executar a reversão. Não publique código novo, não apague nada nem altere outro site. Se não houver versão anterior guardada, faltar acesso ou a reversão falhar ou retornar resultado incerto, pare e me diga o que aconteceu e quem precisa agir. Após minha confirmação, faça a reversão com uma chave de pedido, acompanhe a operação e confirme a versão no ar pelo recibo e verificando o site.
```

## Redirecionamentos e página 404

Um arquivo `_redirects` na raiz do site, uma regra por linha:
`origem destino [301|302]`. Só caminhos exatos, sem curingas (com a única
exceção opcional de fallback SPA `/* /index.html 200`, descrita abaixo).

```
/inscricoes   https://www.sympla.com.br/   302
/2025/        /                            301
```

```sh
curl -sI https://php-sobral-2026.rapadura.space/inscricoes | grep -iE '^(HTTP|location)'
```

```text
HTTP/2 302
location: https://www.sympla.com.br/
```

O `_redirects` em si nunca é servido, e uma linha inválida recusa a
publicação dizendo qual é. Para a página de erro, basta um `404.html` na
raiz.

## Aplicações de página única (rotas SPA)

Para aplicações com roteamento no navegador em modo history (React, Vue,
Svelte, Vite), em que caminhos profundos devem responder com `index.html` e
status `200`, ative o fallback adicionando esta linha exata em `_redirects` na
raiz da pasta publicada (no Vite, coloque em `public/_redirects` para ir para
`dist/_redirects`):

```
/*   /index.html   200
```

Sem essa linha, caminhos desconhecidos continuam devolvendo `404`. Você pode
combiná-la com regras exatas `301`/`302`, e ela vale tanto no endereço no ar
quanto nas URLs de prévia das versões. `/* /index.html 200` é o único curinga e
a única regra `200` aceita, no máximo uma vez por arquivo; qualquer outro
curinga, outro destino/origem com `200` ou linha duplicada recusa a publicação
informando o número exato da linha.

Precedência e arquivos estáticos ausentes:

- Arquivos existentes e regras exatas do `_redirects` vencem o fallback SPA.
- Requisições ausentes com extensão de arquivo estático (`.css`, `.js`,
  `.mjs`, `.map`, `.wasm`, `.webmanifest`, `.png`, `.jpg`, `.jpeg`, `.gif`,
  `.svg`, `.webp`, `.avif`, `.ico`, `.woff`, `.woff2`, `.ttf`, `.otf`, `.mp4`,
  `.webm`, `.pdf`, `.json`, `.xml`, `.txt`) respondem `404` (servindo
  `404.html`, se existir) em vez de `index.html`, para que scripts ou source
  maps ausentes nunca voltem como HTML.
- Caminhos ocultos (`/.`), extensões de servidor proibidas (`.php` etc.) e
  `/_redirects` sempre respondem `404`.

## Tirar do ar e trazer de volta

```sh
rapadura sites delete php-sobral-2026 --yes
```

```text
php-sobral-2026.rapadura.space is offline. Files are kept for a while; bring it back with: rapadura sites restore php-sobral-2026.rapadura.space
```

Os visitantes recebem `410 Gone` e o nome continua reservado para você.
Mudou de ideia?

```sh
rapadura sites restore php-sobral-2026
```

```text
php-sobral-2026.rapadura.space is back online at https://php-sobral-2026.rapadura.space (status live, version v1).
```

O site volta com a versão que estava no ar e todo o histórico.

```prompt
Quero tirar o php-sobral-2026 do ar no rapadura. Confira primeiro o estado atual e as permissões deste agente, explique que a exclusão responde 410 Gone enquanto mantém os arquivos até o dono da plataforma expurgar, e peça minha confirmação antes de apagar. Não mexa em nenhum outro site nem tente expurgar o site. Se faltar acesso ou a operação falhar, pare e me diga qual permissão ou ação é necessária. Após minha confirmação, apague o php-sobral-2026 com uma chave de pedido, acompanhe a operação e informe o estado offline confirmado e como restaurar o site.
```

```prompt
Restaure meu hotsite apagado php-sobral-2026 no rapadura se os arquivos guardados ainda existirem e este agente tiver permissão. Use uma chave de pedido e não recrie um site ausente, não publique código novo nem altere outro site. Se o site já foi expurgado (not_found), faltar acesso ou a operação falhar, pare e me diga o erro exato e o que eu ou o administrador precisamos fazer. Acompanhe a operação e informe a URL no ar e a versão confirmadas no recibo.
```

## Um domínio próprio

Um hotsite estático também pode responder num domínio do evento, como
`www.phpsobral.com.br`. Peça; o pedido espera a aprovação do owner e já diz
qual registro de DNS criar enquanto isso:

```sh
rapadura domain add php-sobral-2026 www.phpsobral.com.br --reason "domínio do evento, registrado pela organização"
```

```text
Request #2 (domain.add www.phpsobral.com.br → php-sobral-2026.rapadura.space) is waiting for the owner's approval.
  next: Point www.phpsobral.com.br at 168.196.105.251 (A record, DNS-only, not proxied through a CDN at least until the certificate exists) — the certificate is issued automatically on first visit after approval.
  next: Nothing changes until the owner approves; the site keeps answering at https://php-sobral-2026.rapadura.space.
  next: The owner decides at https://agents.rapadura.net/approvals or with: rapadura approvals approve 2
  next: Undecided, the request expires on 2026-10-20. Follow it with: rapadura approvals
```

Antes da aprovação do owner, publique o TXT `_rapadura-verify.<domínio>`
(`rapadura-verify=<token>`) mostrado no pedido; você pode removê-lo depois.
Configure o registro A como somente DNS (sem proxy de CDN) pelo menos até o
certificado ser emitido, caso contrário o proxy impede a emissão e causa
redirecionamentos em loop. Quando o único owner abre um pedido pela CLI, a regra
R-AUTH-4 recusa o token que abriu o pedido, então a página `/approvals` no
navegador é o caminho previsto de aprovação numa única máquina (ou o login em
outra máquina).

Acompanhe com `rapadura approvals`; depois de aprovado,
`rapadura domain list php-sobral-2026` mostra o domínio.
`rapadura domain remove` desliga sem precisar de aprovação. As regras
(nomes recusados) estão em [Regras e limites](regras.md#nomes).

```prompt
Confira meu acesso e os domínios atuais do hotsite php-sobral-2026 e peça minha confirmação sobre o site, o domínio (www.phpsobral.com.br) e o motivo antes de enviar o pedido de domínio próprio no rapadura. Não remova nenhum domínio existente, não altere outro site, não tente aprovar o pedido nem diga que o domínio está no ar antes da aprovação. Se faltar acesso ou o domínio for recusado, pare e me diga o motivo e quem precisa agir. Depois de enviar, informe o número do pedido, os registros de DNS exatos do recibo (incluindo o TXT de verificação _rapadura-verify e o registro A que eu preciso criar) e como acompanhar o pedido até a aprovação do owner.
```

## Outras zonas

Sites novos são criados em `rapadura.space`. Um site criado antes em
`rapadura.net` ou `phpcomrapadura.org` mantém o endereço: use o nome
completo (`--site php-sobral-2025.phpcomrapadura.org`) para publicar, voltar
versão ou inspecionar. Um nome novo em outra zona é recusado. `rapadura
zones` mostra as zonas e os seus limites.

## Acompanhar os acessos

```sh
rapadura logs php-sobral-2026 -n 20
```

Cada linha é um JSON com hora, caminho, status, tamanho e navegador. Com
`jq`, as páginas mais vistas entre os últimos 2000 acessos:

```sh
rapadura --json logs php-sobral-2026 -n 2000 \
  | jq -r '.lines[] | fromjson | .uri' | sort | uniq -c | sort -rn | head
```

```prompt
Leia as últimas 2000 linhas do log de acesso do php-sobral-2026 no rapadura e informe as páginas mais visitadas, quantas respostas 404 houve e em quais caminhos. Use apenas leituras; não altere o site, não adicione redirecionamentos, não inspecione outros sites nem imprima credenciais. Se faltar acesso ou os logs não puderem ser lidos, pare e me diga o erro exato e quem pode corrigir ou conceder acesso.
```

## Publicar a cada push (GitHub Actions)

Crie um token de agente restrito para o CI, um por repositório
(`rapadura agent create --name gh-actions --apps php-sobral-2026.rapadura.space --actions site.read,site.publish --ttl 90d`).
Salve como secret `RAPADURA_TOKEN` no repositório. Nunca reutilize o token de
login do seu computador nem cole token em arquivo do projeto.

Tokens de agente expiram em no máximo 90 dias (`--ttl 90d`). Quando o token
expira, o passo de publicação falha com erro de autenticação e a versão
anterior continua no ar; gere um novo com o mesmo comando
`rapadura agent create` e atualize o secret `RAPADURA_TOKEN` no repositório.

Com `npm`:

```yaml
# .github/workflows/publicar.yml
name: publicar
on:
  push:
    branches: [main]
  workflow_dispatch:

concurrency:
  group: rapadura-publish
  cancel-in-progress: false

permissions:
  contents: read

jobs:
  publicar:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: npm
      - run: npm ci && npm run build
      - name: Instalar a CLI do rapadura
        run: |
          curl -fsSL https://agents.rapadura.net/install.sh | sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"
      - name: Publicar
        run: rapadura publish ./dist --site php-sobral-2026 -m "commit ${GITHUB_SHA::7}"
        env:
          RAPADURA_TOKEN: ${{ secrets.RAPADURA_TOKEN }}
```

Com `pnpm`:

```yaml
# .github/workflows/publicar.yml
name: publicar
on:
  push:
    branches: [main]
  workflow_dispatch:

concurrency:
  group: rapadura-publish
  cancel-in-progress: false

permissions:
  contents: read

jobs:
  publicar:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - run: corepack enable
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: pnpm
      - run: pnpm install --frozen-lockfile
      - run: pnpm build
      - name: Instalar a CLI do rapadura
        run: |
          curl -fsSL https://agents.rapadura.net/install.sh | sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"
      - name: Publicar
        run: rapadura publish ./dist --site php-sobral-2026 -m "commit ${GITHUB_SHA::7}"
        env:
          RAPADURA_TOKEN: ${{ secrets.RAPADURA_TOKEN }}
```

`concurrency` (`cancel-in-progress: false`) enfileira pushes seguidos para não
publicarem fora de ordem, e `workflow_dispatch` permite publicar de novo pelo
GitHub sem criar um novo commit. Se a publicação falhar, o passo falha e a
versão anterior continua no ar.

## Mais prompts para testar

```prompt
Liste os hotsites que este agente pode acessar no rapadura, mostrando endereço, estado, versão no ar e data da última publicação de cada um, e indique quais não recebem publicação há mais de 30 dias. Apenas leitura: não publique, apague nem altere nenhum site e nunca imprima credenciais. Se faltar acesso ou o histórico de versões de algum site não estiver disponível, pare e me diga o que falta e quem pode conceder.
```

```prompt
Atualize apenas a seção de programação do php-sobral-2026 a partir do arquivo programacao.csv (colunas: horário, título, palestrante), mantendo o restante do site igual. Mostre o diff e peça minha confirmação antes de publicar. Não altere nenhum outro site nem inclua segredos ou scripts de servidor. Se programacao.csv estiver ausente ou malformado, ou se acesso, limites ou checagens de arquivo impedirem a publicação, pare e me diga o que precisa ser corrigido ou concedido. Após minha confirmação, publique com uma chave de pedido e a mensagem "programação atualizada", acompanhe a operação e informe a URL no ar e a versão confirmadas no recibo.
```

