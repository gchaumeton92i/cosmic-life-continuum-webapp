#!/usr/bin/env python3
"""Dependency-free checks for the public CLC static website."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "vision.html", "memoire.html", "parcours.html", "fonctionnement.html", "ethique.html")
errors = []

class PageParser(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.ids = set()
        self.links = []
        self.images = []
        self.title_count = 0
        self.lang = None
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "title":
            self.title_count += 1
        if attrs.get("id"):
            ident = attrs["id"]
            if ident in self.ids:
                errors.append(f"{self.path}: duplicate id '{ident}'")
            self.ids.add(ident)
        if tag in ("a", "link") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag in ("img", "script") and attrs.get("src"):
            self.images.append((tag, attrs["src"], attrs.get("alt")))

parsers = {}
for name in PAGES:
    path = ROOT / name
    if not path.is_file():
        errors.append(f"Missing page: {name}")
        continue
    parser = PageParser(name)
    try:
        parser.feed(path.read_text(encoding="utf-8"))
        parser.close()
    except Exception as exc:
        errors.append(f"{name}: HTML parse error: {exc}")
        continue
    if not parser.lang:
        errors.append(f"{name}: missing html lang attribute")
    if parser.title_count != 1:
        errors.append(f"{name}: expected exactly one title element")
    if "main" not in parser.ids:
        errors.append(f"{name}: missing main landmark with id='main'")
    parsers[name] = parser

for name, parser in parsers.items():
    for href in parser.links:
        if href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        parsed = urlsplit(href)
        if parsed.scheme or parsed.netloc:
            continue
        target = unquote(parsed.path)
        if not target:
            target = name
        resolved = (ROOT / target).resolve()
        if ROOT.resolve() not in resolved.parents and resolved != ROOT.resolve():
            errors.append(f"{name}: path escapes site root: {href}")
            continue
        if not resolved.is_file():
            errors.append(f"{name}: broken local link: {href}")
        elif parsed.fragment and resolved.suffix.lower() == ".html":
            target_name = resolved.relative_to(ROOT).as_posix()
            target_parser = parsers.get(target_name)
            if target_parser and unquote(parsed.fragment) not in target_parser.ids:
                errors.append(f"{name}: missing anchor target: {href}")
    for tag, src, alt in parser.images:
        if src.startswith(("http://", "https://", "data:")):
            continue
        resolved = (ROOT / unquote(urlsplit(src).path)).resolve()
        if not resolved.is_file():
            errors.append(f"{name}: missing {tag} resource: {src}")
        if tag == "img" and alt is None:
            errors.append(f"{name}: image without alt text: {src}")

for svg in (ROOT / "assets").glob("*.svg"):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"{svg.relative_to(ROOT)}: invalid SVG XML: {exc}")

if errors:
    print("CLC website validation failed:")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)
print(f"CLC website validation passed: {len(parsers)} pages and local resources checked.")
