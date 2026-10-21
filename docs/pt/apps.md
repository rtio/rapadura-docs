# Apps

Além dos hotsites, o rapadura roda **apps**: código seu (um app Laravel
ou PHP puro, um app Node) num contêiner só dele na VM de tenants,
alcançado em `https://<slug>.rapadura.net` como um hotsite, publicado com
o mesmo `rapadura publish` e revertido com o mesmo `rapadura rollback`. A
plataforma constrói no servidor, roda sob limites e guarda o fonte de
cada versão para voltar.

App é para a equipe; quem liga a pista é o dono. Enquanto ela está
desligada, todo comando desta página responde `apps_unavailable`.

## O que você recebe

- **Um runtime**: `php8.4` (Debian 13, PHP 8.4 FPM atrás do nginx,
  composer, node para os assets) ou `node22` (Node 22). A imagem é da
  plataforma; você manda seu fonte, nada mais.
- **Um build no servidor**: `composer install --no-dev` quando há
  `composer.json`, `npm ci && npm run build` quando o `package.json` tem o
  script `build` (php8.4); `npm ci` (ou `npm install`) e `npm run build`
  (node22). O build roda num contêiner descartável sem acesso à rede
  local, sob limites próprios de memória, CPU e tempo (10 minutos).
- **Um contêiner por versão**, iniciado ao lado do antigo, checado,
  então trocado; o antigo só para quando o novo responde. O sistema de
  arquivos é só leitura; `/data` é seu (2 GB por padrão), `/tmp` é um
  tmpfs. **Limites**: 512 MB de memória, 1 vCPU, 256 processos. Nenhuma
  capability, nenhum privilégio novo, um user namespace só dele (root lá
  dentro é ninguém aqui fora), uma rede só sua: o app de outra pessoa
  está tão longe quanto outro servidor, e a rede local é inalcançável.
- **Um ambiente** que você define com `rapadura app env`: selado no
  armazenamento do gateway, entregue ao servidor a cada deploy, nunca
  mostrado de volta.
- **Comandos agendados** (`rapadura app cron`), rodados dentro do seu
  contêiner pelos timers do servidor, com pelo menos cinco minutos entre
  eles.
- **Logs**: o que o app imprime (`rapadura app logs`), do journal do
  servidor.
- **Versões**: cada publicação guarda o fonte; `rapadura rollback` roda de
  novo a imagem guardada, ou a reconstrói do fonte se o servidor não a
  tem mais. `rapadura versions` lista.

Ainda não: domínios próprios em apps, um servidor de banco (o SQLite em
`/data` é o padrão; um MariaDB ao lado é decisão do dono, depois), mais de
3 apps por pessoa (o dono aumenta), prévias por versão.

## Criar e publicar

```sh
rapadura app create agenda --runtime php8.4
rapadura publish ./agenda --site agenda
```

Ou de uma vez: `rapadura publish ./agenda --site agenda --create --runtime
php8.4`. O recibo diz quanto o build levou, quando o contêiner ficou
saudável e quanto durou a troca:

```text
Agenda is live at https://agenda.rapadura.net (version 1).
  live: https://agenda.rapadura.net
  version: 1 (212 files, 0.9 MB)
  build: 41.3s on the tenants VM, healthy after 1830 ms, switched in 620 ms
```

O que viaja: sua árvore sem `.git`, `node_modules`, `vendor`, `.env*`,
chaves e arquivos de credenciais (esses são recusados de cara: veja
[Regras e limites](regras.md)). `vendor/` e `node_modules/` voltam do
build.

### php8.4 e Laravel

Seu `public/` é a raiz do site (ou a árvore inteira, sem ele). Um app
Laravel recebe, no build, `storage/` e `bootstrap/cache` ligados a `/data`
(a imagem é só leitura), e na partida os diretórios criados,
`DB_CONNECTION=sqlite` com `DB_DATABASE=/data/database.sqlite` a menos
que seu ambiente diga outra coisa, `LOG_CHANNEL=stderr` (para o `app logs`
ter os logs), cache e sessões em arquivo, `QUEUE_CONNECTION=sync`, e `php
artisan migrate --force` quando `database/migrations` existe (defina
`RAPADURA_MIGRATE=0` no ambiente para impedir). Defina `APP_KEY` e
`APP_URL` com `rapadura app env` antes da primeira visita:

