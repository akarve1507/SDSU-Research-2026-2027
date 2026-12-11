"""Build the S3 2027 abstract PDF for Prof. Vaidya's review from notes/s3/2027_S3_abstract_draft.md."""
import re, pathlib
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

root = pathlib.Path(__file__).resolve().parents[1]
md = (root / "notes/s3/2027_S3_abstract_draft.md").read_text()
title = re.search(r"\*\*Title:\*\* (.+)", md).group(1).strip()
body = [l for l in md.split("\n") if l.startswith("Dengue is spread")][0].strip()
assert len(body) <= 2100 and len(body.split()) <= 350

F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Serif", F + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B", F + "DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Sans", F + "DejaVuSans.ttf"))

small = ParagraphStyle("s", fontName="Sans", fontSize=9, leading=12, textColor="#555555", alignment=TA_CENTER)
ttl = ParagraphStyle("t", fontName="Serif-B", fontSize=15, leading=20, alignment=TA_CENTER, textColor="#1f2a44")
auth = ParagraphStyle("a", fontName="Serif", fontSize=11, leading=15, alignment=TA_CENTER)
head = ParagraphStyle("h", fontName="Serif-B", fontSize=11.5, leading=15, textColor="#1f2a44")
txt = ParagraphStyle("b", fontName="Serif", fontSize=11, leading=16.5, alignment=TA_JUSTIFY)
foot = ParagraphStyle("f", fontName="Sans", fontSize=8.5, leading=11, textColor="#666666")

out = root / "presentations/2026-12-s3-abstract/S3_2027_abstract_Karve.pdf"
doc = SimpleDocTemplate(str(out), pagesize=letter, leftMargin=1*inch, rightMargin=1*inch,
                        topMargin=0.9*inch, bottomMargin=0.9*inch,
                        title="S3 2027 abstract: " + title, author="Anusha A. Karve")
story = [
    Paragraph("SDSU Student Symposium (S3) 2027 · Abstract draft for faculty mentor review", small),
    Spacer(1, 18),
    Paragraph(title, ttl), Spacer(1, 10),
    Paragraph("Anusha A. Karve", auth),
    Paragraph("Faculty mentor: Prof. Naveen K. Vaidya, Department of Mathematics and Statistics, San Diego State University", auth),
    Spacer(1, 22),
    Paragraph("Abstract", head), Spacer(1, 6),
    Paragraph(body, txt), Spacer(1, 20),
    Paragraph(f"Length: {len(body.split())} words, {len(body):,} characters (S3 limit: 350 words, 2,100 characters). "
              "Category: quantitative analysis. Submission deadline: 11:59 pm, December 11, 2026.", foot),
]
doc.build(story)
print(out)
