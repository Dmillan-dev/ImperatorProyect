"""Render the current editable memory; preserve every historical PDF/receipt."""
from pathlib import Path
import html
import re
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Flowable, Image, PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[2]
DEST = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "output/pdf/IMPERATOR_Memoria_TFG_Local.pdf"
FONT = Path("C:/Windows/Fonts")
for name, filename in [("Arial", "arial.ttf"), ("Arial-Bold", "arialbd.ttf")]:
    pdfmetrics.registerFont(TTFont(name, str(FONT / filename)))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial", boldItalic="Arial-Bold")
NAVY, TEAL, PALE = [colors.HexColor(c) for c in ["#11283D", "#007F86", "#ECF6F6"]]
WIDTH = A4[0] - 100
BODY = ParagraphStyle("body", fontName="Arial", fontSize=11, leading=16.5, spaceAfter=10)
TITLE = ParagraphStyle("title", parent=BODY, fontName="Arial-Bold", fontSize=25, leading=31, textColor=NAVY, spaceAfter=20)
HEADING = ParagraphStyle("heading", parent=BODY, fontName="Arial-Bold", fontSize=16, leading=22, textColor=NAVY, spaceAfter=16)
CELL = ParagraphStyle("cell", parent=BODY, fontSize=9.5, leading=13, spaceAfter=0)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=9, leading=13, textColor=colors.HexColor("#536779"))


