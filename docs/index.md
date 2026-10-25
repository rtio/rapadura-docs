<section class="l l-pt" lang="pt-BR">
<div class="hero">
<h1>Peça ao seu agente. O site vai ao ar.</h1>
<p class="lede">O rapadura hospeda os hotsites e o site da comunidade PHP Com Rapadura. Você pede ao agente de IA que já usa; ele publica, guarda cada versão e devolve o endereço com HTTPS.</p>
<figure class="prompt hero-prompt">
<figcaption>Cole no seu agente para começar</figcaption>
<pre><code class="prompt-text">Configure o rapadura para mim seguindo https://agents.rapadura.net/docs/setup.md. Instale a CLI se este ambiente permitir, me ajude a entrar com o GitHub e conecte o rapadura a este agente. No fim, me diga quem eu sou no rapadura e quais sites eu tenho.</code></pre>
</figure>
<p class="after">O acesso é por convite: na primeira vez que você entra com o GitHub, o administrador recebe o pedido. Prefere fazer à mão? <a href="pt/agentes.html">Configure o agente</a> ou <a href="pt/comecando.html">use só o terminal</a>.</p>
</div>

<h2>Veja em três minutos</h2>
<figure class="film" id="filme" style="margin:1.2rem 0 0">
<video controls preload="none" playsinline width="1920" height="1080" poster="media/rapadura-pt-2.jpg" aria-label="rapadura: É só pedir." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000;box-shadow:0 0 0 1px var(--line-2)">
<source src="media/rapadura-pt-2.mp4" type="video/mp4">
<track kind="captions" src="media/rapadura-pt-2.vtt" srclang="pt-BR" label="Português">
<a href="media/rapadura-pt-2.mp4">Baixe o filme (MP4, 28 MB, 3 min)</a>
</video>
</figure>

<h2>Funciona com qualquer agente</h2>
<p>Se o agente roda comandos no terminal, ele usa a CLI do rapadura. Se fala MCP, ele se conecta direto, no seu computador ou pela web com login do GitHub. Isso cobre os agentes de uso comum e qualquer outro que siga o protocolo.</p>
<ul class="agents">
<li>Claude Code</li><li>claude.ai</li><li>Claude Desktop</li><li>Cursor</li><li>Codex</li><li>VS Code</li><li>Gemini CLI</li><li>Windsurf</li><li>Zed</li><li>qualquer cliente MCP</li>
</ul>

<h2>O que pedir</h2>
<div class="lanes">
<div>
<h3>Um hotsite</h3>
<p>HTML puro ou a saída de qualquer gerador, em <code>nome.rapadura.net</code> ou <code>nome.phpcomrapadura.org</code>. Cada publicação é uma versão; voltar é um comando.</p>
<p class="ask">“Crie um hotsite para o PHP Sobral 2026 e publique no rapadura como php-sobral-2026.”</p>
<p><a href="pt/receitas-estaticos.html">Receitas: sites estáticos</a></p>
</div>
<div>
<h3>Um app</h3>
<p>Seu app Laravel, PHP ou Node num contêiner só dele, em <code>nome.rapadura.net</code>, publicado e revertido como um hotsite. Os segredos você define no navegador; o agente nunca vê.</p>
<p class="ask">“Crie um app Node chamado agenda no rapadura e publique esta pasta.”</p>
<p><a href="pt/apps.html">Apps</a></p>
</div>
<div>
<h3>O site da comunidade</h3>
<p>O phpcomrapadura.org roda em Laravel. Quem tem acesso inspeciona, limpa caches e liga o modo de manutenção pelo <code>artisan</code>, sem SSH.</p>
<p class="ask">“O phpcomrapadura.org está saudável? Tem alguma migration pendente?”</p>
<p><a href="pt/laravel.html">Apps Laravel</a></p>
</div>
</div>

<h2>Prefere o terminal</h2>
<div class="terminal">
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh
rapadura login
rapadura publish ./site --site meetup-sobral --create</code></pre>
<p>O passo a passo está em <a href="pt/comecando.html">Começando</a>, e o resto da documentação em <a href="pt/index.html">Início</a>. Para agentes: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, a <a href="agents.html">referência para agentes</a> e os <a href="errors.html">códigos de erro</a>.</p>
</div>
</section>

