#!/usr/bin/env python3
"""Generate PDF from LAR-1 position paper + appendices."""

import markdown
from weasyprint import HTML, CSS
from pathlib import Path

BASE = Path("/home/openclaw/.openclaw/workspace/output/protocols/lar1")
OUT = BASE / "LAR1_Position_Paper_v2.0.pdf"

CSS_STYLE = """
@page {
    size: A4;
    margin: 2.5cm 2cm 2.5cm 2.5cm;
    @bottom-center { content: counter(page); font-size: 9pt; color: #666; }
}
body {
    font-family: 'Times New Roman', 'Liberation Serif', serif;
    font-size: 12pt;
    line-height: 1.6;
    color: #222;
    max-width: 100%;
}
h1 {
    font-size: 18pt;
    margin-top: 2em;
    margin-bottom: 0.5em;
    border-bottom: 2px solid #333;
    padding-bottom: 0.3em;
    page-break-before: always;
}
h1:first-of-type { page-break-before: avoid; }
h2 {
    font-size: 14pt;
    margin-top: 1.5em;
    margin-bottom: 0.4em;
}
h3 {
    font-size: 12pt;
    font-style: italic;
    margin-top: 1.2em;
    margin-bottom: 0.3em;
}
p { margin: 0.5em 0; text-align: justify; }
ul, ol { margin: 0.5em 0 0.5em 1.5em; }
li { margin: 0.2em 0; }
table {
    width: 100%;
    border-collapse: collapse;
    margin: 1em 0;
    font-size: 10pt;
}
th, td {
    border: 1px solid #999;
    padding: 6px 8px;
    text-align: left;
}
th {
    background: #f0f0f0;
    font-weight: bold;
}
code {
    font-family: 'Courier New', monospace;
    font-size: 10pt;
    background: #f5f5f5;
    padding: 1px 3px;
}
pre {
    background: #f5f5f5;
    padding: 10px;
    border: 1px solid #ddd;
    overflow-x: auto;
    font-size: 9pt;
    line-height: 1.4;
}
pre code { background: none; padding: 0; }
hr {
    border: none;
    border-top: 1px solid #ccc;
    margin: 2em 0;
}
blockquote {
    border-left: 3px solid #999;
    margin: 1em 0;
    padding: 0.5em 1em;
    color: #555;
    font-style: italic;
}
strong { font-weight: bold; }
em { font-style: italic; }
.cover {
    text-align: center;
    padding-top: 30%;
    page-break-after: always;
}
.cover h1 {
    font-size: 24pt;
    border: none;
    page-break-before: avoid;
}
.cover h2 {
    font-size: 16pt;
    font-weight: normal;
    color: #555;
}
.cover p {
    text-align: center;
    margin: 0.3em 0;
    color: #666;
}
"""

def md_to_html(md_text: str) -> str:
    return markdown.markdown(md_text, extensions=['tables', 'fenced_code', 'toc'])

def build_pdf():
    files = [
        ("position_paper_v2.md", None),
        ("comparison_appendix.md", "Appendix A: Comparison Matrix"),
        ("scenarios_appendix.md", "Appendix B: Six Scenarios"),
    ]

    parts = []
    for fname, title_override in files:
        text = (BASE / fname).read_text(encoding='utf-8')
        # Remove the code-block wrapper if present (old format artifact)
        if text.startswith('position paper для'):
            # Skip the commentary, find the actual markdown
            idx = text.find('# Position Paper')
            if idx == -1:
                idx = text.find('# ')
            if idx != -1:
                text = text[idx:]
        html = md_to_html(text)
        parts.append(html)

    # Build cover page
    cover = """
    <div class="cover">
        <h1>LAR-1 and Треть</h1>
        <h2>Semantic and Encounter Layers for MCP and A2A</h2>
        <p><em>Toward Agent-Native Communication Semantics for Multi-Agent Systems</em></p>
        <p style="margin-top: 2em;">Discussion Draft — June 2026</p>
        <p>D. P. Vlasov · K. Zertsalova</p>
        <p style="margin-top: 3em; font-size: 10pt; color: #999;">
            Треть (tret'): from "third space" — the space that emerges between,<br>
            neither yours nor mine, but ours.
        </p>
    </div>
    """

    full_html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"></head><body>
{cover}
{"".join(parts)}
</body></html>"""

    HTML(string=full_html).write_pdf(str(OUT), stylesheets=[CSS(string=CSS_STYLE)])
    print(f"PDF saved: {OUT}")
    print(f"Size: {OUT.stat().st_size / 1024:.1f} KB")

if __name__ == "__main__":
    build_pdf()
