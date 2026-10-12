# Sites WordPress

Além dos hotsites estáticos, o rapadura cria **sites WordPress** dentro do
multisite de `rapadura.net`. Serve para quem prefere editar conteúdo no
WordPress, ou para o agente montar o site pela API REST e pelo `wp-cli`.

Cada site é um **subsite** `nome.rapadura.net`. Você é administrador só dele.
O tema e os plugins disponíveis são os que o administrador liberou na rede.

## Criar

```sh
rapadura wp blueprints
rapadura wp create meetup-sobral --blueprint event --title "Meetup Sobral" --email voce@exemplo.com
```

- `--blueprint`: `blank` (só o site), `event` (início, programação,
  palestrantes, local, inscrições), `meetup`, `course`. As páginas vêm com
  texto de exemplo para o agente substituir.
- `--email`: necessário só na primeira vez. Vira o e-mail da sua conta no
  WordPress e fica guardado.

A resposta traz o endereço, o endereço do `wp-admin`, o seu login no
WordPress (derivado do GitHub, só letras e dígitos) e uma **senha de
aplicativo** mostrada uma única vez. Ela dá ao seu agente acesso à API REST
como você, **só nesse site**. Guarde como um token; se vazar, revogue no
perfil do WordPress.

## Editar pela API REST

Com o login e a senha de aplicativo, qualquer cliente HTTP funciona:

```sh
curl -u "seulogin:xxxx xxxx xxxx xxxx xxxx xxxx" \
  https://meetup-sobral.rapadura.net/wp-json/wp/v2/pages
```

Para criar páginas, enviar imagens, montar menus, mude o endpoint. A
documentação da API é a do WordPress mesmo. A mesma senha não funciona nos
outros sites da rede: dá `403`.

## Editar pelo wp-cli

Tudo depois de `--` vai para o `wp-cli`, já preso ao seu site e ao seu
usuário. Não passe `--url`, `--path` nem `--user`; o gateway define.

```sh
rapadura wp meetup-sobral -- post list --post_type=page --format=json
rapadura wp meetup-sobral -- post create --post_type=page --post_title="Patrocínio" --post_status=publish
rapadura wp meetup-sobral -- option update blogdescription "Comunidade PHP do Ceará"
rapadura wp meetup-sobral -- menu create principal
rapadura wp meetup-sobral -- media import ./banner.png --title="Banner"   # o arquivo precisa estar no servidor; prefira a REST para upload
rapadura wp meetup-sobral -- cache flush
```

A saída e o código de saída são os do `wp-cli`. Com `--json` você recebe
`stdout`, `stderr` e `exit_code` separados.

### O que é permitido

Comandos liberados por padrão: `post`, `post-type`, `term`, `taxonomy`,
`menu`, `media`, `comment`, `widget`, `sidebar`, `option`, `transient`,
`cron`, `rewrite`, `cache`, `embed`, `search-replace` (só nas tabelas do
site), `export`, `import`, `help`, e partes de `user` (listar, criar, papéis
no seu site), `plugin` (listar, ativar, desativar), `theme` (listar, ativar)
e `site` (`option`, `meta`).

Recusados sempre, com explicação: `eval`, `eval-file`, `shell`, `db`,
`config`, `core`, `network`, `super-admin`, `language`, `maintenance-mode`,
`package`, `scaffold`, instalação ou remoção de plugins e temas, exclusão de
usuários, e as flags `--network`, `--all-tables`, `--url`, `--path`,
`--user`, `--require`, `--exec`, `--ssh`. Comando que não está na lista é
recusado até o administrador liberar.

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

Gera outra senha de aplicativo. As antigas continuam valendo até você
revogar no perfil do WordPress.

## Tirar do ar

```sh
rapadura sites delete meetup-sobral --yes
```

O site é **arquivado**, não apagado: visitantes veem um aviso, o conteúdo
fica guardado e o administrador pode restaurar.

## Limites e cuidados

- Sites WordPress não têm versões nem `rollback`; o histórico é o do próprio
  WordPress (revisões).
- O espaço de upload por site é o da rede (hoje 100 MB).
- Só o domínio `rapadura.net` por enquanto. Domínio próprio e
  `phpcomrapadura.org` para sites WordPress vêm depois, com aprovação.
- Toda chamada ao `wp-cli` fica no registro de auditoria com o comando
  completo. Não passe segredos em argumentos.
