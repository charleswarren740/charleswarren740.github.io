"""Static checks for the site: internal links, anchors, ids, alt text.

Usage: python tools/check.py
Exit code 1 means something needs fixing.
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
# .dsh holds scratch files and session state, never part of the published site.
PAGES = sorted(p for p in ROOT.rglob("*.html") if ".dsh" not in p.parts)


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []      # (href, line)
        self.images = []     # (src, has_alt, line)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.links.append((a["href"], line))
        if tag == "img" and "src" in a:
            self.images.append((a["src"], "alt" in a, line))


def parse(path):
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    page.close()
    return page


def main():
    errors = []
    checked_links = checked_images = 0
    pages = {}

    for path in PAGES:
        page = parse(path)
        pages[path] = page
        if len(page.ids) != len(set(page.ids)):
            dupes = {i for i in page.ids if page.ids.count(i) > 1}
            errors.append(f"{path.relative_to(ROOT)}: duplicate id(s) {sorted(dupes)}")
        for src, has_alt, line in page.images:
            checked_images += 1
            if not has_alt:
                errors.append(f"{path.relative_to(ROOT)}:{line}: <img> without alt: {src}")

    for path, page in pages.items():
        for href, line in page.links:
            parsed = urlparse(href)
            if parsed.scheme or href.startswith("//"):
                continue  # external
            if href.startswith("mailto:"):
                continue
            checked_links += 1
            target = (path.parent / parsed.path).resolve() if parsed.path else path
            if not target.exists():
                errors.append(f"{path.relative_to(ROOT)}:{line}: missing target {href}")
                continue
            if parsed.fragment:
                found = pages.get(target)
                if found is None or parsed.fragment not in found.ids:
                    errors.append(
                        f"{path.relative_to(ROOT)}:{line}: anchor #{parsed.fragment} not found in {target.name}"
                    )

    for path, page in pages.items():
        for src, _has_alt, line in page.images:
            parsed = urlparse(src)
            if parsed.scheme:
                continue
            if not (path.parent / parsed.path).resolve().exists():
                errors.append(f"{path.relative_to(ROOT)}:{line}: missing image {src}")

    print(f"pages: {len(PAGES)}  internal links: {checked_links}  images: {checked_images}")
    if errors:
        print(f"\n{len(errors)} problem(s):")
        for e in errors:
            print("  " + e)
        return 1
    print("all internal links resolve, all anchors exist, all images have alt text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
