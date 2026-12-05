function enhanceDocs() {
    const root = document.documentElement;
    if (!document.body.dataset.docsLabels || document.body.classList.contains('docs-enhanced')) return;
    const labels = JSON.parse(document.body.dataset.docsLabels);
    document.body.classList.add('docs-enhanced');
    const code = (lang)=>lang?.startsWith('pt') ? 'pt' : 'en';
    const langOf = (element)=>{
        const section = element.closest('section.l[lang]');
        return section ? code(section.getAttribute('lang')) : code(root.dataset.lang || root.lang);
    };
    const relabel = ()=>{
        document.querySelectorAll('button.copy').forEach((button)=>{
            if (!button.hasAttribute('data-busy')) button.textContent = labels[langOf(button)][button.dataset.kind === 'prompt' ? 'CopyPrompt' : 'Copy'];
            button.lang = langOf(button) === 'pt' ? 'pt-BR' : 'en';
        });
        document.querySelectorAll('.prompt-details summary').forEach((summary)=>{
            summary.textContent = labels[langOf(summary)].ViewPrompt;
            summary.lang = langOf(summary) === 'pt' ? 'pt-BR' : 'en';
        });
        document.querySelectorAll('.copy-status[data-feedback]').forEach((status)=>{
            status.textContent = labels[langOf(status)][status.dataset.feedback === 'done' ? 'Copied' : 'CopyFailed'];
            status.lang = langOf(status) === 'pt' ? 'pt-BR' : 'en';
        });
        document.querySelectorAll('[data-docs-toc-label]').forEach((label)=>{
            const lang = code(root.dataset.lang || root.lang);
            label.textContent = labels[lang].OnThisPage;
            label.lang = lang === 'pt' ? 'pt-BR' : 'en';
        });
    };
    const remember = (lang)=>{
        try {
            localStorage.setItem('rapadura-lang', lang);
        } catch  {}
    };
    const setLang = (lang)=>{
        root.dataset.lang = lang;
        if (root.hasAttribute('data-docs-landing')) root.lang = lang === 'pt' ? 'pt-BR' : 'en';
        document.querySelectorAll('[data-set-lang]').forEach((control)=>{
            const selected = control.dataset.setLang === lang;
            if (control instanceof HTMLAnchorElement) {
                if (selected) control.setAttribute('aria-current', 'page');
                else control.removeAttribute('aria-current');
            } else control.setAttribute('aria-pressed', String(selected));
        });
        relabel();
    };
    if (root.hasAttribute('data-lang')) {
        let lang = new URLSearchParams(location.search).get('lang');
        try {
            if (lang !== 'pt' && lang !== 'en') lang = localStorage.getItem('rapadura-lang');
        } catch  {}
        if (lang !== 'pt' && lang !== 'en') lang = code((navigator.languages ?? [
            navigator.language
        ]).find((language)=>/^(pt|en)/i.test(language))?.toLowerCase());
        setLang(lang === 'pt' ? 'pt' : 'en');
        document.querySelectorAll('[data-set-lang]').forEach((control)=>control.addEventListener('click', (event)=>{
                const link = control instanceof HTMLAnchorElement;
                if (link) {
                    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
                    event.preventDefault();
                }
                const selected = control.dataset.setLang === 'pt' ? 'pt' : 'en';
                setLang(selected);
                remember(selected);
                if (link || !root.hasAttribute('data-docs-landing')) {
                    const url = new URL(location.href);
                    if (link) url.pathname = document.body.dataset.docsBase;
                    url.searchParams.set('lang', selected);
                    history.replaceState(history.state, '', url);
                }
            }));
        window.addEventListener('pageshow', (event)=>{
            if (!event.persisted) return;
            try {
                const remembered = localStorage.getItem('rapadura-lang');
                if (remembered === 'pt' || remembered === 'en') setLang(remembered);
            } catch  {}
        });
    } else remember(code(root.lang));
    document.querySelectorAll('[data-lang-to]').forEach((link)=>link.addEventListener('click', ()=>remember(link.dataset.langTo)));
    document.addEventListener('keydown', (event)=>{
        if (event.key !== '/' || event.ctrlKey || event.metaKey || event.altKey || event.isComposing) return;
        if (event.target instanceof Element && event.target.closest('input, textarea, select, [contenteditable]:not([contenteditable="false"])')) return;
        event.preventDefault();
        const input = document.querySelector('[data-docs-search] input');
        if (input) input.focus();
        else location.href = document.body.dataset.docsBase + (code(root.dataset.lang || root.lang) === 'pt' ? 'pt/busca.html' : 'en/search.html');
    });
    document.querySelectorAll('.content .codeblock:not(.output), .content figure.prompt').forEach((block)=>{
        const pre = block.querySelector('pre');
        const strip = block.querySelector('.bar, figcaption');
        if (!pre || !strip) return;
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'rp-button copy';
        button.dataset.kind = block.tagName === 'FIGURE' ? 'prompt' : 'copy';
        const status = document.createElement('span');
        status.className = 'copy-status';
        status.setAttribute('role', 'status');
        status.setAttribute('aria-live', 'polite');
        let reset;
        const clear = ()=>{
            delete status.dataset.feedback;
            status.textContent = '';
        };
        button.addEventListener('click', async ()=>{
            clearTimeout(reset);
            button.style.width = `${button.getBoundingClientRect().width}px`;
            button.disabled = true;
            button.dataset.busy = '';
            clear();
            try {
                if (!navigator.clipboard?.writeText) throw new Error('clipboard unavailable');
                await navigator.clipboard.writeText((pre.querySelector('code') ?? pre).textContent?.replace(/\n$/, '') ?? '');
                button.textContent = labels[langOf(button)].Copied;
                status.dataset.feedback = 'done';
                status.textContent = labels[langOf(status)].Copied;
                reset = setTimeout(()=>{
                    delete button.dataset.busy;
                    button.style.width = '';
                    clear();
                    relabel();
                }, 1500);
            } catch  {
                const details = block.querySelector('.prompt-details');
                if (details) details.open = true;
                status.dataset.feedback = 'failed';
                delete button.dataset.busy;
                button.style.width = '';
                relabel();
            } finally{
                button.disabled = false;
            }
        });
        strip.append(button, status);
    });
    relabel();
    const dockMotion = window.matchMedia('(any-hover: hover) and (prefers-reduced-motion: no-preference)');
    document.querySelectorAll('.agents').forEach((dock)=>{
        const items = Array.from(dock.children);
        dock.addEventListener('pointermove', (event)=>{
            if (!dockMotion.matches || event.pointerType === 'touch') return;
            // Measure the stationary slots so scaling never moves the target.
            const scales = items.map((item)=>{
                const rect = item.getBoundingClientRect();
                if (event.clientY < rect.top || event.clientY > rect.bottom) return 1;
                const distance = Math.abs(event.clientX - rect.left - rect.width / 2);
                const proximity = Math.min(distance / (2 * rect.width), 1);
                return 1 + .21 * (1 + Math.cos(Math.PI * proximity));
            });
            items.forEach((item, index)=>item.style.setProperty('--agent-scale', scales[index].toFixed(3)));
        });
        dock.addEventListener('pointerleave', ()=>{
            items.forEach((item)=>item.style.removeProperty('--agent-scale'));
        });
    });
    const header = document.querySelector('.top');
    if (header) {
        const publish = ()=>root.style.setProperty('--docs-top', `${header.offsetHeight}px`);
        publish();
        if (typeof ResizeObserver !== 'undefined') new ResizeObserver(publish).observe(header);
    }
    const menu = document.querySelector('.menu');
    if (menu) {
        menu.hidden = false;
        const toggle = (open = !document.body.classList.contains('nav-open'))=>{
            document.body.classList.toggle('nav-open', open);
            menu.setAttribute('aria-expanded', String(open));
        };
        menu.addEventListener('click', ()=>toggle());
        document.addEventListener('keydown', (event)=>{
            if (event.key !== 'Escape' || !document.body.classList.contains('nav-open')) return;
            toggle(false);
            menu.focus();
        });
    }
    document.querySelectorAll('.side').forEach((side)=>{
        const active = side.querySelector('a.active');
        if (!active || side.scrollHeight <= side.clientHeight) return;
        const offset = active.getBoundingClientRect().top - side.getBoundingClientRect().top + side.scrollTop;
        side.scrollTop = Math.max(0, offset - (side.clientHeight - active.offsetHeight) / 2);
    });
    if (window.matchMedia?.('(max-width: 75rem)').matches) document.querySelector('details.toc')?.removeAttribute('open');
}
if (typeof document !== 'undefined') {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', enhanceDocs, {
        once: true
    });
    else enhanceDocs();
}

