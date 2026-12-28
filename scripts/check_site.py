#!/usr/bin/env python3
"""Validate the generated portfolio pages before they ship.

Checks, using only the standard library:
- every page has a <title>, meta description and lang attribute
- every <img> has alt text
- no duplicate id attributes on a page
- internal href/src targets exist on disk
- #fragment links point at an id that exists in the target page

External URLs are skipped: this is a fast, offline gate, not a link crawler.
Run after rebuilding:  python3 scripts/build_site.py && python3 scripts/check_site.py
"""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "projects.html", "404.html"]


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.refs = []          # (attribute, value)
        self.images_without_alt = 0
        self.has_title = False
        self.has_description = False
        self.lang = None
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "html":
            self.lang = attr.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta" and attr.get("name") == "description" and attr.get("content"):
            self.has_description = True
        elif tag == "img" and not (attr.get("alt") or "").strip():
            self.images_without_alt += 1
        if attr.get("id"):
            self.ids.append(attr["id"])
        for name in ("href", "src"):
            if attr.get(name):
                self.refs.append(attr[name])

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title and data.strip():
            self.has_title = True


def parse(page):
    parser = PageParser()
    parser.feed((ROOT / page).read_text(encoding="utf-8"))
    return parser


def main():
    errors = []
    parsed = {}
    for page in PAGES:
        if not (ROOT / page).exists():
            errors.append(f"{page}: file is missing")
            continue
        parsed[page] = parse(page)

    for page, parser in parsed.items():
        if not parser.has_title:
            errors.append(f"{page}: missing or empty <title>")
        if not parser.has_description:
            errors.append(f"{page}: missing meta description")
        if not parser.lang:
            errors.append(f"{page}: <html> has no lang attribute")
        if parser.images_without_alt:
            errors.append(f"{page}: {parser.images_without_alt} <img> without alt text")
        seen, dupes = set(), set()
        for element_id in parser.ids:
            (dupes if element_id in seen else seen).add(element_id)
        for element_id in sorted(dupes):
            errors.append(f"{page}: duplicate id '{element_id}'")

        for ref in parser.refs:
            parts = urlsplit(ref)
            if parts.scheme in ("http", "https", "mailto", "tel", "data", "javascript"):
                continue
            target_path = unquote(parts.path)
            if target_path:
                target = (ROOT / target_path.lstrip("/")) if target_path.startswith("/") \
                    else (ROOT / page).parent / target_path
                if target.is_dir():
                    target = target / "index.html"
                if not target.exists():
                    errors.append(f"{page}: broken internal reference '{ref}'")
                    continue
                target_page = target.relative_to(ROOT).as_posix()
            else:
                target_page = page
            if parts.fragment and target_page in parsed:
                if parts.fragment not in parsed[target_page].ids:
                    errors.append(
                        f"{page}: link '{ref}' points at missing id "
                        f"'#{parts.fragment}' in {target_page}"
                    )

    errors = list(dict.fromkeys(errors))
    if errors:
        print("Site check failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"Site check passed for {len(parsed)} pages "
          f"({sum(len(p.refs) for p in parsed.values())} references checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
