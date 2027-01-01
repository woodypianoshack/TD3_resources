#!/usr/bin/env python3
"""Convert saved web articles (reference/web-articles/*.html) and one-page PDFs there to Markdown.

Save the page from a browser first (File > Save). Adapted from the SEQTRAK_resources script.
Needs: pip install markdownify beautifulsoup4; poppler's pdftotext for PDFs.
Usage: python3 scripts/convert_web.py
"""
import re, subprocess
from pathlib import Path
from bs4 import BeautifulSoup
from markdownify import markdownify

DIR = Path(__file__).resolve().parent.parent / "reference" / "web-articles"
URLS = {  # PDFs carry no source address of their own
    "TD-3-Programming.pdf": "https://airainfo.org/files/TD-3-Programming.pdf",
}

for html in sorted(DIR.glob("*.html")):
    soup = BeautifulSoup(html.read_text(encoding="utf-8", errors="replace"), "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else html.stem
    canon = soup.find("link", rel="canonical")
    url = canon["href"] if canon else ""
    body = soup.select_one("div.article_content") or soup.find("article") or soup.body
    for t in body.find_all(["script", "style", "nav", "form", "noscript", "svg", "iframe"]):
        t.decompose()
    for t in body.select(".related_articles"):
        t.decompose()
    md = markdownify(str(body), heading_style="ATX")
    md = re.sub(r"\n\s*\n\s*\n+", "\n\n", md).split("### Related Articles")[0].strip()
    out = html.with_suffix(".md")
    out.write_text(f"# {title}\n\nSource: {url}\nSaved from `{html.name}`. Local reference only.\n\n{md}\n", encoding="utf-8")
    print(f"{html.name} -> {out.name} ({len(md)} chars)")

for pdf in sorted(DIR.glob("*.pdf")):
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    lines = [re.sub(r"\s+", " ", l).strip() for l in text.replace("\f", "").splitlines()]
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    body = re.sub(r"(?m)^([123]\. .+)$", r"## \1", body)
    body = re.sub(r"(?m)^(?!##)(.+)$", r"\1  ", body)  # keep the PDF's line breaks
    out = pdf.with_suffix(".md")
    out.write_text(f"# {pdf.stem.replace('-', ' ')}\n\nSource: {URLS.get(pdf.name, '')}\nLocal reference only. "
                   f"Panel drawings in the PDF are not reproduced.\n\n{body}\n", encoding="utf-8")
    print(f"{pdf.name} -> {out.name} ({len(body)} chars)")
