#!/usr/bin/env python3
"""Genera il blog statico della PoC ransomNews.

Legge i file markdown in content/, li converte in pagine HTML usando i
template in templates/, e genera una pagina indice ordinata per data.
Output in _site/. Nessun database, nessun pannello: solo file.
"""
import shutil
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
TEMPLATES = ROOT / "templates"
OUT = ROOT / "_site"


def parse(md_file: Path):
    """Separa il front matter (tra due righe ---) dal corpo markdown."""
    text = md_file.read_text(encoding="utf-8")
    meta = {"title": md_file.stem, "date": "", "description": ""}
    body = text
    if text.startswith("---"):
        head, sep, rest = text[3:].partition("---")
        if sep:
            body = rest
            for line in head.strip().splitlines():
                key, _, value = line.partition(":")
                meta[key.strip()] = value.strip().strip('"')
    html = markdown.markdown(body, extensions=["tables", "fenced_code"])
    return meta, html


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    page_tpl = (TEMPLATES / "page.html").read_text(encoding="utf-8")
    index_tpl = (TEMPLATES / "index.html").read_text(encoding="utf-8")

    entries = []
    for md_file in sorted(CONTENT.glob("*.md")):
        meta, html = parse(md_file)
        slug = md_file.stem
        page = (
            page_tpl.replace("{{title}}", meta["title"])
            .replace("{{date}}", meta["date"])
            .replace("{{content}}", html)
        )
        (OUT / f"{slug}.html").write_text(page, encoding="utf-8")
        entries.append({**meta, "slug": slug})

    entries.sort(key=lambda e: e["date"], reverse=True)
    items = "\n".join(
        '<li><span class="date">{date}</span>'
        '<a href="{slug}.html">{title}</a>'
        "<p>{description}</p></li>".format(**e)
        for e in entries
    )
    index_page = index_tpl.replace("{{items}}", items).replace(
        "{{count}}", str(len(entries))
    )
    (OUT / "index.html").write_text(index_page, encoding="utf-8")
    print(f"OK: {len(entries)} pagine + indice generati in {OUT}")


if __name__ == "__main__":
    main()
