#!/usr/bin/env python3
"""Post-process the built Quartz site (runs in GitHub Actions after the build).

- Adds the tags iOS needs to install the site as a home-screen web app.
- Makes PDF / attachment links open in a new sheet (Safari's native PDF viewer,
  with zoom, search and "Save to Files"), instead of replacing the app view.
- Adds an "Open PDF" button above every embedded PDF (iPhone Safari only renders
  the first page of an embedded PDF, so the embed is hidden on small screens).

Usage: python .site/postprocess.py <built-site-dir> "<app title>"
"""
import json
import re
import sys
from pathlib import Path

ATTACHMENT_EXT = r"pdf|zip|pptx|docx|xlsx|ipynb"
A_TAG = re.compile(r"<a\b([^>]*?)\bhref=\"([^\"]+\.(?:%s))(#[^\"]*)?\"([^>]*)>" % ATTACHMENT_EXT, re.I)
PDF_IFRAME = re.compile(r"<iframe\b[^>]*\bsrc=\"([^\"]+\.pdf)\"[^>]*class=\"pdf\"[^>]*>\s*</iframe>", re.I)


def head_tags(prefix: str, title: str) -> str:
    return (
        f'<link rel="manifest" href="{prefix}manifest.webmanifest"/>'
        f'<link rel="apple-touch-icon" href="{prefix}static/apple-touch-icon.png"/>'
        '<meta name="mobile-web-app-capable" content="yes"/>'
        '<meta name="apple-mobile-web-app-capable" content="yes"/>'
        f'<meta name="apple-mobile-web-app-title" content="{title}"/>'
        '<meta name="apple-mobile-web-app-status-bar-style" content="default"/>'
        '<meta name="theme-color" media="(prefers-color-scheme: light)" content="#faf8f8"/>'
        '<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#161618"/>'
    )


def fix_link(m: re.Match) -> str:
    before, href, frag, after = m.group(1), m.group(2), m.group(3) or "", m.group(4)
    attrs = before + after
    extra = ""
    if "target=" not in attrs:
        extra += ' target="_blank" rel="noopener"'
    if "data-router-ignore" not in attrs:
        extra += " data-router-ignore"
    return f'<a{before}href="{href}{frag}"{after}{extra}>'


def add_pdf_button(m: re.Match) -> str:
    src = m.group(1)
    # lazy: the iframe is hidden on phones, so it never loads there
    iframe = m.group(0).replace("<iframe", '<iframe loading="lazy"', 1)
    return (
        f'<a class="pdf-open" href="{src}" target="_blank" rel="noopener" data-router-ignore>'
        "Open PDF ↗</a>" + iframe
    )


def main() -> None:
    out = Path(sys.argv[1]).resolve()
    title = sys.argv[2] if len(sys.argv) > 2 else "Vault"
    pages = 0
    for html in out.rglob("*.html"):
        depth = len(html.relative_to(out).parts) - 1
        prefix = "../" * depth if depth else "./"
        text = html.read_text(encoding="utf-8")
        new = text.replace("</head>", head_tags(prefix, title) + "</head>", 1)
        new = PDF_IFRAME.sub(add_pdf_button, new)
        new = A_TAG.sub(fix_link, new)
        if new != text:
            html.write_text(new, encoding="utf-8")
            pages += 1

    manifest = {
        "name": title,
        "short_name": title,
        "start_url": "./",
        "scope": "./",
        "display": "standalone",
        "background_color": "#faf8f8",
        "theme_color": "#faf8f8",
        "icons": [
            {"src": "static/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "static/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    (out / "manifest.webmanifest").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    # GitHub Pages: serve files/folders starting with "_" as-is
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Post-processed {pages} HTML pages.")


if __name__ == "__main__":
    main()
