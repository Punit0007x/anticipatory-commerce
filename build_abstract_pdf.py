"""Build a print-ready PDF of SUBMISSION_ABSTRACT.md (max 500 words).

Usage:
    python3 build_abstract_pdf.py

Requires Google Chrome for the PDF render and pypdf for verification.
"""
import re
import subprocess
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
MD_PATH = ROOT / "SUBMISSION_ABSTRACT.md"
HTML_PATH = ROOT / "SUBMISSION_ABSTRACT.html"
PDF_PATH = ROOT / "SUBMISSION_ABSTRACT.pdf"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")


def inline(text: str) -> str:
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)
    return text


def markdown_to_html(md: str) -> str:
    out, para, list_type, items = [], [], None, []

    def flush_para():
        nonlocal para
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []

    def flush_list():
        nonlocal list_type, items
        if list_type and items:
            tag = list_type
            out.append("<%s>%s</%s>" % (tag, "".join("<li>" + inline(i) + "</li>" for i in items), tag))
        list_type, items = None, []

    for raw in md.splitlines():
        line = raw.strip()
        if not line:
            flush_para()
            flush_list()
            continue
        if line.startswith("### "):
            flush_para(); flush_list()
            out.append("<h3>" + inline(line[4:]) + "</h3>")
        elif line.startswith("## "):
            flush_para(); flush_list()
            out.append("<h2>" + inline(line[3:]) + "</h2>")
        elif line.startswith("# "):
            flush_para(); flush_list()
            out.append("<h1>" + inline(line[2:]) + "</h1>")
        elif line.startswith("- "):
            flush_para()
            if list_type != "ul":
                flush_list(); list_type = "ul"
            items.append(line[2:])
        elif re.match(r"^\d+\.\s", line):
            flush_para()
            if list_type != "ol":
                flush_list(); list_type = "ol"
            items.append(re.sub(r"^\d+\.\s", "", line))
        else:
            flush_list()
            para.append(line)
    flush_para()
    flush_list()
    return "\n".join(out)


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Round 1 Abstract — Anticipatory Commerce Agent (AgentX PS1)</title>
<style>
  @page { size: A4; margin: 12mm 15mm 10mm; }
  * { box-sizing: border-box; }
  html, body { margin: 0; padding: 0; }
  body {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif;
    color: #241B14; font-size: 9.9pt; line-height: 1.39;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }
  .eyebrow {
    font-size: 7.6pt; letter-spacing: .14em; text-transform: uppercase;
    color: #A8471F; font-weight: 700; margin-bottom: 5px;
  }
  h1 {
    font-family: Georgia, "Times New Roman", serif; font-weight: 700;
    font-size: 17.5pt; line-height: 1.12; color: #2C2119;
    margin: 0 0 3px; letter-spacing: -.01em;
  }
  .meta { font-size: 8.4pt; color: #6E5B4B; margin-bottom: 7px; }
  .rule { height: 2.2px; background: #A8471F; margin: 0 0 8px; border-radius: 2px; }
  .kpis {
    display: flex; gap: 6px; margin: 0 0 9px;
  }
  .kpi {
    flex: 1; border: 1px solid #E6D8C2; border-top: 2.2px solid #456F10;
    border-radius: 6px; padding: 4px 7px 5px; background: #FBF7F0;
  }
  .kpi.c { border-top-color: #A8471F; }
  .kpi .v { font-family: Georgia, serif; font-size: 13.5pt; font-weight: 700; color: #047857; line-height: 1; }
  .kpi.c .v { color: #A8471F; }
  .kpi .l { font-size: 6.8pt; letter-spacing: .06em; text-transform: uppercase; color: #6E5B4B; margin-top: 2px; }
  h2 {
    font-family: Georgia, serif; font-size: 11pt; color: #7F3517;
    margin: 9px 0 3px; break-after: avoid;
  }
  h2::before { content: ""; display: inline-block; width: 4px; height: 10px; background: #A8471F; margin-right: 6px; vertical-align: -1px; border-radius: 1px; }
  p { margin: 0 0 4.5px; text-align: justify; hyphens: auto; }
  ol, ul { margin: 1px 0 4px; padding-left: 17px; }
  li { margin: 0 0 3px; text-align: justify; break-inside: avoid; }
  strong { color: #2C2119; }
  code {
    font-family: "SF Mono", Menlo, Consolas, monospace; font-size: 8.7pt;
    background: #F3EADA; color: #7F3517; padding: 0 3px; border-radius: 3px;
  }
  em { color: #6E5B4B; }
  footer {
    margin-top: 8px; padding-top: 5px; border-top: 1px solid #E6D8C2;
    font-size: 7.4pt; color: #7A6650; display: flex; justify-content: space-between;
  }
</style>
</head>
<body>
  <div class="eyebrow">Techfest IIT Bombay 2026–27 · AgentX · Challenge 1</div>
  __BODY__
  <footer><span>Anticipatory Commerce Agent · AgentX PS1</span><span>Abstract word count: __WORDS__ / 500</span></footer>
</body>
</html>
"""

KPIS = """
<div class="kpis">
  <div class="kpi"><div class="v">100.0%</div><div class="l">Final accuracy</div></div>
  <div class="kpi c"><div class="v">0</div><div class="l">Wrong commits</div></div>
  <div class="kpi"><div class="v">1.00</div><div class="l">Searches / request</div></div>
  <div class="kpi c"><div class="v">43.9</div><div class="l">Official score</div></div>
</div>
"""


def main() -> None:
    md = MD_PATH.read_text(encoding="utf-8")
    body = markdown_to_html(md)
    body = re.sub(r"(</h1>)", r"\1\n<div class=\"meta\">Round 1 Submission Abstract · AgentX PS1</div>\n<div class=\"rule\"></div>" + KPIS, body, count=1)

    # First pass with a placeholder, then inject the measured word count.
    html = TEMPLATE.replace("__BODY__", body).replace("__WORDS__", "000")
    HTML_PATH.write_text(html, encoding="utf-8")

    if not CHROME.exists():
        raise SystemExit("Google Chrome not found at %s" % CHROME)

    subprocess.run(
        [
            str(CHROME), "--headless=new", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", "--virtual-time-budget=5000",
            "--print-to-pdf=%s" % PDF_PATH, HTML_PATH.as_uri(),
        ],
        check=True, capture_output=True,
    )

    reader = PdfReader(str(PDF_PATH))
    text = "\n".join((page.extract_text() or "") for page in reader.pages)
    words = len(re.findall(r"\S+", text))
    html = html.replace("000 / 500", "%d / 500" % words)
    HTML_PATH.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            str(CHROME), "--headless=new", "--disable-gpu", "--no-sandbox",
            "--no-pdf-header-footer", "--virtual-time-budget=5000",
            "--print-to-pdf=%s" % PDF_PATH, HTML_PATH.as_uri(),
        ],
        check=True, capture_output=True,
    )

    reader = PdfReader(str(PDF_PATH))
    text = "\n".join((page.extract_text() or "") for page in reader.pages)
    words = len(re.findall(r"\S+", text))
    print("PDF:      %s" % PDF_PATH.name)
    print("Pages:    %d" % len(reader.pages))
    print("Words:    %d / 500" % words)
    if words > 500:
        raise SystemExit("Abstract exceeds 500 words (counted %d)." % words)


if __name__ == "__main__":
    main()
