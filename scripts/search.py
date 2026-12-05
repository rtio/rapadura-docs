"""Build local search indexes without mixing member and staff documentation."""
import json
from pathlib import Path

from bs4 import BeautifulSoup

MENU = json.loads((Path(__file__).resolve().parents[1] / 'theme/menu.json').read_text())


def write_search_indexes(site: Path) -> None:
    sections = {'': [], 'staff': []}
    for path in sorted(site.rglob('*.html')):
        relative = path.relative_to(site)
        section = 'staff' if relative.parts[0] == 'staff' else ''
        local = relative.relative_to('staff') if section else relative
        if local.as_posix() in {'index.html', 'index.en.html'} or local.name in {'search.html', 'busca.html'}:
            continue
        soup = BeautifulSoup(path.read_bytes(), 'html.parser', from_encoding='utf-8')
        article = soup.select_one('.docs-body')
        if article is None:
            continue
        for element in article.select('script, style'):
            element.decompose()
        heading = article.select_one('h1, h2')
        language = 'pt' if local.parts[0] == 'pt' else 'en'
        sections[section].append({
            'title': heading.get_text(' ', strip=True) if heading else local.stem,
            'url': '/docs/' + relative.as_posix(),
            'text': ' '.join(article.get_text(' ', strip=True).split()),
            'language': language,
        })
    for section, entries in sections.items():
        directory = site / section / 'search'
        directory.mkdir(parents=True, exist_ok=True)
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
            (directory / f'{language}.json').write_text(json.dumps(payload, ensure_ascii=False) + '\n')


def on_post_build(config):
    write_search_indexes(Path(config.site_dir))
