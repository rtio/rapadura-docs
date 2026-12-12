"""Build local search indexes without mixing member and staff documentation."""
import json
from pathlib import Path

from bs4 import BeautifulSoup

MENU = json.loads((Path(__file__).resolve().parents[1] / 'theme/menu.json').read_text())


def index_content(article):
    for element in article.find_all(['script', 'style']):
        element.decompose()
    heading = article.find(['h1', 'h2'])
    title = heading.get_text(' ', strip=True) if heading else None
    return title, ' '.join(article.get_text(' ', strip=True).split())


def search_indexes(site: Path, rendered=None):
    sections = {'': [], 'staff': []}
    for path in sorted(site.rglob('*.html')):
        relative = path.relative_to(site)
        section = 'staff' if relative.parts[0] == 'staff' else ''
        local = relative.relative_to('staff') if section else relative
        if local.as_posix() in {'index.html', 'index.en.html'} or local.name in {'search.html', 'busca.html'}:
            continue
        # Reuse the transformed Markdown article. Static HTML and pages
        # left alone by a dirty rebuild still need the rendered file.
        if rendered is not None and relative.as_posix() in rendered:
            entry = rendered[relative.as_posix()]
            if entry is None:
                continue
            title, text = entry
        else:
            soup = BeautifulSoup(path.read_bytes(), 'html.parser', from_encoding='utf-8')
            article = soup.select_one('.docs-body')
            if article is None:
                continue
            title, text = index_content(article)
        language = 'pt' if local.parts[0] == 'pt' else 'en'
        sections[section].append({
            'title': title if title is not None else local.stem,
            'url': '/docs/' + relative.as_posix(),
            'text': text,
            'language': language,
        })
    for section, entries in sections.items():
        directory = site / section / 'search'
        menu = MENU[section or 'member']
        en_paths = [url for group in menu['en'].values() for url in group]
        pt_paths = [url for group in menu['pt'].values() for url in group]
        counterparts = dict(zip(en_paths, pt_paths))
        prefix = '/docs/' + (section + '/' if section else '')
        for language in ('en', 'pt'):
            selected = []
            for entry in entries:
                local = entry['url'].removeprefix(prefix)
                english_fallback = (language == 'pt' and entry['language'] == 'en'
                                    and counterparts.get(local, local) == local)
                if entry['language'] == language or english_fallback:
                    selected.append(entry)
            payload = {'schemaVersion': 1, 'entries': selected}
            yield directory / f'{language}.json', json.dumps(payload, ensure_ascii=False) + '\n'


def write_search_indexes(site: Path, rendered=None) -> None:
    for path, content in search_indexes(site, rendered):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
