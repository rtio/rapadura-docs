# Começando

Esta página leva você do zero ao primeiro hotsite publicado. Leva uns cinco
minutos. Se preferir que o seu agente faça tudo, pule para
[Conectando seu agente](agentes.md). A CLI é necessária para agentes locais
ou de terminal; agentes no navegador podem usar o
[MCP hospedado sem instalar nada](agentes.md#3-mcp-hospedado-sem-instalar-nada).

## 1. Peça um convite

O acesso é por convite, mas você não precisa pedir à mão: na primeira vez
que entrar (passo 3), o administrador recebe um pedido para aprovar, e o
`rapadura login` responde `not_invited` até lá. Depois entre de novo. O
administrador também pode te convidar antes.

## 2. Instale a CLI

**macOS e Linux**

```sh
curl -fsSL https://agents.rapadura.net/install.sh | sh
```

O instalador coloca o binário em `~/.local/bin/rapadura` e avisa se essa
pasta ainda não está no seu `PATH`. Antes de substituir uma instalação,
confere o binário exato com o arquivo `SHA256SUMS` da versão. Para confirmar:

```sh
rapadura --version
```

### Mantendo atualizada

```sh
rapadura update --check   # o recomendado; não muda nada
rapadura update           # baixa, verifica e instala
```

<details markdown="1">
<summary>Detalhes de atualização, download manual no Windows e cabeçalhos da CLI</summary>

`rapadura update` troca só o binário da CLI: seu login e sua configuração
ficam como estão, e o binário anterior é mantido em `rapadura.previous`. Ele
baixa do host de releases para o qual a sua build foi publicada, por HTTPS, e
não instala nada que não bata com o `SHA256SUMS` da versão. Um binário
gerenciado pelo Homebrew, por um gerenciador de pacotes ou por um serviço não
é tocado e o comando diz o que rodar no lugar. Se não der para atualizar (sem
permissão de escrita, sem rede), rode o instalador acima de novo; ele faz as
mesmas verificações. Depois de atualizar, reinicie qualquer agente que rode
`rapadura mcp`.

Comandos interativos imprimem um aviso de uma linha no stderr quando há
atualização. Desligue com `rapadura update --notices=off` ou
`RAPADURA_NO_UPDATE_CHECK=1`.
Requisições online também incluem versão/plataforma no `User-Agent` e dicas
limitadas em `Rapadura-Client-Context` sem chamadas extras; veja
[Cabeçalhos da CLI e privacidade](regras.md#cabecalhos-da-cli-e-privacidade).
A telemetria opcional para comandos locais e falhas prévias vem **desligada por
padrão**: veja o esquema exato com `rapadura telemetry show`, controle com
`rapadura telemetry on|off|status` ou desative por ambiente com `DO_NOT_TRACK=1`
ou `RAPADURA_TELEMETRY=0` ([Telemetria opcional da CLI](regras.md#telemetria-opcional-da-cli)).

**Download manual (incluindo Windows).** Baixe o binário para seu sistema e
`SHA256SUMS` em <https://agents.rapadura.net/dl/>. Antes de executar, compare o
SHA-256 com a entrada do nome exato do arquivo no manifesto:

```powershell
Get-FileHash .\rapadura_windows_amd64.exe -Algorithm SHA256
```

Depois de conferir o digest, coloque o executável em uma pasta do seu PATH.

O binário e o manifesto vêm do mesmo servidor. Se você tem um digest de versão
verificado por outro canal, defina `RAPADURA_SHA256` ao executar uma cópia salva
do instalador; ele precisa corresponder ao binário da plataforma escolhida.
Isso também confere o manifesto com esse valor. Checksums sozinhos não protegem
contra um servidor comprometido que fornece os dois arquivos (ou um instalador
alterado).

</details>

## 3. Entre com o GitHub

```sh
rapadura login
```

A CLI mostra um código e o endereço `https://github.com/login/device`. Abra o
endereço, digite o código, autorize o aplicativo **rapadura**. A CLI percebe
sozinha e grava um token em `~/.config/rapadura/credentials.json` no macOS e
no Linux, ou em `%AppData%\rapadura\credentials.json` no Windows (só o seu
usuário consegue ler). Cada máquina tem o seu próprio token; ele vale 90 dias
e pode ser revogado a qualquer momento com `rapadura logout`.

Confira quem você é para o sistema:

```sh
rapadura whoami
```

### Seus sites e o acesso do agente

Cada site registra como dono o usuário que o criou. `rapadura sites list`
lista o que você pode gerenciar; `rapadura sites show <host>` mostra o dono.
Um site criado pelo agente pertence à pessoa do token dele. A concessão limita
o acesso que essa pessoa já tem. Membros comuns não podem conceder sites
alheios aos seus agentes. Com o token do agente em uso, `rapadura agent grant`
mostra seus sites e ações. Se faltar acesso, procure o dono do site ou da
plataforma. Veja a [matriz de permissões](agentes.md#dono-e-permissoes).

```prompt
Liste os sites que este agente pode gerenciar, seus donos e as ações permitidas. Não altere nada nem revele credenciais. Se faltar uma concessão, diga quem precisa concedê-la.
```

### A sua página

Abra a [página de login do Rapadura](https://agents.rapadura.net/auth/login), selecione **Continue with GitHub** e escolha a conta que recebeu o convite. Para trocar de conta depois, selecione **Switch GitHub account** no menu lateral do painel. Isso encerra a sessão atual do Rapadura. Você pode escolher outra conta ou sair sem entrar de novo. Trocar de conta apenas no github.com mantém a sessão atual do Rapadura.

Tudo sobre a sua conta está em **<https://agents.rapadura.net/me>**: entre
com a mesma conta do GitHub e veja os seus sites, cada máquina e agente
que tem um token no seu nome,
com um botão **Revoke** para cada um, o que os seus agentes fizeram e o que
a política recusou, e os pedidos que você fez com o próximo passo de cada
um. Nada ali é sobre outra pessoa. A mesma visão pela CLI é
`rapadura whoami --full`; o seu agente tem a ferramenta `whoami`.

Na primeira vez que você entra, o topo da página diz **You're in**: o seu
papel (um membro comum gerencia só os próprios hotsites estáticos), os limites
que valem para você (5 sites guardados por padrão, 500 MB de armazenamento,
100 MB por envio, 20 versões guardadas, mais vagas bônus) e o que fazer
primeiro. O `rapadura login` mostra o mesmo resumo ao terminar, e os limites
continuam na página depois.

Veja em **Overview** no painel ou com `rapadura limits` quantos apps em
contêiner sua conta pode ter. Cada app ocupa uma vaga de app e uma de site.
Uma conta `staff` pode ter zero vagas de app e ainda criar sites estáticos
até o limite de sites. O dono da plataforma não tem limite de sites nem de
apps. Confira à parte, em **Laravel apps**, a quais apps compartilhados
você tem acesso.

Em [Sites](https://agents.rapadura.net/me/sites), veja o estado, a versão,
a data da última publicação, os domínios e, quando disponível, o tamanho da
versão no ar. O título ou o endereço público alternativo que corresponde
à busca aparece até no celular. Confira esse dado antes de apagar ou
restaurar um site. Para gerenciá-lo, selecione o endereço original, mesmo
que o endereço público tenha mudado.

Em uma página estática, **Pública** ou **Privada** indica quem pode vê-la
depois da publicação. Se aparecer **Not yet published**, publique uma versão
antes de compartilhar. O link **Open live site** abre a página em outra aba
e só aparece em sites públicos que já foram publicados e não foram apagados.

Ao selecionar **Next** ou **Previous**, você vê os novos resultados e o
foco do teclado vai para o endereço do primeiro site. O leitor de tela
anuncia o intervalo exibido. O endereço da lista guarda os filtros e a
página. Você pode recarregar a lista ou voltar dos detalhes de um site
sem perder o lugar. Se mudar a busca ou um filtro, você volta à primeira
página. Se a página deixar de existir, a lista mostra a última disponível.

A página **Sites** avisa quando você atinge ou ultrapassa o limite de
sites. Você ainda pode publicar nos sites que já tem e restaurar os
apagados. Para criar outro site, você precisa de uma vaga. Um site apagado
continua ocupando a vaga até o dono da plataforma removê-lo de vez.

## 4. Publique

Tenha uma pasta com os arquivos públicos do site e um `index.html` na raiz.
Pode ser HTML escrito à mão ou a saída de um gerador (Astro, Hugo, Vite,
Jekyll, Stattic, o que for). Publique **a pasta de saída**, nunca a raiz do
repositório.

```sh
rapadura publish ./dist --site meetup-sobral --create --title "Meetup Sobral 2026"
```

- `--site` é o nome do hotsite. Um site novo é criado em `rapadura.space`:
  só o nome curto (`meetup-sobral`) vira `meetup-sobral.rapadura.space`.
  `rapadura zones` mostra as zonas e os limites que valem para você. Um site
  criado antes em outra zona mantém o endereço; use o nome completo dele.
- `--create` cria o site se ele ainda não existir.
- `--title` define o título pelo qual você pode buscar o site em **Sites**.

O **recibo** mostra a versão e a quantidade de arquivos. Toda página estática
nova começa **privada**. As atualizações mantêm o acesso atual. Os sites
públicos existentes continuam públicos.

Abra o site em [Sites](https://agents.rapadura.net/me/sites) e escolha
**Copiar link privado**. Qualquer pessoa com o link completo pode ver a página
atual sem entrar na conta e encaminhar o link. Use um navegador com JavaScript
e cookies ativados. Quando a sessão expirar, abra o link original de novo.
**Redefinir link privado** encerra as sessões de visualização de todos e
substitui o link. Quem baixou uma cópia continua com ela.

Quando quiser abrir o acesso, escolha **Tornar pública** e confira a versão e
o endereço. Qualquer pessoa poderá abrir esse endereço e ver as próximas
atualizações. Os links anteriores também abrem a página pública. A inclusão
no Explore é uma escolha separada. **Tornar privada** fecha o acesso público
e gera um novo link privado.

## 5. Atualize, volte, inspecione

```sh
rapadura publish ./dist --site meetup-sobral -m "ajuste no rodapé"   # nova versão
rapadura versions meetup-sobral                                      # histórico
rapadura rollback meetup-sobral 3                                    # volta para a versão 3
rapadura sites list                                                  # seus sites
rapadura sites show meetup-sobral                                    # detalhes de um
rapadura logs meetup-sobral -n 50                                    # últimos acessos
```

Um endereço de versão como `meetup-sobral--v1.rapadura.space` só funciona
se a página estiver pública e a versão já tiver sido pública e ainda estiver armazenada.

Use o mesmo link privado depois de editar a página ou restaurar uma versão.
Ele sempre abre a versão atual. Ao tornar a página pública, os rascunhos
anteriores continuam protegidos. Para restaurar um deles, torne a página
privada, volte à versão desejada, confira o resultado e escolha **Tornar
pública** quando quiser liberar o acesso.

Para tirar um site do ar:

```sh
rapadura sites delete meetup-sobral --yes
```

Os arquivos ficam guardados por um tempo; enquanto existirem,
`rapadura sites restore meetup-sobral` traz o site de volta. Sites apagados
continuam contando na sua cota enquanto estiverem guardados; peça ao owner
para remover um site de vez para liberar a vaga.

## 6. Em outra máquina, ou em CI

Rode `rapadura login` de novo na nova máquina. Cada uma recebe um token
próprio. Em CI ou em um agente que não pode abrir o navegador, exporte
`RAPADURA_TOKEN` com um token válido em vez de usar o arquivo de credenciais.
Nunca coloque o token em repositório, chat ou log. Um exemplo completo com
GitHub Actions está em [Receitas: sites estáticos](receitas-estaticos.md#publicar-a-cada-push-github-actions).
O token de cada máquina aparece na [sua página](#a-sua-pagina), onde você
pode revogar um que não usa mais.

## Próximos passos

- [Receitas: sites estáticos](receitas-estaticos.md): HTML puro, geradores, redirecionamentos, CI.
- [Conectando seu agente](agentes.md): para pedir tudo isso em português.
- [Galeria de receitas](/docs/pt/receitas.html): receitas iniciais com um prompt para copiar.
- [Perfil público e Explore](perfil.md): mostre os seus sites em `<handle>.rapadura.net` e no [Explore](https://rapadura.net/explore).
