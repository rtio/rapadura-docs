# Regras e limites

## O que pode ir num hotsite

Arquivos estáticos: HTML, CSS, JavaScript, imagens, fontes, PDF, JSON. O site
é servido como está, com cache de uma semana para arquivos de mídia e código.
Um `404.html` na raiz vira a página de erro.

**Redirecionamentos.** Um arquivo `_redirects` na raiz, uma regra por linha,
`origem destino [301|302]`. Só caminhos exatos, sem curingas:

```
/2019/   /                                   301
/        https://www.sympla.com.br/evento    302
```

O arquivo em si nunca é servido. Linhas inválidas recusam a publicação com a
lista do que está errado.

**Nada roda no servidor.** Arquivos `.php`, `.cgi`, `.py`, `.sh` e similares
são recusados na hora do upload, e mesmo que um passasse, o servidor responde
404 para eles. Isso é de propósito: hotsites de membros são estritamente
estáticos. Se o seu projeto precisa de código no servidor ou banco de dados,
gere uma saída estática (HTML/CSS/JS) ou hospede o backend em outro lugar.
(Apps em contêiner são exclusivos da equipe e organizadores da organização.)

**Segredos são recusados.** `.env`, chaves (`.pem`, `.key`, `id_rsa`), pastas
`.ssh`/`.aws`, `wp-config.php` e parecidos barram a publicação inteira, com a
lista do que foi encontrado. A solução é publicar só a pasta de saída do
build, nunca a raiz do repositório.

Pastas de ruído (`.git`, `node_modules`, `.cache`, `vendor`) são ignoradas em
silêncio.

## Nomes

- Um hotsite é `nome.zona`. Sites novos são criados em `rapadura.space`;
  sites criados antes em `rapadura.net` ou `phpcomrapadura.org` mantêm o
  endereço. `rapadura zones` mostra as zonas.
- O nome tem de 1 a 63 caracteres: letras minúsculas, dígitos e hifens
  simples. Nada de `--`, acento ou ponto.
- Nomes reservados (`www`, `mail`, `panel`, `agents`, `api`, `blog`, `admin`,
  entre outros) e nomes já usados por outro site no servidor são recusados.
  Isso inclui os sites da própria comunidade e os serviços da plataforma,
  que não são hotsites (`esquemasdeyoung.com.br`,
  `sidequest.rapadura.net`, `stats.rapadura.net` e parecidos): o
  administrador mantém essa lista no servidor.
- Um nome apagado recentemente fica reservado para restauração; escolha outro.

**Domínio próprio.** Um hotsite estático também pode responder por um
domínio seu, como `www.meuevento.com.br`. Peça com
`rapadura domain add <site> <domínio>` (ou a ferramenta `request_domain`): o
pedido fica pendente até o owner aprovar, e a resposta diz qual registro
criar no DNS (um `A` apontando para o edge). Depois da aprovação, o
certificado sai sozinho na primeira visita. `rapadura domain list` e
`rapadura domain remove` não precisam de aprovação. Vale só para sites
estáticos por enquanto. São recusados nomes dentro de `rapadura.space`,
`rapadura.net` ou `phpcomrapadura.org` (isso é um site, não um domínio), nomes já usados por
outro site no servidor e qualquer coisa além de letras minúsculas, dígitos,
hifens e pontos.

## Limites

| o quê | limite de membro |
|---|---|
| sites guardados por membro (incluindo os apagados até remoção definitiva) | **5** (`+1` após a primeira publicação, até `+3` convidando pessoas novas que entram) |
| tamanho máximo do arquivo/envio por publicação | **100 MB** |
| tamanho máximo por arquivo | **100 MB** |
| arquivos por site | **20.000** |
| versões guardadas por site | **20** (as mais antigas são apagadas, a versão no ar nunca) |
| armazenamento total por pessoa | **500 MB** somando todas as versões guardadas em disco, sites apagados inclusive |
| disco livre que o servidor preserva | 10 GB: uma publicação que avançaria sobre ele é recusada, nada muda |

`rapadura zones` e `rapadura limits` mostram os valores em vigor para a sua
conta; `rapadura whoami --full` e a página `/me` mostram quanto do seu
armazenamento está em uso. Precisa de mais? Fale com o administrador.

### Ganhando vagas extras de sites

Duas ações somam vagas bônus ao seu limite de sites:

- **Publicar o seu primeiro site.** `+1` vaga extra, uma vez. Publicar de
  novo, voltar versão ou restaurar não rende mais nada.
- **Convidar alguém que depois entra.** `rapadura invite <login-do-github>`
  registra o convite; quando essa pessoa entra no Rapadura você ganha `+1`
  vaga, até o teto de **`+3` vagas bônus**. Enviar o convite não rende nada
  sozinho, e não dá acesso à pessoa: ela entra pela organização como qualquer
  um. Um login que já tem conta, o seu próprio, ou um que outra pessoa
  convidou antes é recusado, e cada pessoa nova conta uma vez.
  `rapadura invite --list` mostra os convites que ainda esperam e
  `rapadura invite --withdraw <login>` retira um.

Essas vagas ampliam só a contagem de sites guardados. O seu papel, o
orçamento de armazenamento e as permissões dos seus agentes continuam os
mesmos. `rapadura limits` mostra a base, o que você ganhou e o que está
esperando.

Tirar um site do ar mantém os arquivos e a vaga na cota, e os bytes dele
continuam contando no seu armazenamento. O administrador precisa removê-lo
definitivamente antes de essa vaga e esses bytes ficarem disponíveis de novo.

