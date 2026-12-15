from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, Preformatted, PageBreak
)
from xml.sax.saxutils import escape
import markdown

BASE_DIR = Path(__file__).resolve().parent

DOC_PATH = BASE_DIR / "Documentation" / "PS14_Technical_Documentation.md"
PDF_PATH = BASE_DIR / "PDF" / "PS14_Technical_Documentation.pdf"

PDF_PATH.parent.mkdir(parents=True, exist_ok=True)

text = DOC_PATH.read_text(encoding="utf-8")

html = markdown.markdown(
    text,
    extensions=["tables", "fenced_code"]
)

from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")

doc = SimpleDocTemplate(
    str(PDF_PATH),
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="MainTitle",
    parent=styles["Title"],
    fontSize=18,
    leading=23,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading2"],
    fontSize=13,
    leading=17,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=7
))

styles.add(ParagraphStyle(
    name="SubSection",
    parent=styles["Heading3"],
    fontSize=11,
    leading=14,
    textColor=colors.HexColor("#24527A"),
    spaceBefore=9,
    spaceAfter=5
))

styles.add(ParagraphStyle(
    name="BodyCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=14,
    spaceAfter=7
))

styles.add(ParagraphStyle(
    name="CodeCustom",
    fontName="Courier",
    fontSize=8,
    leading=10,
    leftIndent=8,
    spaceAfter=8
))

story = []

for element in soup.contents:
    if getattr(element, "name", None) is None:
        continue

    tag = element.name
    content = element.get_text(" ", strip=True)

    if tag == "h1":
        story.append(Paragraph(escape(content), styles["MainTitle"]))

    elif tag == "h2":
        story.append(Paragraph(escape(content), styles["Section"]))

    elif tag == "h3":
        story.append(Paragraph(escape(content), styles["SubSection"]))

    elif tag == "p":
        story.append(Paragraph(escape(content), styles["BodyCustom"]))

    elif tag in ["ul", "ol"]:
        for index, item in enumerate(element.find_all("li", recursive=False), 1):
            bullet = "•" if tag == "ul" else f"{index}."
            story.append(
                Paragraph(
                    f"{bullet} {escape(item.get_text(' ', strip=True))}",
                    styles["BodyCustom"]
                )
            )

    elif tag == "pre":
        code = element.get_text()
        story.append(Preformatted(code, styles["CodeCustom"]))

    elif tag == "table":
        rows = []
        for tr in element.find_all("tr"):
            cells = [
                Paragraph(escape(cell.get_text(" ", strip=True)), styles["BodyCustom"])
                for cell in tr.find_all(["th", "td"], recursive=False)
            ]
            rows.append(cells)

        if rows:
            table = Table(rows, repeatRows=1)
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAF7")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.HexColor("#17365D")),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(table)
            story.append(Spacer(1, 10))

    story.append(Spacer(1, 4))

def add_page_number(canvas, document):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(550, 25, f"Page {document.page}")
    canvas.restoreState()

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("PDF CREATED SUCCESSFULLY!")
print(PDF_PATH)