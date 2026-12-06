(() => {
    const search = document.querySelector('[data-docs-search]');
    if (!search) return;
    const language = document.documentElement.lang.startsWith('pt') ? 'pt' : 'en';
    const labels = JSON.parse(document.body.dataset.docsLabels)[language];
    const base = document.body.dataset.docsBase;
    const form = search.querySelector('form');
    const input = form.elements.q;
    const status = search.querySelector('.search-status');
    const results = search.querySelector('.search-results');
    const clear = search.querySelector('.search-clear');
    const retry = search.querySelector('.search-retry');
    const normalize = value => value.normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
    const message = (key, values = {}) => labels[key].replace(/\{(\w+)\}/g, (_, name) => String(values[name] ?? ''));
    const appendHighlighted = (parent, text, words) => {
        const normText = normalize(text);
        const ranges = [];
        for (const word of words) {
            if (!word) continue;
            let pos = 0;
            while (pos < normText.length) {
                const idx = normText.indexOf(word, pos);
                if (idx < 0) break;
                ranges.push([idx, idx + word.length]);
                pos = idx + word.length;
            }
        }
        if (!ranges.length) { parent.textContent = text; return; }
        ranges.sort((a, b) => a[0] - b[0]);
        let cursor = 0;
        for (const [start, end] of ranges) {
            if (start < cursor) continue;
            if (start > cursor) parent.append(document.createTextNode(text.slice(cursor, start)));
            const mark = document.createElement('mark');
            mark.textContent = text.slice(start, end);
            parent.append(mark);
            cursor = end;
        }
        if (cursor < text.length) parent.append(document.createTextNode(text.slice(cursor)));
    };
    let index;
    let generation = 0;
    let debounce;

    function loadIndex() {
        if (!index) {
            const controller = new AbortController();
            const timeout = setTimeout(() => controller.abort(), 10000);
            index = fetch(search.dataset.index, {signal: controller.signal})
                .then(response => {
                    if (!response.ok) throw new Error('Search unavailable');
                    return response.json();
                })
                .then(data => {
                    if (data.schemaVersion !== 1 || !Array.isArray(data.entries)) throw new Error('Invalid search index');
                    return data.entries.filter(entry => {
                        if (!['title', 'text', 'url', 'language'].every(key => typeof entry[key] === 'string')) return false;
                        const url = new URL(entry.url, location.origin);
                        return url.origin === location.origin && url.pathname.startsWith(base)
                            && (base !== '/docs/' || !url.pathname.startsWith('/docs/staff/'));
                    }).map(entry => ({...entry, matchTitle: normalize(entry.title), matchText: normalize(entry.text)}));
                })
                .catch(error => { index = undefined; throw error; })
                .finally(() => clearTimeout(timeout));
        }
        return index;
    }

    async function run() {
        const request = ++generation;
        const query = input.value.trim().slice(0, 200);
        const url = new URL(location.href);
        if (query) url.searchParams.set('q', query);
        else url.searchParams.delete('q');
        history.replaceState(history.state, '', url);
        clear.hidden = !query;
        retry.hidden = true;
        results.replaceChildren();
        results.removeAttribute('aria-busy');
        if (!query) { status.textContent = labels.SearchHint; return; }
        status.textContent = labels.SearchLoading;
        results.setAttribute('aria-busy', 'true');
        try {
            const entries = await loadIndex();
            if (request !== generation) return;
            const words = normalize(query).split(/\s+/u);
            const matches = entries.filter(entry => words.every(word => entry.matchTitle.includes(word) || entry.matchText.includes(word)))
                .map(entry => ({entry, score: words.reduce((score, word) => score + (entry.matchTitle.includes(word) ? 10 : 0), 0)
                    + (entry.language === language ? 1 : 0)}))
                .sort((a, b) => b.score - a.score || a.entry.title.localeCompare(b.entry.title));
            for (const {entry} of matches.slice(0, 20)) {
                const item = document.createElement('li');
                const link = document.createElement('a');
                const destination = new URL(entry.url, location.origin);
                if (language === 'pt' && entry.language === 'en') destination.searchParams.set('lang', 'pt');
                link.href = destination.pathname + destination.search;
                appendHighlighted(link, entry.title, words);
                link.lang = entry.language === 'pt' ? 'pt-BR' : 'en';
                item.append(link);
                if (entry.language !== language) {
                    const note = document.createElement('small');
                    note.textContent = labels.SearchEnglish;
                    item.append(note);
                }
                const excerpt = document.createElement('p');
                const match = entry.matchText.indexOf(words[0]);
                let start = Math.max(0, match - 60);
                const nextSpace = entry.text.indexOf(' ', start);
                if (start && nextSpace >= 0 && nextSpace < match) start = nextSpace + 1;
                let end = Math.min(entry.text.length, start + 220);
                const lastSpace = entry.text.lastIndexOf(' ', end);
                if (end < entry.text.length && lastSpace > start) end = lastSpace;
                const snippet = (start ? '…' : '') + entry.text.slice(start, end) + (entry.text.length > end ? '…' : '');
                appendHighlighted(excerpt, snippet, words);
                excerpt.lang = link.lang;
                item.append(excerpt);
                results.append(item);
            }
            const key = !matches.length ? 'SearchNoResults' : matches.length === 1 ? 'SearchOneResult' : 'SearchResults';
            status.textContent = message(key, {query, shown: Math.min(matches.length, 20), count: matches.length});
        } catch {
            if (request !== generation) return;
            status.textContent = labels.SearchError;
            retry.hidden = false;
        } finally {
            if (request === generation) results.removeAttribute('aria-busy');
        }
    }

    form.querySelector('fieldset').disabled = false;
    form.addEventListener('submit', event => { event.preventDefault(); clearTimeout(debounce); run(); });
    input.addEventListener('input', () => {
        ++generation;
        clearTimeout(debounce);
        debounce = setTimeout(run, 150);
    });
    clear.addEventListener('click', () => { clearTimeout(debounce); input.value = ''; run(); input.focus(); });
    retry.addEventListener('click', run);
    input.value = (new URLSearchParams(location.search).get('q') || '').slice(0, 200);
    input.focus();
    run();
})();