O servidor é compartilhado, então publicar também tem ritmo: uma publicação
ou volta por vez em cada site (uma segunda é recusada com
`publish_in_progress`; tente de novo quando a primeira terminar), e só um
par de uploads é descompactado ao mesmo tempo no servidor inteiro; os
outros esperam a vez em vez de falhar.

## Segurança e acesso

- Ninguém recebe SSH, painel ou senha de servidor. Só a CLI.
- Login é pelo GitHub, por convite. Cada máquina ganha um token próprio,
  guardado em `~/.config/rapadura/credentials.json` com permissão `0600`.
- Depois de vinculada, a conta é identificada pelo ID numérico do GitHub.
  Registrar o antigo nome de outra pessoa não dá acesso à conta dela.
- Tokens expiram em 90 dias e podem ser revogados a qualquer hora
  (`rapadura logout` revoga o da máquina atual).
- Você só enxerga e altera os seus sites. O administrador enxerga todos.
- Toda ação fica no registro de auditoria: quem, o quê, em qual site, quando.
- **Nunca** cole o seu token em chat, commit, issue ou log. Se vazou, revogue.

### Cabeçalhos da CLI e privacidade

As requisições que a CLI, o atualizador e o servidor MCP local já fazem enviam
o `User-Agent` com plataforma e versão além de dicas limitadas no cabeçalho
`Rapadura-Client-Context`:

- `User-Agent`: `rapadura-cli/<versão> (<os>/<arch>)`,
  `rapadura-mcp/<versão> (<os>/<arch>)` e
  `rapadura-cli-update/<versão> (<os>/<arch>)`.
- `Rapadura-Client-Context`: dicas em lista fechada `fmt=human|json`,
  `env=tty|pipe|ci` e, para `rapadura mcp`,
  `host=claude-desktop|claude-code|cursor|other`.

Esses sinais são estritamente passivos:

- Comandos offline não fazem nenhuma requisição de rede, e comandos online
  nunca disparam chamadas extras além da requisição ao gateway que já iriam
  fazer (a menos que você ative explicitamente a telemetria opcional abaixo).
- Nenhum token, login, hostname, caminho de arquivo, argumento de comando ou
  identificador persistente de dispositivo é enviado ou armazenado.
- O gateway normaliza todo valor de `User-Agent` e `Rapadura-Client-Context`
  contra listas fechadas (`other`/`unknown` para qualquer valor inesperado)
  antes de registrar métricas ou logs HTTP.

### Telemetria opcional da CLI

Para medir falhas que nunca chegam a uma rota autenticada—como comandos locais
(`rapadura recipe form export`, `rapadura plan`, `--help`), erros prévios de
`rapadura update` ou empacotamento de arquivo e falhas de inicialização do
`rapadura mcp`—a CLI oferece telemetria opcional (Tier 2).

- **Desligada por padrão.** Nenhum evento Tier 2 é enviado a menos que você
  execute explicitamente `rapadura telemetry on`.
- **Controles.** `rapadura telemetry status` mostra o estado atual,
  `rapadura telemetry off` desliga e `rapadura telemetry show` imprime o
  esquema exato e um exemplo concreto do JSON antes da decisão.
- **Variáveis de ambiente com prioridade máxima.** Definir `DO_NOT_TRACK=1` ou
  `RAPADURA_TELEMETRY=0` desativa a telemetria imediatamente e prevalece sobre
  qualquer preferência salva por `rapadura telemetry on`.
- **Envio sem bloqueio.** Quando ativada, ao final do comando a CLI envia um
  único `POST /v1/telemetry/cli` sem autenticação, sem cookies ou tokens, com
  timeout curto (`<= 500ms`), sem retentativas e sem mensagens de erro em falha
  de rede. Os subcomandos de `rapadura telemetry` nunca enviam eventos.
- **Apenas campos em lista fechada.** Cada evento contém somente `version`,
  `goos`, `goarch`, `channel` (`cli`, `mcp-local`, `cli-update`), `command`
  grosso, `outcome` (`ok`, `update_permission`, `update_package_managed`,
  `update_checksum`, `update_network`, `update_metadata`, `update_dev`,
  `update_failed`, `archive_forbidden`, `archive_too_large`, `archive_invalid`,
  `unauthorized`, `invalid_flags`, `mcp_startup_failed`, `pdf_helper_missing`,
  `pdf_check_failed`, `export_failed`, `cancelled`, `error`), `env`
  (`tty|pipe|ci`), `fmt` (`human|json`) e `duration_bucket`
  (`lt_100ms|100ms_1s|1s_10s|gt_10s`).
- **Campos proibidos.** Identificadores persistentes de dispositivo/máquina,
  argumentos ou flags brutos, caminhos de arquivo, slugs ou hostnames, remotes
  git, nomes de usuário, variáveis de ambiente, mensagens de erro ou stack
  traces brutos, tokens e correlação por IP nunca são enviados, registrados em
  log ou armazenados. O gateway recusa campos desconhecidos ou fora da lista e
  mantém apenas contadores agregados no Prometheus.

## Versões e volta

Cada publicação é uma versão imutável, numerada a partir de 1. A troca de
versão é atômica: ou o site inteiro muda, ou nada muda. Antes de dizer que
deu certo, o gateway valida a configuração, recarrega o servidor e confere
que a nova versão está realmente sendo servida. Se qualquer etapa falhar, a
versão anterior continua no ar e o erro volta para você.

Cada versão mantida também responde no próprio endereço,
`https://<nome>--v<n>.<zona>` (aparece no recibo e em `rapadura versions`),
para comparar versões ou mostrar uma que já não está no ar.
