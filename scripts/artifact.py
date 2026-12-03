#!/usr/bin/env python3
"""Build a validated public docs image; publishing is explicit with --push."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.parse

BASE = Path(__file__).resolve().parent
REPOSITORY = 'ghcr.io/rtio/rapadura-docs'
REQUIRED = {'index.html', 'en/index.html', 'pt/index.html', 'llms.txt', 'skill.md', 'robots.txt', 'sitemap.xml'}
EXTENSIONS = {'.html', '.md', '.txt', '.xml', '.css', '.js', '.mjs', '.json', '.png', '.jpg',
              '.jpeg', '.svg', '.ico', '.woff', '.woff2', '.ttf', '.webp', '.sh'}


class _AssetLinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []

    def handle_starttag(self, tag, attrs):
        attr_map = dict(attrs)
        if tag == 'link':
            rels = set((attr_map.get('rel') or '').lower().split())
            if rels & {'stylesheet', 'preload', 'modulepreload'} and attr_map.get('href'):
                self.refs.append(attr_map['href'])
        elif tag == 'script' and attr_map.get('src'):
            self.refs.append(attr_map['src'])
        elif tag in {'img', 'video', 'audio', 'source', 'track'}:
            if attr_map.get('src'):
                self.refs.append(attr_map['src'])
            if tag == 'video' and attr_map.get('poster'):
                self.refs.append(attr_map['poster'])


def _check_page_assets(page_path, file_names, relative_path):
    parser = _AssetLinkParser()
    parser.feed(page_path.read_text(encoding='utf-8', errors='replace'))
    for raw in parser.refs:
        parsed = urllib.parse.urlsplit(raw.strip())
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        asset_path = urllib.parse.unquote(parsed.path)
        if asset_path.startswith('/docs/'):
            asset_path = asset_path[len('/docs/'):]
        elif asset_path.startswith('/'):
            continue
        else:
            asset_path = posixpath.join(posixpath.dirname(relative_path), asset_path)
        rel = posixpath.normpath(asset_path)
        if rel in ('', '.', '..') or rel.startswith('../') or rel not in file_names:
            raise ValueError(f'missing referenced documentation asset: {rel}')


def prepare(source, destination):
    if source.is_symlink() or not source.is_dir():
        raise ValueError('source must be a real public docs directory')
    files, total = [], 0
    for path in sorted(source.rglob('*')):
        rel = path.relative_to(source)
        if any(ord(char) < 32 or ord(char) == 127 or char == '\\' for char in rel.as_posix()):
            raise ValueError('unsafe public docs path')
        if path.is_symlink() or any(part.startswith('.') for part in rel.parts):
            raise ValueError('hidden paths and symlinks are forbidden')
        if path.is_dir():
            continue
        if not path.is_file() or path.suffix not in EXTENSIONS:
            raise ValueError('unexpected public docs file')
        total += path.stat().st_size
        if path.stat().st_size > 10 * 1024 ** 2 or total > 64 * 1024 ** 2 or len(files) >= 5000:
            raise ValueError('public docs artifact exceeds its bounded budget')
        files.append((rel.as_posix(), path))
    file_names = {name for name, _ in files}
    if not REQUIRED.issubset(file_names):
        raise ValueError('missing required public documentation')
    for name, path in files:
        if path.suffix == '.html':
            _check_page_assets(path, file_names, name)
    if destination.exists() or destination.is_symlink():
        raise ValueError('build context must not already exist')
    # Never place the output inside the source (or the source inside output).
    src, dst = source.resolve(), destination.resolve()
    if src.is_relative_to(dst) or dst.is_relative_to(src):
        raise ValueError('source and build context must be separate')
    destination.mkdir(parents=True, mode=0o700)
    public_root = destination / 'public'
    public_root.mkdir(mode=0o755)
    public_root.chmod(0o755)
    inventory = []
    for name, path in files:
        target = public_root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        cur = target.parent
        while cur != public_root and cur != destination:
            cur.chmod(0o755)
            cur = cur.parent
        shutil.copyfile(path, target)
        target.chmod(0o644)
        inventory.append([name, hashlib.sha256(target.read_bytes()).hexdigest()])
    for name in ['Dockerfile', 'nginx.conf']:
        path = BASE.parent / 'image' / name
        out = destination / name
        shutil.copyfile(path, out)
        out.chmod(0o644)
        inventory.append([name, hashlib.sha256(path.read_bytes()).hexdigest()])
    digest = hashlib.sha256(json.dumps(inventory).encode()).hexdigest()
    return {'artifact_sha256': digest, 'files': len(files), 'bytes': total,
            'tag': REPOSITORY + ':' + digest[:24]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    print(json.dumps(prepare(args.source, args.destination)))
