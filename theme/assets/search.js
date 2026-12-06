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
    const fold = (value) => {
        let norm = '';
        const map = [];
        for (let i = 0; i < value.length; ) {
            const cp = value.codePointAt(i);
            const next = i + (cp > 0xffff ? 2 : 1);
            const part = value.slice(i, next).normalize('NFKD').replace(/\p{M}/gu, '').toLowerCase();
            for (let j = 0; j < part.length; j++) map.push([i, next]);
            norm += part;
            i = next;
        }
        return {norm, map};
    };
    const appendHighlighted = (parent, text, words) => {
        const {norm, map} = fold(text);
        const rawRanges = [];
        for (const word of words) {
            if (!word) continue;
            let pos = 0;
            while (pos < norm.length) {
                const idx = norm.indexOf(word, pos);
                if (idx < 0) break;
                const endIdx = idx + word.length;
                if (idx < map.length && endIdx > idx && endIdx - 1 < map.length) {
                    rawRanges.push([map[idx][0], map[endIdx - 1][1]]);
                }
                pos = idx + word.length;
            }
        }
        if (!rawRanges.length) { parent.append(document.createTextNode(text)); return; }
        rawRanges.sort((a, b) => a[0] - b[0] || b[1] - a[1]);
        const merged = [];
        for (const range of rawRanges) {
            const last = merged[merged.length - 1];
            if (last && range[0] <= last[1]) last[1] = Math.max(last[1], range[1]);
            else merged.push([...range]);
        }
        let cursor = 0;
        for (const [start, end] of merged) {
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
                const {norm: textNorm, map: textMap} = fold(entry.text);
                const matchNorm = textNorm.indexOf(words[0]);
                const match = matchNorm >= 0 && matchNorm < textMap.length ? textMap[matchNorm][0] : 0;
                let start = Math.max(0, match - 60);
                const nextSpace = entry.text.indexOf(' ', start);
                if (start && nextSpace >= 0 && nextSpace < match) start = nextSpace + 1;
                let end = Math.min(entry.text.length, start + 220);
                const lastSpace = entry.text.lastIndexOf(' ', end);
                if (end < entry.text.length && lastSpace > start) end = lastSpace;
                if (start) excerpt.append(document.createTextNode('…'));
                appendHighlighted(excerpt, entry.text.slice(start, end), words);
                if (entry.text.length > end) excerpt.append(document.createTextNode('…'));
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
