<section class="member-home l l-pt" lang="pt-BR">
<div class="hero">
<div class="intro">
<h1>Peça ao seu agente. O site vai ao ar.</h1>
<p class="lede">O rapadura é a rede de hospedagem da comunidade tech: hotsites em <code>rapadura.space</code>, um perfil público para cada membro e o Explore para descobrir o que a comunidade publica. Você pede ao agente de IA que já usa; ele publica, guarda cada versão e devolve o endereço com HTTPS.</p>
</div>
<figure class="prompt hero-prompt">
<figcaption><span>Cole no seu agente para começar</span></figcaption>
<pre><code class="prompt-text">Configure o rapadura para este agente seguindo https://agents.rapadura.net/docs/setup.md. Peça minha confirmação antes de instalar a CLI ou editar qualquer arquivo de configuração local, e mantenha todos os outros servidores MCP e configurações intactos.

Não crie, publique nem altere sites, e nunca imprima ou me peça para colar um token ou credencial.

Pare para eu concluir o login no GitHub ou a aprovação do conector MCP hospedado; se a conta responder not_invited, pare e avise para aguardar a aprovação do administrador. Ao terminar, confirme com whoami e liste meus sites com os endereços, ou diga que ainda não tenho nenhum.</code></pre>
</figure>
<div class="setup-paths">
<p>O acesso é por convite: na primeira vez que você entra com o GitHub, o administrador recebe o pedido.</p>
<nav aria-label="Guias para começar"><a href="pt/agentes.html">Configure o agente</a> <a href="pt/comecando.html">Use só o terminal</a> <a href="pt/busca.html">Buscar na documentação</a></nav>
</div>
</div>

<section class="compatibility">
<div>
<h2>Funciona com qualquer agente</h2>
<p>Se o agente roda comandos no terminal, ele usa a CLI do rapadura. Se fala MCP, ele se conecta direto, no seu computador ou pela web com login do GitHub. Isso cobre os agentes de uso comum e qualquer outro que siga o protocolo.</p>
</div>
<ul class="agents">
<li><img src="assets/agents/claudecode-color.svg" alt="" width="36" height="36"><span>Claude Code</span></li>
<li><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>claude.ai</span></li>
<li><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>Claude Desktop</span></li>
<li><img src="assets/agents/cursor.svg" alt="" width="36" height="36"><span>Cursor</span></li>
<li><img src="assets/agents/codex-color.svg" alt="" width="36" height="36"><span>Codex</span></li>
<li><img src="assets/agents/vscode.svg" alt="" width="36" height="36"><span>VS Code</span></li>
<li><img src="assets/agents/geminicli-color.svg" alt="" width="36" height="36"><span>Gemini CLI</span></li>
<li><img src="assets/agents/windsurf.svg" alt="" width="36" height="36"><span>Windsurf</span></li>
<li><img src="assets/agents/zed.svg" alt="" width="36" height="36"><span>Zed</span></li>
<li><img src="assets/agents/mcp.svg" alt="" width="36" height="36"><span>qualquer cliente MCP</span></li>
</ul>
</section>

<h2>O que pedir</h2>
<div class="lanes">
<div>
<h3>Um hotsite</h3>
<p>HTML puro ou a saída de qualquer gerador, em <code>nome.rapadura.space</code>. Cada publicação é uma versão com endereço próprio (<code>nome--v1.rapadura.space</code>); voltar é um comando.</p>
<p class="ask">“Crie um hotsite para o PHP Sobral 2026 e publique no rapadura como php-sobral-2026.”</p>
<p><a href="pt/receitas-estaticos.html">Receitas: sites estáticos</a></p>
</div>
<div>
<h3>Uma receita pronta</h3>
<p>A galeria traz receitas iniciais (57 no lançamento): currículo, página de evento, link na bio, formulário de contato e mais. Escolha uma, copie o prompt e o agente monta o site.</p>
<p class="ask">“Use a receita de currículo do rapadura para montar o meu site.”</p>
<p><a href="/docs/pt/receitas.html">Galeria de receitas</a></p>
</div>
<div>
<h3>Seu perfil e o Explore</h3>
<p>Ligue o seu perfil público em <code>handle.rapadura.net</code>, escolha os projetos que aparecem nele e inscreva os que quiser no Explore, em <a href="https://rapadura.net/explore">rapadura.net/explore</a>.</p>
<p class="ask">“Ligue o meu perfil público no rapadura e coloque o meu hotsite no Explore.”</p>
<p><a href="pt/perfil.html">Perfil público e Explore</a></p>
</div>
</div>
<p class="staff-note">Para organizadores e equipe da organização, recursos adicionais (apps em contêiner e o site Laravel da comunidade) ficam na documentação pública da equipe em <a href="/docs/staff/">/docs/staff/</a>. Esses recursos não fazem parte de uma conta de membro.</p>

