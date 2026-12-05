<section class="member-home l l-pt" lang="pt-BR">
<div class="hero">
<div class="intro">
<h1>Publique um site com seu agente.</h1>
<p class="lede">Conecte o agente que você já usa ao rapadura. Ele confirma sua conta e lista seus sites. Depois, peça para publicar um hotsite em <code>rapadura.space</code>. Você recebe o endereço com HTTPS e pode voltar a uma versão anterior.</p>
</div>
<div class="setup-paths">
<p>Na primeira vez que você entrar com o GitHub, o administrador receberá seu pedido de acesso. Se estiver aguardando aprovação, entre de novo depois que o pedido for aprovado.</p>
<nav aria-label="Guias para começar"><a href="pt/agentes.html#configuracao-manual">Configuração manual</a> <a href="pt/comecando.html">Use só o terminal</a> <a href="pt/busca.html">Buscar na documentação</a></nav>
</div>
<div class="setup-action">
<figure class="prompt hero-prompt">
<figcaption><span>Conecte seu agente</span><noscript><a href="#setup-prompt-pt">Copiar manualmente</a></noscript></figcaption>
<p class="prompt-hint">Cole o prompt em uma conversa com seu agente. Ele vai pedir sua confirmação antes de instalar ou alterar qualquer coisa.</p>
<details class="prompt-details"><summary>Ver prompt</summary>
<pre id="setup-prompt-pt"><code class="prompt-text">Configure o rapadura para este agente seguindo https://agents.rapadura.net/docs/setup.md. Peça minha confirmação antes de instalar a CLI ou editar qualquer arquivo de configuração local, e mantenha todos os outros servidores MCP e configurações intactos.

Não crie, publique nem altere sites, e nunca imprima ou me peça para colar um token ou credencial.

Pare para eu concluir o login no GitHub ou a aprovação do conector MCP hospedado; se a conta responder not_invited, pare e avise para aguardar a aprovação do administrador. Ao terminar, confirme com whoami e liste meus sites com os endereços, ou diga que ainda não tenho nenhum.</code></pre>
</details>
</figure>
<p class="first-task">Depois de conectar, experimente: “Faça um rascunho local do site do próximo encontro. Mostre a prévia e aguarde minha revisão antes de publicar.”</p>
</div>
</div>

<h2>O que pedir</h2>
<div class="lanes">
<div>
<h3>Um hotsite</h3>
<p>HTML puro ou a saída de qualquer gerador, em <code>nome.rapadura.space</code>. Cada publicação é uma versão com endereço próprio (<code>nome--v1.rapadura.space</code>); voltar é um comando.</p>
<p class="ask">“Prepare um rascunho local do hotsite do PHP Sobral em uma pasta nova. Mostre a prévia e os arquivos para eu revisar. Pare antes de publicar ou criar um site no rapadura.”</p>
<p><a href="pt/receitas-estaticos.html">Receitas: sites estáticos</a></p>
</div>
<div>
<h3>Uma receita pronta</h3>
<p>A galeria traz receitas iniciais (57 no lançamento): currículo, página de evento, link na bio, formulário de contato e mais. Escolha uma, copie o prompt e o agente monta o site.</p>
<p class="ask">“Use a receita de currículo para montar uma prévia local com os dados que eu fornecer. Mostre o rascunho e aguarde minha revisão. Não publique.”</p>
<p><a href="/docs/pt/receitas.html">Galeria de receitas</a></p>
</div>
<div>
<h3>Seu perfil e o Explore</h3>
<p>Ligue o seu perfil público em <code>handle.rapadura.net</code>, escolha os projetos que aparecem nele e inscreva os que quiser no Explore, em <a href="https://rapadura.net/explore">rapadura.net/explore</a>.</p>
<p class="ask">“Liste meus sites para eu escolher o endereço exato. Mostre como ele apareceria no meu perfil e no Explore. Não reserve um nome, ative o perfil nem altere a visibilidade.”</p>
<p><a href="pt/perfil.html">Perfil público e Explore</a></p>
</div>
</div>
<p class="staff-note">Para organizadores e equipe da organização, recursos adicionais (apps em contêiner e o site Laravel da comunidade) ficam na documentação pública da equipe em <a href="/docs/staff/">/docs/staff/</a>. Esses recursos não fazem parte de uma conta de membro.</p>