def inline(text):
    text = re.sub(r"\[([^]]+)\]\(([^)]+)\)", r"\1", text)
    text = html.escape(text.replace("\u2011", "-"))
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`([^`]+)`", r"\1", text)


def paragraph(text, style=BODY):
    return Paragraph(inline(text), style)


def markdown(text):
    result, block = [], []
    lines = text.splitlines()
    def flush():
        if block:
            result.append(paragraph(" ".join(block)))
            block.clear()
    index = 0
    while index < len(lines):
        line = lines[index].strip()
        if line.startswith("|"):
            flush()
            rows = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                values = [v.strip() for v in lines[index].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"[:\- ]+", v) for v in values):
                    rows.append([paragraph(v, CELL) for v in values])
                index += 1
            table = Table(rows, colWidths=[WIDTH/len(rows[0])]*len(rows[0]), repeatRows=1, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), PALE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LINEBELOW", (0, 0), (-1, 0), 0.6, TEAL),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
            ]))
            result.extend([table, Spacer(1, 10)])
            continue
        if not line:
            flush()
        else:
            block.append(line)
        index += 1
    flush()
    return result


class Architecture(Flowable):
    def __init__(self):
        super().__init__()
        self.width, self.height = WIDTH, 112

    def draw(self):
        c = self.canv
        labels = ["Next.js / Workspace", "Java / Spring Boot", "PostgreSQL / Flyway"]
        size = (WIDTH-24)/3
        for i, label in enumerate(labels):
            x = i*(size+12)
            c.setFillColor(PALE)
            c.setStrokeColor(TEAL)
            c.roundRect(x, 58, size, 36, 5, fill=1, stroke=1)
            c.setFillColor(NAVY)
            c.setFont("Arial-Bold", 9)
            c.drawCentredString(x+size/2, 73, label)
            if i < 2:
                c.line(x+size+1, 76, x+size+11, 76)
        c.setFont("Arial", 10)
        c.drawString(0, 30, "Dependencies: Adapters -> Application / ports -> Domain")
        c.drawString(0, 12, "Local, synthetic data; external providers disabled")


class DataModel(Flowable):
    def __init__(self):
        super().__init__()
        self.width, self.height = WIDTH, 116

    def draw(self):
        c = self.canv
        positions = [(0, 60), (170, 60), (340, 60), (170, 4)]
        labels = ["Evidence", "Decision", "Recommendation", "LedgerEntry"]
        for (x, y), label in zip(positions, labels):
            c.setFillColor(PALE)
            c.setStrokeColor(TEAL)
            c.roundRect(x, y, 150, 34, 4, fill=1, stroke=1)
            c.setFillColor(NAVY)
            c.setFont("Arial-Bold", 10)
            c.drawCentredString(x+75, y+13, label)
        for coords in [(150, 77, 170, 77), (320, 77, 340, 77), (245, 60, 245, 38)]:
            c.line(*coords)
        c.setFont("Arial", 9)
        c.drawString(0, 28, "Reference / evidence bridges")


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(TEAL)
    canvas.line(50, 42, A4[0]-50, 42)
    canvas.setFont("Arial", 8)
    canvas.setFillColor(NAVY)
    canvas.drawString(50, 28, "IMPERATOR | DAM | Local / synthetic | Functional source 7cfc02e")
    canvas.drawRightString(A4[0]-50, 28, str(doc.page))
    canvas.restoreState()


def main():
    source = (ROOT / "docs/tfg/08_LOCAL_MVP_MEMORY.md").read_text(encoding="utf-8-sig")
    parts = re.split(r"^## (.+)$", source, flags=re.M)
    sections = list(zip(parts[1::2], parts[2::2]))
    story = [Spacer(1, 95), paragraph("IMPERATOR", TITLE), paragraph("Memoria del proyecto local", HEADING),
             paragraph("Daniel Millan Perez | Desarrollo de Aplicaciones Multiplataforma"),
             paragraph("Evidencia, recomendación determinista, revisión humana y Decision Ledger"), Spacer(1, 24),
             paragraph("Edición de revisión: 8 diciembre 2026. Fuente funcional certificada: 7cfc02e."),
             paragraph("A-S3 certificado para cuatro imágenes exactas. A-S4 humana y revisión académica pendientes."),
             paragraph("R-20 local/sintético hasta 15/12/2026 00:00 Europe/Madrid. Sin autorización AWS, producción o datos reales."),
             PageBreak()]
    for title, body in sections[:2]:
        story.append(paragraph(title, HEADING))
        story.extend(markdown(body))
    story.extend([PageBreak(), paragraph("Índice de contenidos", HEADING)])
    for title, _ in sections[2:]:
        story.append(paragraph(title))
    story.append(PageBreak())
    for index, (title, body) in enumerate(sections[2:]):
        if index:
            story.append(PageBreak())
        story.append(paragraph(title, HEADING))
        story.extend(markdown(body))
        if title.startswith("8 "):
            story.extend([Spacer(1, 10), Architecture()])
        if title.startswith("10 "):
            story.extend([Spacer(1, 10), DataModel()])
        if title.startswith("13 "):
            path = ROOT / "backend-java/application/reviewdecision/ReviewDecisionUseCase.java"
            java = path.read_text(encoding="utf-8-sig")
            start = java.index("        Decision decision = decisionRepository.findByIdForUpdate")
            end = java.index("        List<LedgerEntry> history", start)
            code = "\n".join(line[8:] for line in java[start:end].strip("\n").splitlines())
            code_style = ParagraphStyle("code", fontName="Courier", fontSize=8, leading=12, backColor=PALE, borderPadding=8)
            story.extend([Spacer(1, 12), Preformatted(code, code_style), Spacer(1, 8),
                          paragraph("Fragmento propio: ReviewDecisionUseCase.java, fuente 7cfc02e. Bloqueo, coherencia, tiempo y actor se verifican en servidor.", SMALL)])
        if title.startswith("14 "):
            image = ROOT / "docs/tfg/evidence/2026-12-08-local-certification/04-realized-business-value.png"
            story.extend([Spacer(1, 8), Image(str(image), width=WIDTH, height=WIDTH*900/1440),
                          paragraph("Figura: lectura UI real del 8/12; cifras y actores sintéticos.", SMALL)])
    DEST.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(DEST), pagesize=A4, rightMargin=50, leftMargin=50, topMargin=50, bottomMargin=57,
                            title="IMPERATOR - Memoria TFG local", author="Daniel Millan Perez")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(DEST)


if __name__ == "__main__":
    main()