<section class="l l-en" lang="en">
<div class="hero">
<h1>Ask your agent. The site goes live.</h1>
<p class="lede">rapadura hosts the hotsites and the community site of PHP Com Rapadura. You ask the AI agent you already use; it publishes, keeps every version and hands you the HTTPS address.</p>
<figure class="prompt hero-prompt">
<figcaption>Paste this into your agent to start</figcaption>
<pre><code class="prompt-text">Set up rapadura for me by following https://agents.rapadura.net/docs/setup.md. Install the CLI if this environment allows it, help me sign in with GitHub and connect rapadura to this agent. When you are done, tell me who I am on rapadura and which sites I have.</code></pre>
</figure>
<p class="after">Access is by invitation: your first GitHub sign-in sends the administrator a request. Rather do it by hand? <a href="en/agents-setup.html">Set up the agent</a> or <a href="en/getting-started.html">use the terminal only</a>.</p>
</div>

<h2>See it in three minutes</h2>
<figure class="film" id="film" style="margin:1.2rem 0 0">
<video controls preload="none" playsinline width="1920" height="1080" poster="media/rapadura-en-2.jpg" aria-label="rapadura: Just ask." style="display:block;width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000;box-shadow:0 0 0 1px var(--line-2)">
<source src="media/rapadura-en-2.mp4" type="video/mp4">
<track kind="captions" src="media/rapadura-en-2.vtt" srclang="en" label="English">
<a href="media/rapadura-en-2.mp4">Download the film (MP4, 28 MB, 3 min)</a>
</video>
</figure>

<h2>Works with any agent</h2>
<p>If the agent runs commands in a terminal, it uses the rapadura CLI. If it speaks MCP, it connects directly, on your computer or over the web with a GitHub sign-in. That covers the agents in common use and any other that follows the protocol.</p>
<ul class="agents">
<li>Claude Code</li><li>claude.ai</li><li>Claude Desktop</li><li>Cursor</li><li>Codex</li><li>VS Code</li><li>Gemini CLI</li><li>Windsurf</li><li>Zed</li><li>any MCP client</li>
</ul>

<h2>What to ask for</h2>
<div class="lanes">
<div>
<h3>A hotsite</h3>
<p>Plain HTML or any generator's output, at <code>name.rapadura.net</code> or <code>name.phpcomrapadura.org</code>. Every publish is a version; rolling back is one command.</p>
<p class="ask">“Build a hotsite for PHP Sobral 2026 and publish it on rapadura as php-sobral-2026.”</p>
<p><a href="en/recipes-static.html">Recipes: static sites</a></p>
</div>
<div>
<h3>An app</h3>
<p>Your own Laravel, PHP or Node app in a container of its own, at <code>name.rapadura.net</code>, published and rolled back like a hotsite. You set its secrets in the browser; your agent never sees them.</p>
<p class="ask">“Create a Node app called agenda on rapadura and publish this folder.”</p>
<p><a href="en/apps.html">Apps</a></p>
</div>
<div>
<h3>The community site</h3>
<p>phpcomrapadura.org runs on Laravel. People with access inspect it, clear caches and switch maintenance mode with <code>artisan</code>, without SSH.</p>
<p class="ask">“Is phpcomrapadura.org healthy? Is any migration pending?”</p>
<p><a href="en/laravel.html">Laravel apps</a></p>
</div>
</div>

<h2>Rather use the terminal</h2>
<div class="terminal">
<pre><code class="language-sh">curl -fsSL https://agents.rapadura.net/install.sh | sh
rapadura login
rapadura publish ./site --site meetup-sobral --create</code></pre>
<p>The walkthrough is in <a href="en/getting-started.html">Getting started</a>, and the rest of the documentation starts at the <a href="en/index.html">Overview</a>. For agents: <a href="setup.md">setup.md</a>, <a href="skill.md">skill.md</a>, <a href="llms.txt">llms.txt</a>, the <a href="agents.html">agent reference</a> and the <a href="errors.html">error codes</a>.</p>
</div>
</section>

<script>
// The landing switches language in place, so the hidden section's film would keep playing: pause it.
new MutationObserver(function () {
  document.querySelectorAll('section.l video').forEach(function (v) {
    if (!v.paused && !v.offsetParent) v.pause();
  });
}).observe(document.documentElement, {attributes: true, attributeFilter: ['data-lang']});
</script>
