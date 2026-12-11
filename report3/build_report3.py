"""Render report3/REPORT3.md, the final report as submitted (Report 3), to a PDF with the figures placed, via Chrome headless.

Copy of build_final_report.py with the file names changed, page numbers and slightly tighter spacing.

No pandoc on this machine, so markdown -> styled HTML -> print-to-pdf. Figures are referenced in
the markdown as [[FIG:n|file|caption]] and expanded here, so the prose and the figure order
cannot drift apart.

Usage:  python3 report3/build_report3.py      # from the repo root
"""
import base64
import os
import re
import subprocess

import markdown

SRC, HTML, PDF = "report3/REPORT3.md", "report3/report3.html", "report3/Mandadi_Khalsa_Report3.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

CSS = """
@page { size: letter; margin: 0.75in 0.8in;
        @bottom-center { content: counter(page); font-size: 8pt; color: #44474d; } }
body { font-family: "Avenir Next", Helvetica, Arial, sans-serif; font-size: 10pt;
       line-height: 1.21; color: #14161A; }
h1 { font-size: 17pt; margin: 0 0 2pt 0; line-height: 1.2; }
h2 { font-size: 12pt; margin: 8pt 0 3pt 0; }
h3 { font-size: 10.5pt; margin: 6pt 0 2pt 0; }
/* never strand a heading at the foot of a page, and keep stray single lines together */
h1, h2, h3 { page-break-after: avoid; }
p { orphans: 2; widows: 2; }
p  { margin: 0 0 5pt 0; text-align: justify; }
figure { margin: 7pt 0; page-break-inside: avoid; text-align: center; }
figure img { width: 60%; }
figcaption { font-size: 8.5pt; text-align: left; color: #44474d; margin-top: 3pt; line-height: 1.3; }
p.tblcap { font-size: 8.5pt; color: #44474d; margin: 9pt 0 2pt 0; line-height: 1.3; page-break-after: avoid; break-after: avoid; }
table { border-collapse: collapse; font-size: 9.5pt; margin: 7pt 0; page-break-inside: avoid; }
th, td { border-bottom: 1px solid #ccc; padding: 3pt 10pt 3pt 0; text-align: left; }
.meta { font-size: 10pt; margin: 0 0 3pt 0; }
/* references and appendix are excluded from the 5-page count, so start them
   on a fresh page: it stops the heading orphaning and makes the boundary clear */
h2.excluded { page-break-before: always; }
div.tblwrap { page-break-inside: avoid; break-inside: avoid; }
"""


def fig(m):
    n, path, cap, width = m.group(1), m.group(2), m.group(3), m.group(4)
    b64 = base64.b64encode(open(path, "rb").read()).decode()
    style = f' style="width:{width}%"' if width else ""
    return (f'<figure><img src="data:image/png;base64,{b64}"{style}>'
            f'<figcaption><b>Fig. {n}.</b> {cap}</figcaption></figure>')


src = open(SRC).read()
# [[FIG:n|file|caption]] or [[FIG:n|file|caption|width percent]]
src = re.sub(r"\[\[FIG:([A-Z]?\d+)\|([^|]+)\|([^|\]]+)(?:\|(\d+))?\]\]", fig, src)
body = markdown.markdown(src, extensions=["tables"])
# every table caption is styled, and kept on the same page as its table
body = re.sub(r"<p><strong>(Table [A-Z]?\d+\.)</strong>(.*?)</p>\s*(<table>.*?</table>)",
              r'<div class="tblwrap"><p class="tblcap"><strong>\1</strong>\2</p>\3</div>', body,
              flags=re.S)
body = body.replace("<h2>6. References</h2>", '<h2 class="excluded">6. References</h2>')
open(HTML, "w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head>"
                      f"<body>{body}</body></html>")

subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={PDF}", os.path.abspath(HTML)],
               check=True, capture_output=True)
out = subprocess.run(["pdfinfo", PDF], capture_output=True, text=True).stdout
pages = [l for l in out.split("\n") if l.startswith("Pages")]
print(f"wrote {PDF}  ({pages[0] if pages else '?'})")