```sh
rapadura app env set agenda APP_URL=https://agenda.rapadura.net
php artisan key:generate --show | sed 's/^/APP_KEY=/' | cut -d= -f2- | rapadura app env set agenda APP_KEY
```

### node22

`npm start` (ou `node server.js`, `index.js`, `app.js`) com `PORT=8080`,
`NODE_ENV=production` e `DATA_DIR=/data`. Escute em `process.env.PORT`.

## Ambiente

```sh
rapadura app env list agenda
rapadura app env set agenda MAIL_HOST=smtp.example.org      # configuração, na linha de comando
rapadura app env set agenda MAIL_PASSWORD                   # um segredo: pedido no terminal, sem eco
pass show smtp | rapadura app env set agenda MAIL_PASSWORD  # ou por pipe
rapadura app env unset agenda MAIL_PASSWORD
```

Cada mudança é selada com uma chave que só o gateway tem, entregue ao
servidor com o ambiente inteiro, e **aplicada na hora** quando há uma
versão no ar: a mesma versão roda de novo num contêiner novo com o
arquivo novo, pela mesma checagem e troca. Ninguém, por comando ou
ferramenta nenhuma, lê um valor de volta: `env list` mostra quem definiu
cada chave, quando, e os 12 primeiros dígitos hex do SHA-256 do valor, o
bastante para conferir "é o que eu colei" com `sha256sum`. Um agente pode
definir configuração; para uma senha ou um token, rode `env set CHAVE`
você mesmo, assim o valor nunca entra na conversa do agente.

Chaves são `A-Z`, dígitos e `_`; um valor é uma linha de até 4 KiB (um
certificado vai em base64). No máximo 100 chaves.

## Comandos agendados

```sh
rapadura app cron set agenda schedule "every 5m" -- php artisan schedule:run
rapadura app cron set agenda report "daily at 03:30" -- php artisan report:send
rapadura app cron list agenda
rapadura app cron unset agenda report
```

Agendas: `hourly`, `daily`, `weekly`, `every Nm` (N de 5 a 1440), `every
Nh` (1 a 24), `daily at HH:MM`. O comando roda dentro do contêiner que
está no ar, como o usuário do app, com limite de dez minutos; no máximo
10 tarefas. O agendador de um app Laravel é a primeira tarefa acima.

## Logs, versões, voltar, apagar

```sh
rapadura app logs agenda -n 200     # o que o contêiner imprimiu, o mais novo por último
rapadura versions agenda
rapadura rollback agenda 1
rapadura sites delete agenda --yes  # parado no servidor, uma página 410 no endereço, tudo guardado
rapadura sites restore agenda       # a última versão no ar volta a rodar
```

Um app apagado guarda versões, ambiente e `/data` até o dono expurgar
(`rapadura admin purge-site`), o que remove as imagens e os dados de vez.
Apps apagados contam nos seus 3.

## Limites

O dono pode aumentar os limites de um app dentro do teto do servidor (4
GB, 4 vCPU, 20 GB, 1024 processos); valem a partir da próxima publicação
ou rollback:

```sh
rapadura app caps agenda --memory 1024 --cpus 2 --disk 4096
```

## Agentes

As ferramentas MCP espelham a CLI: `create_app`, `publish_site` (com
`runtime` ao criar), `list_app_env`, `set_app_env`, `unset_app_env`,
`list_app_cron`, `set_app_cron`, e as ferramentas de hotsite
`list_versions`, `rollback_site`, `site_logs`, `delete_site`,
`restore_site` num app. `list_zones` diz se a pista está ligada
(`apps.enabled`) e quais runtimes existem.
