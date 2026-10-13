# Sites WordPress

Além dos hotsites estáticos, o rapadura cria **sites WordPress** dentro do
multisite de `rapadura.net`. Serve para quem prefere editar conteúdo no
WordPress, ou para o agente montar o site pela API REST e pelo `wp-cli`.

Cada site é um **subsite** `nome.rapadura.net`. Sua conta do WordPress pode
administrar os sites atribuídos a você. O tema e os plugins disponíveis são
os que o administrador liberou na rede; hoje o tema é Twenty Twenty-Five.

Veja [Receitas: WordPress](receitas-wordpress.md) para conteúdo, menus,
rodapé e imagens com a política atual do gateway e o wp-admin.

## Criar

```sh
rapadura wp blueprints
rapadura wp create meetup-sobral --blueprint event --title "Meetup Sobral" --email voce@exemplo.com
```

- `--blueprint`: `blank` (só o site), `event` (início, programação,
  palestrantes, local, inscrições), `meetup`, `course`. As páginas vêm com
  texto de exemplo para o agente substituir. Fora o `blank`, o blueprint
  também monta o menu do topo e o rodapé e apaga a "Sample Page" e o
  "Hello world!" do WordPress.
- `--email`: necessário só na primeira vez. Vira o e-mail da sua conta no
  WordPress e fica guardado.

A resposta traz o endereço, o endereço do `wp-admin`, seu login no WordPress
e uma **senha de aplicativo** mostrada uma única vez. Ela dá ao agente acesso
à API REST como seu usuário em **todos os sites da rede aos quais esse usuário
tem acesso**, incluindo sites atribuídos depois. Escolher um site ao gerar
a credencial não limita seu escopo. Guarde como um token; se vazar, revogue
no perfil do WordPress.

## Editar pela API REST

Com o login e a senha de aplicativo, qualquer cliente HTTP funciona:

```sh
curl -u "seulogin:xxxx xxxx xxxx xxxx xxxx xxxx" \
  https://meetup-sobral.rapadura.net/wp-json/wp/v2/pages
```

Para criar páginas, enviar imagens ou montar menus, mude o endpoint. A
documentação da API é a do WordPress. O WordPress verifica as permissões do
usuário em cada requisição. Não entregue essa credencial a um agente que
deveria acessar apenas um dos seus sites.

## Editar pelo wp-cli

O gateway aceita um conjunto pequeno de comandos validados depois de `--`,
com o site e o usuário do WordPress verificados. Escreva primeiro o comando
e subcomando, depois os argumentos posicionais e, por último, as opções no
formato `--nome=valor`. Não passe `--url`, `--path` nem `--user`; o gateway define.

```sh
rapadura wp meetup-sobral -- post list --post_type=page --format=json
rapadura wp meetup-sobral -- post create --post_type=page --post_title="Patrocínio" --post_status=publish
rapadura wp meetup-sobral -- post update 4 --post_content="$(cat programacao.html)"
rapadura wp meetup-sobral -- option update blogdescription "Comunidade PHP do Ceará"
rapadura wp meetup-sobral -- plugin list --format=json
```

Com `--json` você recebe `stdout`, `stderr` e `exit_code` separados. Comandos
que falham retornam um erro genérico para não expor credenciais na saída do helper.

### O que é permitido

- `post list`, `post get`, `post create`, `post update`, com campos e opções
  restritos. A criação aceita os tipos `post` e `page`; entrada por arquivo,
  metadados arbitrários, troca de autor e opções arbitrárias de consulta são recusados.
- `option get` e `option update` apenas para `blogname` e `blogdescription`.
- Inspeção de `plugin` e `theme`: `list`, `get`, `status`, `is-active`,
  `is-installed`.

Todo o resto, incluindo opções desconhecidas ou formatos alternativos, é
recusado. Gestão de usuários, configurações de rede/site, ativação/desativação
de plugins e temas, importações, exportações, operações de cache e search-replace não
estão disponíveis pelo gateway. Use a API REST ou o wp-admin para operações
de conteúdo suportadas; peça mudanças na rede ao administrador do servidor.
A configuração antiga de plugins permitidos não libera mudanças de plugins
pelo gateway.

## Entrar no wp-admin

Sua conta no WordPress nasce sem senha conhecida. Para entrar pelo
navegador:

```sh
rapadura wp password meetup-sobral
```

Mostra uma senha nova uma única vez. Ela vale para o seu usuário em toda a
rede (você só tem acesso aos seus sites). Troque no perfil se quiser.

## Credenciais novas

```sh
rapadura wp credentials meetup-sobral
```

Gera outra senha de aplicativo para seu usuário da rede, com acesso a todos
os sites disponíveis para ele. As antigas continuam valendo até você
revogar no perfil do WordPress. Sair do Rapadura ou revogar um token do
Rapadura não revoga as senhas de aplicativo do WordPress.


## Tirar do ar

```sh
rapadura sites delete meetup-sobral --yes
```

O site é **arquivado**, não apagado: visitantes veem um aviso, o conteúdo
fica guardado e `rapadura sites restore meetup-sobral` traz tudo de volta.
O site guardado continua contando na cota até um owner removê-lo de vez.

## Limites e cuidados

- Sites WordPress não têm versões nem `rollback`; o histórico é o do próprio
  WordPress (revisões).
- O espaço de upload por site é o da rede (hoje 100 MB).
- Só o domínio `rapadura.net` por enquanto. Domínio próprio e
  `phpcomrapadura.org` para sites WordPress vêm depois, com aprovação.
- O registro de auditoria inclui apenas metadados seguros da operação.
  Valores dos argumentos e senhas são omitidos. Não coloque credenciais em
  argumentos de comandos, chats ou logs compartilhados.