<h2>Prefere o terminal</h2>
<div class="terminal">
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh
rapadura login
rapadura publish ./site --site meetup-sobral --create</code></pre>
<p>O passo a passo está em <a href="pt/comecando.html">Começando</a>, e o resto da documentação em <a href="pt/index.html">Início</a>. Para agentes: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, a <a href="agents.html">referência para agentes</a> e os <a href="errors.html">códigos de erro</a>.</p>
</div>
</section>

<section class="member-home l l-en" lang="en">
<div class="hero">
<div class="intro">
<h1>Ask your agent. The site goes live.</h1>
<p class="lede">rapadura is a community hosting network for the tech community: hotsites on <code>rapadura.space</code>, a public profile for every member and Explore to discover what the community publishes. Ask your AI agent to publish a site. Rapadura keeps each version and gives you the HTTPS address.</p>
</div>
<figure class="prompt hero-prompt">
<figcaption><span>Paste this into your agent to start</span></figcaption>
<pre><code class="prompt-text">Set up rapadura for this agent by following https://agents.rapadura.net/docs/setup.md. Ask for my confirmation before installing the CLI or editing any local configuration file, and keep all other MCP servers and settings untouched.

Do not create, publish, or change any sites, and never print or ask me to paste a token or credential.

Pause for me to complete the GitHub sign-in or hosted MCP connector approval, and if my account returns not_invited, stop and tell me to wait for administrator approval. When setup is done, confirm with whoami and list my sites with their addresses, or tell me I have none yet.</code></pre>
</figure>
<div class="setup-paths">
<p>Access is by invitation: your first GitHub sign-in sends the administrator a request.</p>
<nav aria-label="Getting started guides"><a href="en/agents-setup.html">Set up the agent</a> <a href="en/getting-started.html">Use the terminal only</a> <a href="en/search.html">Search the guides</a></nav>
</div>
</div>

<section class="compatibility">
<div>
<h2>Works with any agent</h2>
<p>An agent that runs terminal commands can use the rapadura CLI. An MCP client can connect on your computer or over the web with a GitHub sign-in.</p>
</div>
<ul class="agents">
<li><img src="assets/agents/claudecode-color.svg" alt="" width="36" height="36"><span>Claude Code</span></li>
<li><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>claude.ai</span></li>
<li><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>Claude Desktop</span></li>
<li><img src="assets/agents/cursor.svg" alt="" width="36" height="36"><span>Cursor</span></li>
<li><img src="assets/agents/codex-color.svg" alt="" width="36" height="36"><span>Codex</span></li>
<li><img src="assets/agents/vscode.svg" alt="" width="36" height="36"><span>VS Code</span></li>
<li><img src="assets/agents/geminicli-color.svg" alt="" width="36" height="36"><span>Gemini CLI</span></li>
<li><img src="assets/agents/windsurf.svg" alt="" width="36" height="36"><span>Windsurf</span></li>
<li><img src="assets/agents/zed.svg" alt="" width="36" height="36"><span>Zed</span></li>
<li><img src="assets/agents/mcp.svg" alt="" width="36" height="36"><span>any MCP client</span></li>
</ul>
</section>

<h2>What to ask for</h2>
<div class="lanes">
<div>
<h3>A hotsite</h3>
<p>Plain HTML or any generator's output, at <code>name.rapadura.space</code>. Every publish is a version with its own address (<code>name--v1.rapadura.space</code>); rolling back is one command.</p>
<p class="ask">“Build a hotsite for PHP Sobral 2026 and publish it on rapadura as php-sobral-2026.”</p>
<p><a href="en/recipes-static.html">Recipes: static sites</a></p>
</div>
<div>
<h3>A ready recipe</h3>
<p>The gallery has starter recipes (57 at launch): a résumé, an event page, a link in bio, a contact form and more. Pick one, copy its prompt and your agent builds the site.</p>
<p class="ask">“Use rapadura's résumé recipe to build my site.”</p>
<p><a href="/docs/en/recipes.html">Recipe gallery</a></p>
</div>
<div>
<h3>Your profile and Explore</h3>
<p>Turn on your public profile at <code>handle.rapadura.net</code>, choose the projects it shows and opt the ones you like into Explore, at <a href="https://rapadura.net/explore">rapadura.net/explore</a>.</p>
<p class="ask">“Turn on my rapadura public profile and put my hotsite in Explore.”</p>
<p><a href="en/profiles.html">Public profile and Explore</a></p>
</div>
</div>
<p class="staff-note">Organization staff and organizers have additional capabilities (container apps and the community Laravel site), documented in the public staff section at <a href="/docs/staff/">/docs/staff/</a>. These are not part of a member account.</p>

<h2>Rather use the terminal</h2>
<div class="terminal">
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh
rapadura login
rapadura publish ./site --site meetup-sobral --create</code></pre>
<p>The walkthrough is in <a href="en/getting-started.html">Getting started</a>, and the rest of the documentation starts at the <a href="en/index.html">Overview</a>. For agents: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, the <a href="agents.html">agent reference</a> and the <a href="errors.html">error codes</a>.</p>
</div>
</section>
