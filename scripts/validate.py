"""Validate the generated site and its existing route contracts offline."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup

from prompts import check_source

SITE = Path("site")
ORIGIN = "https://agents.rapadura.net"
DOCS = ORIGIN + "/docs/"
GALLERY = {"en/recipes.html", "pt/receitas.html", "pt/recipes.html"}


def validate():
    errors = [issue for path in Path("docs").rglob("*.md") for issue in check_source(path)]
    stylesheets = "\n".join(p.read_text() for p in (SITE / "assets").glob("*.css"))
    tokens = set(re.findall(r"(--[\w-]+)\s*:", stylesheets))
    ids = {}
    links = []
    for f in SITE.rglob("*.html"):
        path = f.relative_to(SITE).as_posix()
        soup = BeautifulSoup(f.read_bytes(), "html.parser", from_encoding="utf-8")
        ids[path] = {node["id"] for node in soup.select("[id]")}
        for node in soup.select("[style]"):
            for variable in re.findall(r"var\(\s*(--[\w-]+)", node["style"]):
                if variable not in tokens:
                    errors.append(f"{path}: undefined inline style variable {variable}")
        for a in soup.select("a[href],script[src],link[href]"):
            links.append((path, a.get("href") or a.get("src")))
        if path.startswith("staff/"):
            meta = soup.select_one('meta[name="robots"]')
            if not meta or "noindex" not in meta["content"] or "Staff" not in soup.select_one("header").get_text():
                errors.append(f"{path}: missing staff label or noindex")
        elif soup.select('nav.side a[href^="/docs/staff/"]'):
            errors.append(f"{path}: staff route in member navigation")
        for prompt in soup.select("code.language-prompt"):
            details = prompt.find_parent("details", class_="prompt-details")
            if not details or details.has_attr("open") or not details.find_parent("figure", class_="prompt"):
                errors.append(f"{path}: missing collapsed prompt controls")

    recipes = set(Path("validation/recipe-paths.txt").read_text().splitlines())
    for source, href in links:
        url = urlsplit(urljoin(DOCS + source, href))
        if url.netloc != "agents.rapadura.net" or not url.path.startswith("/docs/"):
            continue
        path = unquote(url.path[6:])
        if path.startswith("media/") or path in GALLERY or path in recipes:
            continue
        if path == "recipes/" or path.startswith("recipes/") and any(p.startswith(path.rstrip("/") + "/") for p in recipes):
            continue
        if not path or path.endswith("/"):
            path += "index.html"
        target = SITE / path
        if not target.is_file():
            errors.append(f"{source}: missing {href}")
        elif path in ids and url.fragment and unquote(url.fragment) not in ids[path]:
            errors.append(f"{source}: missing anchor {href}")
    for rel in Path("validation/staff-paths.txt").read_text().splitlines():
        if rel not in ids:
            errors.append(f"missing staff page {rel}")
    def sitemap(file):
        return {node.text for node in ET.parse(file).iterfind(".//{*}loc")}
    for url in sitemap("validation/previous-sitemap.xml") - sitemap(SITE / "sitemap.xml"):
        errors.append("missing canonical URL " + url)
    labels = {lang: json.loads(Path(f"theme/{lang}.json").read_text()) for lang in ("en", "pt")}
    if labels["en"].keys() != labels["pt"].keys():
        errors.append("English and Portuguese label catalogs differ")
    menus = json.loads(Path("theme/menu.json").read_text())
    for section, languages in menus.items():
        pairs = [[list(group) for group in menu.values()] for menu in languages.values()]
        if [len(group) for group in pairs[0]] != [len(group) for group in pairs[1]]:
            errors.append(f"{section}: locale navigation differs")
        for groups in pairs:
            for group in groups:
                for rel in group:
                    target = "staff/" + rel if section == "staff" else rel
                    if target not in ids and target not in GALLERY:
                        errors.append(f"{section}: missing guide {rel}")
    return sorted(set(errors))


if __name__ == "__main__":
    issues = validate()
    for issue in issues:
        print(issue, file=sys.stderr)
    sys.exit(bool(issues))
