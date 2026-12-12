"""Keep Rapadura's public URLs, language pairs, and raw Markdown downloads."""
import json
import re
import shutil
import unicodedata
from pathlib import Path
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup
from mkdocs.structure.files import File, InclusionLevel

from search import index_content, write_search_indexes

ROOT = Path(__file__).resolve().parents[1]
MENU = json.loads((ROOT / "theme/menu.json").read_text())
LABELS = {lang: json.loads((ROOT / f"theme/{lang}.json").read_text()) for lang in ("en", "pt")}
GALLERIES = ("en/recipes.html", "pt/receitas.html")


def on_config(config):
    def heading_id(value, separator):
        folded = unicodedata.normalize("NFKD", value.strip().lower()).encode("ascii", "ignore").decode()
        return re.sub(r"[^a-z0-9-]", "", re.sub(r"[\s_]", "-", folded)) or "heading"

    config.mdx_configs.setdefault("toc", {})["slugify"] = heading_id
    return config


def on_pre_build(config):
    config.extra["search_articles"] = {}


def on_files(files, *, config):
    # The static server can select English before any client script runs.
    files.append(File.generated(config, "index.en.md", abs_src_path=str(ROOT / "docs/index.md"),
                                inclusion=InclusionLevel.NOT_IN_NAV))
    return files


def on_page_context(context, *, page, config, nav):
    path = page.file.dest_uri
    section = "staff" if path.startswith("staff/") else "member"
    local = path.removeprefix("staff/")
    menus = MENU[section]
    pt = local.startswith("pt/")
    lang = "pt" if pt else "en"
    choices = {}
    for language in menus:
        paths = [url for links in menus[language].values() for url in links]
        other = "pt" if language == "en" else "en"
        counterparts = [url for links in menus[other].values() for url in links]
        choices[language] = local if language == lang else paths[counterparts.index(local)] if local in counterparts else f"{language}/index.html"
    shared = "/" not in local or local.startswith("cli/") or all(
        any(local in group for group in menu.values()) for menu in menus.values())
    if lang == 'en' and not any(local in group for group in menus['en'].values()):
        shared = True
    if page.meta.get('search_page'):
        choices = {'en': 'en/search.html', 'pt': 'pt/busca.html'}
        shared = False
    return dict(context, menu=menus, labels=LABELS, section=section, language=lang,
                member_landing=path in ("index.html", "index.en.html"),
                landing_lang="en" if path == "index.en.html" else "pt",
                landing=local in ("index.html", "index.en.html"), shared=shared, search_page=bool(page.meta.get('search_page')),
                local=local, choices=choices, base="/docs/staff/" if section == "staff" else "/docs/")


def _promote_cli_headings(soup):
    if soup.find("h1") is not None or soup.find("h2") is None:
        return
    for level, target in (("h2", "h1"), ("h3", "h2"), ("h4", "h3"), ("h5", "h4")):
        for heading in soup.find_all(level):
            heading.name = target


def _nearest_heading_text(node):
    heading = node.find_previous(["h1", "h2", "h3", "h4"])
    return heading.get_text(" ", strip=True) if heading else ""


def on_page_content(html, *, page, config, files):
    soup = BeautifulSoup(html, "html.parser")
    labels = LABELS["pt" if "pt" in Path(page.file.src_uri).parts else "en"]
    if page.file.src_uri.startswith(("cli/", "staff/cli/")) or page.file.dest_uri in ("cli/rapadura.html", "staff/cli/rapadura.html"):
        _promote_cli_headings(soup)
    for pre in list(soup.select("pre:has(> code)")):
        if pre.find_parent("figure", class_="prompt") is not None:
            continue
        code = pre.code
        language = next((item.removeprefix("language-") for item in code.get("class", [])), "")
        prompt = language == "prompt"
        wrapper = soup.new_tag("figure" if prompt else "div")
        wrapper["class"] = "prompt" if prompt else "codeblock output" if language == "text" else "codeblock"
        pre.wrap(wrapper)
        heading = soup.new_tag("figcaption" if prompt else "div")
        heading["class"] = "bar"
        if prompt:
            context = _nearest_heading_text(wrapper)
            title = soup.new_tag("span")
            title["class"] = "prompt-label"
            strong = soup.new_tag("strong")
            strong.string = labels["Prompt"]
            title.append(strong)
            if context:
                ctx = soup.new_tag("span")
                ctx.string = f" · {context}"
                title.append(ctx)
            heading.append(title)
        else:
            heading.string = labels["Output"] if language == "text" else {"sh": "shell", "bash": "shell"}.get(language, language)
        wrapper.insert(0, heading)
        if prompt:
            details = soup.new_tag("details")
            details["class"] = "prompt-details"
            pre.wrap(details)
            summary = soup.new_tag("summary")
            chevron = BeautifulSoup(
                '<svg class="docs-chevron" aria-hidden="true" viewBox="0 0 16 16">'
                '<path d="m6 4 4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" '
                'stroke-linecap="round" stroke-linejoin="round"/></svg>',
                "html.parser",
            )
            label_span = soup.new_tag("span")
            label_span["data-docs-view-prompt"] = ""
            label_span.string = labels["ViewPrompt"]
            summary.append(chevron)
            summary.append(label_span)
            details.insert(0, summary)
    seen_tables = {}
    for table in list(soup.find_all("table")):
        if table.find_parent("div", class_="table-scroll") is not None:
            continue
        base_label = _nearest_heading_text(table) or labels["TableLabel"]
        seen_tables[base_label] = seen_tables.get(base_label, 0) + 1
        suffix = f" ({seen_tables[base_label]})" if seen_tables[base_label] > 1 else ""
        region = soup.new_tag("div")
        region["class"] = "table-scroll"
        region["tabindex"] = "0"
        region["role"] = "region"
        region["aria-label"] = f"{base_label}{suffix}"
        table.wrap(region)
    # The template inserts this fragment into .docs-body. Serialize before
    # indexing, since index_content removes scripts and styles from the tree.
    rendered = str(soup)
    config.extra["search_articles"][page.file.dest_uri] = index_content(soup)
    return rendered


def on_post_build(config):
    site = Path(config.site_dir)
    for source in (ROOT / "docs").rglob("*.md"):
        if source.name != "documentation-maintenance.md":
            shutil.copyfile(source, site / source.relative_to(ROOT / "docs"))
    urls = {p.relative_to(site).as_posix().removesuffix("index.html")
            for p in site.rglob("*.html") if "staff" not in p.relative_to(site).parts and p.name != "index.en.html"}
    urls.update(GALLERIES)
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in sorted(urls):
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = config.site_url + url
    ET.ElementTree(sitemap).write(site / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    for filename in ("sitemap.xml.gz", "menu.json", "en.json", "pt.json"):
        (site / filename).unlink(missing_ok=True)
    write_search_indexes(site, config.extra["search_articles"])
