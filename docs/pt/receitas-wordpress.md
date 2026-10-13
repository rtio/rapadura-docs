# Receitas: WordPress

Monte um site de evento com conteúdo, menu, rodapé, ícone e imagens.
Os exemplos de páginas usam a política restrita do gateway; aparência e
exportação usam o wp-admin, e contas novas exigem administração confiável.
As saídas são ilustrativas: use os IDs e o login do seu próprio recibo.

Como funciona em uma linha: `rapadura wp <site> -- <comando do wp-cli>`.
Tudo depois de `--` vai para o `wp-cli`, já preso ao seu site e ao seu
usuário. O que é permitido está em [Sites WordPress](wordpress.md#o-que-e-permitido).

## 1. Criar o site

```sh
rapadura wp create php-sobral-2026 --blueprint event --title "PHP Sobral 2026" --email voce@exemplo.com
```

```text
PHP Sobral 2026 is live at https://php-sobral-2026.rapadura.net (WordPress, blueprint event).
site: https://php-sobral-2026.rapadura.net
  wp-admin: https://php-sobral-2026.rapadura.net/wp-admin/
  REST: https://php-sobral-2026.rapadura.net/wp-json/wp/v2/
  WordPress login: seulogin
  application password (shown once): xxxx xxxx xxxx xxxx xxxx xxxx
  note: Shown once. It signs your agent in to the WordPress REST API as you (HTTP basic auth). Application passwords belong to your WordPress account, not to one site: it works on every site of the network where you have a role, and has no permissions anywhere else. Keep it like a token; revoke it in wp-admin › Users › Profile if it leaks.
  next: Edit content with wp-cli: rapadura wp php-sobral-2026.rapadura.net -- post list --post_type=page
  next: Or use the REST API at https://php-sobral-2026.rapadura.net/wp-json/wp/v2/ with HTTP basic auth: seulogin and the application password.
  next: To log into https://php-sobral-2026.rapadura.net/wp-admin/ in a browser, set a password with: rapadura wp password php-sobral-2026.rapadura.net
```

Guarde a **senha de aplicativo**: ela aparece uma vez e é o que dá acesso à
API REST (passo 8). Perdeu? `rapadura wp credentials php-sobral-2026` gera
outra. O `--email` só é pedido na primeira vez.

Blueprints: `blank` (vazio), `event` (início, programação, palestrantes,
local, inscrições), `meetup` (próximo encontro, edições anteriores, quero
palestrar) e `course` (sobre, conteúdo, inscreva-se). `rapadura wp blueprints`
lista todos.

```prompt
Crie no rapadura um site WordPress chamado php-sobral-2026 com o blueprint event e o título "PHP Sobral 2026". Guarde a senha de aplicativo só nesta sessão, sem gravar em arquivo, e me diga o endereço e o link do wp-admin.
```

## 2. Ver o que veio pronto

```sh
rapadura wp php-sobral-2026 -- post list --post_type=page --fields=ID,post_title,post_name
```

```text
ID	post_title	post_name
6	Local	local
7	Inscrições	inscricoes
5	Palestrantes	palestrantes
4	Programação	programacao
3	Início	inicio
```

As páginas do blueprint vêm com texto de exemplo. O blueprint também já
montou o menu do topo (passo 5) e o rodapé (passo 6), e apagou a "Sample
Page" e o post "Hello world!" que o WordPress cria em todo site novo.

O blueprint `blank` deixa o conteúdo inicial do WordPress. Para apagar
esses exemplos, use Posts e Páginas no wp-admin; o gateway não aceita
`post delete`.

## 3. Trocar o conteúdo de uma página por um arquivo seu

Escreva o conteúdo no seu computador. Com a marcação de blocos
(`<!-- wp:... -->`), o editor abre cada parte como um bloco editável; HTML
simples também funciona, como um bloco "Clássico".

```html
<!-- programacao.html -->
<!-- wp:heading -->
<h2 class="wp-block-heading">Sábado, 14 de novembro</h2>
<!-- /wp:heading -->

<!-- wp:table -->
<figure class="wp-block-table"><table><tbody>
<tr><td>09:00</td><td>Credenciamento</td></tr>
<tr><td>09:30</td><td>Abertura</td></tr>
<tr><td>10:00</td><td>PHP 8.5 na prática</td></tr>
</tbody></table></figure>
<!-- /wp:table -->
```

```sh
ID=$(rapadura wp php-sobral-2026 -- post list --post_type=page --fields=ID,post_name --format=json | jq -r '.[] | select(.post_name == "programacao") | .ID')
rapadura wp php-sobral-2026 -- post update "$ID" --post_content="$(cat programacao.html)"
```

```text
Success: Updated post 4.
```

O conteúdo vai **dentro do comando**, por isso o `$(cat ...)`. Passar o nome
do arquivo (`post update 4 programacao.html`) não funciona: o `wp-cli` roda
no servidor e procuraria o arquivo lá, e o rapadura recusa. Para páginas
muito grandes (acima de uns 100 KB), use a API REST (passo 9).

## 4. Criar uma página nova

```sh
rapadura wp php-sobral-2026 -- post create --post_type=page --post_status=publish \
  --post_title="Patrocinadores" --post_name=patrocinadores \
  --post_content="<!-- wp:paragraph --><p>Quer apoiar? Escreva para contato@phpcomrapadura.org.</p><!-- /wp:paragraph -->" \
  --porcelain
```

```text
11
```

`--porcelain` devolve só o ID da página criada, bom para scripts e agentes.

## 5. Menu do topo

O tema da rede é Twenty Twenty-Five, um tema de blocos. O blueprint já
criou a navegação "Menu principal", com links para as páginas. Abra o
Editor do site no wp-admin para mudar itens, ordem ou rótulos no bloco
de navegação. Num site `blank`, crie a navegação nesse editor.

O gateway só permite posts e páginas comuns: comandos genéricos não
podem listar, criar ou alterar posts `wp_navigation`.

## 6. Rodapé

O blueprint cria uma parte de template de rodapé com o título do site.
Use o Editor do site no wp-admin para mudar o texto ou restaurar o rodapé
do tema. Num site `blank`, personalize o rodapé nesse editor.

O gateway não aceita alterações em posts `wp_template_part`, termos ou
cache. A criação inicial do blueprint usa o fluxo confiável do servidor.

## 7. Título, descrição e ícone

```sh
rapadura wp php-sobral-2026 -- option update blogname "PHP Sobral 2026"
rapadura wp php-sobral-2026 -- option update blogdescription "O encontro PHP do sertão cearense"
```

Escolha o ícone do site no wp-admin. Envie imagens locais pela API REST
(próximo passo); `media import` e alterações em `site_icon` não são
permitidos pelo gateway.

## 8. Imagens do seu computador (API REST)

Com o login e a senha de aplicativo do passo 1:

```sh
export WP_SITE=https://php-sobral-2026.rapadura.net
export WP_AUTH="seulogin:xxxx xxxx xxxx xxxx xxxx xxxx"

curl -s -u "$WP_AUTH" \
  -H "Content-Disposition: attachment; filename=palco.png" \
  -H "Content-Type: image/png" \
  --data-binary @palco.png \
  "$WP_SITE/wp-json/wp/v2/media" | jq '{id, source_url}'
```

```text
{
  "id": 15,
  "source_url": "https://php-sobral-2026.rapadura.net/wp-content/uploads/sites/7/2026/10/palco.png"
}
```

Para colocar a imagem numa página, use o `source_url` num bloco de imagem:

```html
<!-- wp:image --><figure class="wp-block-image"><img src="https://php-sobral-2026.rapadura.net/wp-content/uploads/sites/7/2026/10/palco.png" alt="Palco do PHP Sobral"/></figure><!-- /wp:image -->
```

O espaço de upload por site é de 100 MB.

## 9. Páginas pela API REST

A mesma senha de aplicativo cria e edita páginas. Bom para agentes que
preferem HTTP e para conteúdo grande.

```sh
# listar
curl -s -u "$WP_AUTH" "$WP_SITE/wp-json/wp/v2/pages?per_page=50&_fields=id,slug,title"

# criar
curl -s -u "$WP_AUTH" -H "Content-Type: application/json" \
  -d '{"title":"Código de conduta","slug":"conduta","status":"publish","content":"<!-- wp:paragraph --><p>Respeito acima de tudo.</p><!-- /wp:paragraph -->"}' \
  "$WP_SITE/wp-json/wp/v2/pages" | jq '{id, link}'
```

```text
{
  "id": 16,
  "link": "https://php-sobral-2026.rapadura.net/conduta/"
}
```

```sh
# atualizar a página 16
curl -s -u "$WP_AUTH" -H "Content-Type: application/json" \
  -d '{"status":"draft"}' "$WP_SITE/wp-json/wp/v2/pages/16" | jq '{id, status}'
```

A senha é da sua conta no WordPress, não deste site só: vale em todo site da
rede onde você tem papel (os seus) e não tem permissão nenhuma no resto. A
referência completa é a da [API REST do WordPress](https://developer.wordpress.org/rest-api/reference/).

## 10. Trazer um co-organizador

Peça ao administrador da rede para preparar a conta verificada da pessoa
e atribuir o papel apropriado no site: `editor` para conteúdo, `author`
para os próprios posts ou `administrator` para administração do subsite.

O gateway recusa todos os comandos de gestão de usuários. Um convite do
Rapadura não transfere a propriedade do site nem atribui automaticamente
permissões no WordPress. Não compartilhe sua senha de aplicativo: ela
dá acesso a todos os sites atribuídos à sua conta.

## 11. Rascunho, despublicar e apagar

```sh
rapadura wp php-sobral-2026 -- post update 16 --post_status=draft
```

Isso mantém a página fora do ar. Para mandar para a lixeira ou apagar de
vez, use Posts ou Páginas no wp-admin; `post delete` é recusado no gateway.

## 12. Fazer backup do conteúdo

Use **Ferramentas › Exportar** no wp-admin e baixe o arquivo WXR. Ele traz
posts, páginas e referências às imagens; guarde as imagens separadamente
se precisar de um backup completo.

Para restaurar em outro site, use **Ferramentas › Importar** no wp-admin.
Se o importador não estiver disponível, peça ao administrador da rede
para habilitá-lo. Exportação e mudanças de plugins são recusadas pelo gateway.

## 13. Trocar um texto no site inteiro

Liste as páginas com `post list --post_type=page --format=json`, leia o
conteúdo com `post get <id> --field=post_content` e atualize as páginas
selecionadas com `post update <id> --post_content=...`. Revise a troca
antes de publicar. Para mudanças em todo o banco, peça ao administrador
do servidor; o gateway recusa `search-replace`.

## 14. Para agentes: saída em JSON

Com `--json` antes do `--`, a resposta separa saída, erro e código de saída:

```sh
rapadura --json wp php-sobral-2026 -- option get blogname
```

```text
{
  "host": "php-sobral-2026.rapadura.net",
  "args": [
    "option",
    "get",
    "blogname"
  ],
  "stdout": "PHP Sobral 2026\n",
  "stderr": "",
  "exit_code": 0,
  "duration": "1.2s"
}
```

Pelo MCP, a ferramenta `wp_cli` recebe os mesmos argumentos como lista:
`["option", "get", "blogname"]`.

## O que não dá, e o que fazer

| quero | o que acontece | faça assim |
|---|---|---|
| instalar um plugin ou tema | recusado | peça ao administrador; hoje só o Twenty Twenty-Five está liberado |
| `media import` | recusado pelo gateway | API REST (passo 8) |
| `post create pagina.html` | recusado, pelo mesmo motivo | `--post_content="$(cat pagina.html)"` |
| mudar o menu ou rodapé | posts internos são recusados pelo gateway | Editor do site no wp-admin (passos 5 e 6) |
| trocar a senha ou as credenciais | `user update` é recusado | `rapadura wp password` / `rapadura wp credentials` |
| mexer em outro site ou na rede | recusado | só o seu site é alcançável |

## Prompts prontos

```prompt
No site WordPress php-sobral-2026 do rapadura, substitua o texto de exemplo de todas as páginas do blueprint por conteúdo de verdade sobre o PHP Sobral 2026 (14 de novembro, Sobral, Ceará). Use a marcação de blocos do WordPress e me mostre a lista final de páginas.
```

```prompt
No php-sobral-2026, troque o item "Inscrições" do menu do topo por "Inscreva-se", acrescente um link para a página Patrocinadores e coloque a data do evento no rodapé. Confira abrindo a página inicial.
```

```prompt
Envie as fotos da pasta ./fotos para a biblioteca de mídia do php-sobral-2026 pela API REST, usando a senha de aplicativo que eu vou colar, e crie uma página "Galeria" com todas elas.
```

```prompt
Oriente-me a exportar o conteúdo de php-sobral-2026 pelo wp-admin e guardar também os arquivos de imagem.
```
