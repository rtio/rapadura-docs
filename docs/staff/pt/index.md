# Visão geral da documentação da equipe

> **Guias públicos para recursos da equipe.** Qualquer pessoa pode ler esta
> seção. Executar as operações descritas continua exigindo o acesso de equipe
> ou organizador e as concessões do agente correspondentes. Os guias para
> membros ficam em [/docs/](/docs/).

Como organizador (equipe da organização), a sua conta reúne tudo o que um
membro convidado pode fazer, mais uma cota maior de projetos e as trilhas de
equipe abaixo. A administração do cluster e os runbooks do dono da plataforma
(`rapadurad`, `docs/en/admin.md` e `docs/operations/*`) permanecem no
repositório, separados da documentação da equipe.

Para usar sua conta da equipe no navegador, abra a [página de login](https://agents.rapadura.net/auth/login), selecione **Continue with GitHub** e escolha a conta que tem acesso de organizador. Se o painel mostrar sua conta pessoal, selecione **Switch GitHub account** no menu lateral antes de entrar de novo.

Novas páginas estáticas começam privadas, inclusive as criadas por assistentes.
Abra a página em [Sites](https://agents.rapadura.net/me/sites) e escolha
**Copiar link privado**. Qualquer pessoa com o link pode acessar a página sem
entrar na conta e encaminhar o link. Ele acompanha as atualizações e as
restaurações. Escolha **Tornar pública** para liberar a versão atual e as
próximas atualizações para todos. Os apps da equipe e os sites públicos
existentes mantêm o acesso anterior.

## Cotas e padrões de organizador

Valores de produção em vigor para uma conta de organizador (`rapadura limits`
mostra os seus números exatos):

| o quê | membro | organizador (equipe) |
|---|---|---|
| projetos guardados (sites e apps juntos, apagados inclusive) | 5 (`RAPADURA_MAX_SITES=5`) | **10** (`RAPADURA_ORGANIZER_MAX_SITES=10`) |
| vagas bônus de projeto | +1 na primeira publicação, até +3 por convites aceitos | igual (+1 na primeira publicação, até +3 por convites) |
| apps em contêiner (`kind app`) | desabilitado (`apps_allowed: false`) | **1** por padrão (`RAPADURA_APPS_MAX_PER_USER=1`) |
| limites padrão por app | — | 512 MB RAM, 1 vCPU, 2048 MB de disco em `/data`, 256 processos |
| armazenamento por pessoa | 500 MB (`RAPADURA_MAX_BYTES_PER_USER_MB=500`) | 500 MB (o dono pode ajustar por conta) |
| tamanho máximo do envio / arquivo | 100 MB (`RAPADURA_MAX_ARCHIVE_MB=100`) | 100 MB |
| site Laravel da comunidade (`suite`) | sem acesso | liberado por app pelo dono |

O dono da plataforma não tem limite de contagem de projetos ou apps (os
limites de bytes, arquivos e taxa continuam valendo).

## Guias nesta seção

- [Apps](apps.md): criar e publicar contêineres PHP 8.4, Laravel ou Node 22
  no **runtime Kubernetes de tenants**, gerenciar variáveis e segredos,
  agendar comandos cron, ler logs, voltar versão e revisar ou aprovar
  mudanças propostas por agentes.
- [Site Laravel da comunidade](laravel.md): rodar comandos do
  `rapadura artisan` dentro da política no `suite` (`https://phpcomrapadura.org`)
  e propor alterações de ambiente com aprovação do dono.
- [Operações e chaves de requisição (EN)](../en/operations.md): estados de
  operação (`awaiting_approval`, `queued`, `running`, `succeeded`, `failed`,
  `cancelled`, `needs_attention`), builds `held`, tentativas seguras com
  `Idempotency-Key` / `request_key` e cancelamento.
- [Planos (EN)](../en/plans.md): prever planos exatos (`rapadura plan` /
  `plan_change`), aprovações ligadas ao digest, `stale_approval`, promoção de
  imagem e estados de revisão.
- [Serviços das receitas](receitas-servicos.md): configuração, permissões e
  limites operacionais de formulários de contato e salas de trivia
  experimentais.
- [Referência da CLI da equipe (EN)](../cli/rapadura.md): referência gerada
  de `rapadura app`, `rapadura artisan`, `rapadura ops`, `rapadura plan` e
  `rapadura approvals`.

## Prompts para agentes da equipe

Combine a habilidade pública em `/skill.md` com
`https://agents.rapadura.net/docs/staff/skill.md`. Não é preciso enviar
um token para ler os guias; operar os recursos da equipe continua exigindo
o acesso correspondente.

```prompt
Confira os meus limites no Rapadura, a minha cota de apps e quais apps Laravel compartilhados eu posso operar (show_limits, list_zones, list_apps, list_approvals). Informe o uso atual, os limites e eventuais aprovações pendentes. Apenas leitura: não altere nada nem revele credenciais ou segredos. Se apps_allowed for false, algum app estiver indisponível ou faltar concessão, pare e me diga qual permissão ou acesso de organizador preciso pedir ao dono da plataforma.
```

```prompt
Confira a saúde do site da comunidade (suite) usando apenas comandos somente leitura do rapadura artisan (about e migrate:status): mostre o resumo do ambiente, se o modo de manutenção está ligado e se há alguma migration pendente. Não altere configuração, não mude o modo de manutenção, não rode migrations, não mexa em outros apps nem revele segredos. Se o acesso for negado (not_found ou grant_denied) ou retornar artisan_unavailable, pare e me diga que o dono da plataforma precisa conceder acesso ou verificar o serviço.
```

```prompt
Planeje a publicação de ./agenda como um app php8.4 chamado agenda no Rapadura. Confira a concessão deste agente, meus limites de apps e se será necessária aprovação, e informe o plano sem criar o app nem enviar nenhum arquivo. Não peça segredos, não decida aprovações nem mexa em outro app. Se faltar concessão, minha cota de apps estiver cheia ou ./agenda contiver arquivos proibidos, pare e me diga o que eu ou o dono da plataforma precisamos corrigir ou conceder antes de eu confirmar uma publicação.
```