<section class="compatibility">
<div>
<h2>Conecte um agente com terminal ou MCP</h2>
<p>Se o agente roda comandos no seu computador, instale a CLI e entre com o GitHub. Clientes compatíveis com servidores MCP remotos podem se conectar pela web. Escolha seu agente para ver a configuração.</p>
</div>
<ul class="agents">
<li><a href="pt/agentes.html#claude-code"><img src="assets/agents/claudecode-color.svg" alt="" width="36" height="36"><span>Claude Code</span></a></li>
<li><a href="pt/agentes.html#claudeai"><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>claude.ai</span></a></li>
<li><a href="pt/agentes.html#claude-desktop"><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>Claude Desktop</span></a></li>
<li><a href="pt/agentes.html#cursor"><img src="assets/agents/cursor.svg" alt="" width="36" height="36"><span>Cursor</span></a></li>
<li><a href="pt/agentes.html#codex-cli"><img src="assets/agents/codex-color.svg" alt="" width="36" height="36"><span>Codex CLI</span></a></li>
<li><a href="pt/agentes.html#vs-code"><img src="assets/agents/vscode.svg" alt="" width="36" height="36"><span>VS Code</span></a></li>
<li><a href="pt/agentes.html#gemini-cli"><img src="assets/agents/geminicli-color.svg" alt="" width="36" height="36"><span>Gemini CLI</span></a></li>
<li><a href="pt/agentes.html#windsurf"><img src="assets/agents/windsurf.svg" alt="" width="36" height="36"><span>Windsurf</span></a></li>
<li><a href="pt/agentes.html#zed"><img src="assets/agents/zed.svg" alt="" width="36" height="36"><span>Zed</span></a></li>
<li><a href="pt/agentes.html#outros-clientes-mcp"><img src="assets/agents/mcp.svg" alt="" width="36" height="36"><span>Outros clientes MCP</span></a></li>
</ul>
</section>

<h2>Prefere o terminal</h2>
<div class="terminal">
<p>Instale a CLI no macOS ou Linux.</p>
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh</code></pre>
<p>Entre com o GitHub e aguarde a aprovação do acesso.</p>
<pre><code class="language-sh">rapadura login</code></pre>
<p>Coloque os arquivos públicos em <code>./site</code>, com um <code>index.html</code> na raiz. Substitua <code>SEU-SITE</code> pelo nome que você escolheu antes de publicar.</p>
<pre><code class="language-sh">rapadura publish ./site --site SEU-SITE --create</code></pre>
<p>Se a operação estiver na fila ou em andamento, acompanhe o ID com <code>rapadura ops wait ID</code>. Se a publicação aguarda aprovação, espere a liberação. Quando o recibo confirmar que o site está no ar, confira a versão e abra o endereço HTTPS indicado. <a href="pt/comecando.html#4-publique">Veja um exemplo de recibo</a>.</p>
<p>O passo a passo está em <a href="pt/comecando.html">Começando</a>, e o resto da documentação em <a href="pt/index.html">Início</a>. Para agentes: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, a <a href="agents.html">referência para agentes</a> e os <a href="errors.html">códigos de erro</a>.</p>
</div>
</section>

<section class="member-home l l-en" lang="en">
<div class="hero">
<div class="intro">
<h1>Publish a site with your agent.</h1>
<p class="lede">Connect the agent you already use to rapadura. It checks your account and lists your sites. Then ask it to publish a hotsite on <code>rapadura.space</code>. You get an HTTPS address and can roll back to an earlier version.</p>
</div>
<div class="setup-paths">
<p>Your first GitHub sign-in requests access. If approval is pending, sign in again once the administrator approves you.</p>
<nav aria-label="Getting started guides"><a href="en/agents-setup.html#manual-setup">Manual setup</a> <a href="en/getting-started.html">Use the terminal only</a> <a href="en/search.html">Search the guides</a></nav>
</div>
<div class="setup-action">
<figure class="prompt hero-prompt">
<figcaption><span>Connect your agent</span><noscript><a href="#setup-prompt-en">Copy manually</a></noscript></figcaption>
<p class="prompt-hint">Paste the prompt into a conversation with your agent. It will ask before installing anything or changing your settings.</p>
<details class="prompt-details"><summary>View prompt</summary>
<pre id="setup-prompt-en"><code class="prompt-text">Set up rapadura for this agent by following https://agents.rapadura.net/docs/setup.md. Ask for my confirmation before installing the CLI or editing any local configuration file, and keep all other MCP servers and settings untouched.

Do not create, publish, or change any sites, and never print or ask me to paste a token or credential.

Pause for me to complete the GitHub sign-in or hosted MCP connector approval, and if my account returns not_invited, stop and tell me to wait for administrator approval. When setup is done, confirm with whoami and list my sites with their addresses, or tell me I have none yet.</code></pre>
</details>
</figure>
<p class="first-task">Once connected, try asking: “Draft a site for our next meetup locally. Show me the preview and wait for my review before publishing.”</p>
</div>
</div>

