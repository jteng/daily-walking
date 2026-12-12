"""Render the published Book Study plan into a fresh static site build directory."""
import argparse
from collections import defaultdict
from html import escape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

PLAN = Path(__file__).resolve().parents[1] / "plans" / "books.json"
SITE_URL = "https://jteng.github.io/daily-walking"
LANGUAGES = {"zh": "zh-Hans", "en": "en"}
STYLE = """body{max-width:46rem;margin:2rem auto;padding:0 1rem;font:1.1rem/1.8 system-ui}
h1,h2{line-height:1.35}blockquote{margin-left:0;border-left:3px solid #849e89;padding-left:1rem}
nav a{margin-right:1rem}li{margin:.3rem 0}"""


def write_page(site, route, language, title, body, head):
    directory = site / route
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "index.html").write_text(f"""<!doctype html>
<html lang="{language}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
{head}
<style>{STYLE}</style></head>
<body>{body}</body></html>
""", encoding="utf-8")


def build(site, base_url):
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    books = {book["number"]: book for book in plan["books"]}
    listings = defaultdict(list)
    pages = {"study/"}
    for entry in plan["entries"]:
        book = books[entry["book"]]
        slug = book["name_en"].lower().replace(" ", "-")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"Invalid book slug: {slug!r}")
        chapter = entry["chapter"]
        if type(chapter) is not int or chapter < 0:
            raise ValueError(f"Invalid chapter: {chapter!r}")
        subpath = f"{slug}/{chapter or 'introduction'}/"
        links = []
        for lang, locale in LANGUAGES.items():
            route = f"study/{subpath}{lang}/"
            if route in pages:
                raise ValueError(f"Duplicate chapter URL: {route}")
            pages.add(route)
            suffix = "_en" if lang == "en" else ""
            label = entry["toc" + suffix]
            title = f"{label} · {entry['title' + suffix]}"
            content = entry["content" + suffix]
            if not content.strip():
                raise ValueError(f"Missing article: {route}")
            article = re.sub(r'<div class="section-title">(.*?)</div>', r'<h2>\1</h2>', content)
            alternate, index_label, language_label = (
                ("en", "逐卷研读目录", "English") if lang == "zh" else ("zh", "Book Study index", "中文")
            )
            nav = (f'<nav><a href="../../../">{index_label}</a>'
                   f'<a href="../{alternate}/" lang="{LANGUAGES[alternate]}">{language_label}</a></nav>')
            head = [f'<link rel="canonical" href="{escape(base_url)}/{route}">']
            for code, tag in LANGUAGES.items():
                head.append(f'<link rel="alternate" hreflang="{tag}" href="{escape(base_url)}/study/{subpath}{code}/">')
            write_page(site, route, locale, title,
                       f"{nav}<main><article><h1>{escape(title)}</h1>{article}</article></main>", "\n".join(head))
            links.append(f'<a lang="{locale}" href="{subpath}{lang}/">{escape(label)}</a>')
        listings[book["number"]].append("<li>" + " · ".join(links) + "</li>")

    sections = []
    for number, items in sorted(listings.items()):
        book = books[number]
        sections.append(f'<section><h2><span lang="zh-Hans">{escape(book["name"])}</span> · '
                        f'{escape(book["name_en"])}</h2><ul>{"".join(items)}</ul></section>')
    write_page(site, "study/", "en", "Book Study · 逐卷研读",
               '<main><h1>Book Study · <span lang="zh-Hans">逐卷研读</span></h1>' +
               "\n".join(sections) + "</main>", f'<link rel="canonical" href="{escape(base_url)}/study/">')
    sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for route in sorted(pages):
        ET.SubElement(ET.SubElement(sitemap, "url"), "loc").text = f"{base_url}/{route}"
    ET.ElementTree(sitemap).write(site / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    print(f"Rendered {len(pages) - 1} chapter pages and a bilingual index.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path, help="fresh site output directory")
    parser.add_argument("--base-url", default=SITE_URL)
    args = parser.parse_args()
    build(args.site, args.base_url.rstrip("/"))