<h2>What to ask for</h2>
<div class="lanes">
<div>
<h3>A hotsite</h3>
<p>Plain HTML or any generator's output, at <code>name.rapadura.space</code>. Every publish is a version with its own address (<code>name--v1.rapadura.space</code>); rolling back is one command.</p>
<p class="ask">“Draft the PHP Sobral meetup site locally in a new folder. Show me the preview and files for review. Stop before creating or publishing a site on rapadura.”</p>
<p><a href="en/recipes-static.html">Recipes: static sites</a></p>
</div>
<div>
<h3>A ready recipe</h3>
<p>The gallery has starter recipes (57 at launch): a résumé, an event page, a link in bio, a contact form and more. Pick one, copy its prompt and your agent builds the site.</p>
<p class="ask">“Use the résumé recipe and the details I supply to make a local preview. Show me the draft and wait for my review. Do not publish it.”</p>
<p><a href="/docs/en/recipes.html">Recipe gallery</a></p>
</div>
<div>
<h3>Your profile and Explore</h3>
<p>Turn on your public profile at <code>handle.rapadura.net</code>, choose the projects it shows and opt the ones you like into Explore, at <a href="https://rapadura.net/explore">rapadura.net/explore</a>.</p>
<p class="ask">“List my sites so I can choose the exact address. Preview how it would appear on my profile and in Explore. Do not claim a handle, enable my profile, or change visibility.”</p>
<p><a href="en/profiles.html">Public profile and Explore</a></p>
</div>
</div>
<p class="staff-note">Organization staff and organizers have additional capabilities (container apps and the community Laravel site), documented in the public staff section at <a href="/docs/staff/">/docs/staff/</a>. These are not part of a member account.</p>

<section class="compatibility">
<div>
<h2>Connect an agent with terminal or MCP access</h2>
<p>If your agent runs commands on your computer, install the CLI and sign in with GitHub. A client that supports remote MCP servers can connect over the web. Choose your agent for setup instructions.</p>
</div>
<ul class="agents">
<li><a href="en/agents-setup.html#claude-code"><img src="assets/agents/claudecode-color.svg" alt="" width="36" height="36"><span>Claude Code</span></a></li>
<li><a href="en/agents-setup.html#claudeai"><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>claude.ai</span></a></li>
<li><a href="en/agents-setup.html#claude-desktop"><img src="assets/agents/claude-color.svg" alt="" width="36" height="36"><span>Claude Desktop</span></a></li>
<li><a href="en/agents-setup.html#cursor"><img src="assets/agents/cursor.svg" alt="" width="36" height="36"><span>Cursor</span></a></li>
<li><a href="en/agents-setup.html#codex-cli"><img src="assets/agents/codex-color.svg" alt="" width="36" height="36"><span>Codex CLI</span></a></li>
<li><a href="en/agents-setup.html#vs-code"><img src="assets/agents/vscode.svg" alt="" width="36" height="36"><span>VS Code</span></a></li>
<li><a href="en/agents-setup.html#gemini-cli"><img src="assets/agents/geminicli-color.svg" alt="" width="36" height="36"><span>Gemini CLI</span></a></li>
<li><a href="en/agents-setup.html#windsurf"><img src="assets/agents/windsurf.svg" alt="" width="36" height="36"><span>Windsurf</span></a></li>
<li><a href="en/agents-setup.html#zed"><img src="assets/agents/zed.svg" alt="" width="36" height="36"><span>Zed</span></a></li>
<li><a href="en/agents-setup.html#other-mcp-clients"><img src="assets/agents/mcp.svg" alt="" width="36" height="36"><span>Other MCP clients</span></a></li>
</ul>
</section>

<h2>Rather use the terminal</h2>
<div class="terminal">
<p>Install the CLI on macOS or Linux.</p>
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh</code></pre>
<p>Sign in with GitHub and wait for access approval.</p>
<pre><code class="language-sh">rapadura login</code></pre>
<p>Put the public files in <code>./site</code> with an <code>index.html</code> at its root. Replace <code>YOUR-SITE</code> with your chosen site name before publishing.</p>
<pre><code class="language-sh">rapadura publish ./site --site YOUR-SITE --create</code></pre>
<p>If the operation is queued or running, follow its ID with <code>rapadura ops wait ID</code>. If the release is held for approval, wait for approval. When the receipt confirms the site is live, check its version and open its HTTPS address. <a href="en/getting-started.html#4-publish">See an example receipt</a>.</p>
<p>The walkthrough is in <a href="en/getting-started.html">Getting started</a>, and the rest of the documentation starts at the <a href="en/index.html">Overview</a>. For agents: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, the <a href="agents.html">agent reference</a> and the <a href="errors.html">error codes</a>.</p>
</div>
</section>
