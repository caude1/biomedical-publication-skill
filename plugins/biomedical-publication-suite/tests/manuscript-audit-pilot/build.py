"""Rebuild the synthetic Word manuscript, PDF exports and two-sheet source workbook.

Requires python-docx, openpyxl, and reportlab.
"""
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Inches, Pt
from openpyxl import Workbook
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parent
PACKET = ROOT / "packet"


def new_document():
    doc = Document()
    sec = doc.sections[0]
    sec.header.paragraphs[0].text = "COAST HAND NETWORK    |    RESEARCH DRAFT"
    sec.top_margin, sec.bottom_margin = Inches(.78), Inches(.8)
    doc.styles["Normal"].font.name = "Liberation Serif"
    doc.styles["Normal"].font.size = Pt(11)
    doc.core_properties.author = "Coast Hand Network (synthetic)"
    return doc


def write_table(doc, rows):
    table = doc.add_table(rows=0, cols=len(rows[0]))
    table.style = "Light Shading Accent 1"
    for row in rows:
        for cell, value in zip(table.add_row().cells, row):
            cell.text = value


def manuscript():
    doc = new_document()
    doc.add_heading("Scheduling and 30-day attendance after fracture referral", 0)
    doc.add_heading("Abstract", 1)
    doc.add_paragraph("We compared two consecutive scheduling periods for adults referred after a distal radius fracture. Among all eligible referrals, 30-day attendance was 80% during the coordinator period and 70% during standard scheduling.")
    doc.add_heading("Introduction", 1)
    doc.add_paragraph("An earlier registry described variation in 30-day attendance by successful telephone contact [1]. Referral programs have documented evening appointment availability and protocols for a second contact attempt [2,3]. Nationally, lack of telephone access accounts for most missed fracture-clinic appointments.")
    doc.add_heading("Methods", 1)
    doc.add_paragraph("We included consecutive adult referrals and defined the primary endpoint as a completed visit within 30 days of referral. Exposure was assigned by calendar period according to the service implementation date. Emergency department use within 30 days was a prespecified additional endpoint.")
    doc.add_page_break()
    doc.add_heading("Results", 1)
    doc.add_paragraph("The two periods included 355 eligible referrals. Seventy-two of 180 referrals in the coordinator period and 84 of 175 in the standard period attended by day 30.")
    doc.add_heading("Table 1. Referral volume and attendance", 2)
    write_table(doc, [("Measure", "Coordinator", "Standard"), ("All eligible referrals, n", "180", "175"), ("Reached by telephone, n", "90", "120"), ("Attended by day 30, n", "72", "84")])
    doc.add_paragraph("For comparison, the regional scheduling survey reported a median of 6 days from referral to the completed visit [2].")
    doc.add_heading("Discussion", 1)
    doc.add_paragraph("Ward reported an adjusted risk ratio of 1.40 for attendance comparing reached with unreached referrals [1]. Bera reported a 12-percentage-point 30-day attendance difference between the North and South services [4]. In a separate interview sample, 9 of 32 patients lacked a working telephone [5].")
    doc.add_heading("References", 1)
    for line in [
        "1. Ward K. Contact and hand-clinic attendance in a referral registry. Journal of Referral Medicine. 2023.",
        "2. Neri G. Scheduling practices across fracture referral services. Health Services Field Reports. 2022.",
        "3. Bell P. A follow-up call protocol in community fracture care. Journal of Clinic Operations. 2022.",
        "4. Bera J. Attendance under two referral services. Outpatient Care Reports. 2024.",
        "5. Sen A. Access to telephone scheduling after outpatient referral. Access to Care Bulletin. 2021.",
    ]:
        doc.add_paragraph(line)
    return doc


def supplement():
    doc = new_document()
    doc.add_heading("Supplementary appendix", 0)
    doc.add_heading("eTable 1. Selected comparison points in published programs", 1)
    write_table(doc, [("Source", "Finding"), ("North and South referral services [4]", "North minus South attendance difference of 12 percentage points at 30 days and 4 percentage points at 7 days."), ("Community call protocol [3]", "Permitted at most two telephone attempts per referral.")])
    return doc


def source_workbook():
    book = Workbook()
    offer = book.active
    offer.title = "Appointment offers"
    visits = book.create_sheet("Completed visits")
    for sheet, rows in [
        (offer, [("Metric", "Origin", "Endpoint", "Population", "Median days"), ("Offer interval", "Referral received", "First offered appointment", "All 210 referrals", 6)]),
        (visits, [("Metric", "Origin", "Endpoint", "Population", "Median days"), ("Visit interval", "Referral received", "First completed visit", "132 attendees", 11)]),
    ]:
        for row in rows:
            sheet.append(row)
        for col, width in zip("ABCDE", (20, 22, 27, 26, 16)):
            sheet.column_dimensions[col].width = width
    book.save(PACKET / "sources" / "neri-appendix.xlsx")


def export_pdf(doc, path):
    # Render the exact Word paragraph/cell contents in order, using its explicit page breaks.
    styles = getSampleStyleSheet()
    contents = []
    for item in doc.iter_inner_content():
        if hasattr(item, "rows"):
            data = [[Paragraph(escape(c.text), styles["BodyText"]) for c in row.cells] for row in item.rows]
            widths = [210, 125, 125] if len(data[0]) == 3 else [160, 300]
            table = Table(data, colWidths=widths)
            table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dce5ec")),
                                       ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                       ("LINEBELOW", (0, -1), (-1, -1), .5, colors.grey)]))
            contents.extend([table, Spacer(1, 5)])
        elif item._p.xpath('.//w:br[@w:type="page"]'):
            contents.append(PageBreak())
        else:
            style_name = {"Title": "Title", "Heading 1": "Heading1", "Heading 2": "Heading2"}.get(item.style.name, "BodyText")
            contents.append(Paragraph(escape(item.text), styles[style_name]))
    def running_text(canvas, document):
        canvas.setFont("Helvetica", 8)
        canvas.drawString(65, 760, "COAST HAND NETWORK    |    RESEARCH DRAFT")
        canvas.drawRightString(545, 30, str(document.page))
    pdf = SimpleDocTemplate(str(path), pagesize=letter, topMargin=48, bottomMargin=45)
    pdf.build(contents, onFirstPage=running_text, onLaterPages=running_text)


if __name__ == "__main__":
    source_workbook()
    main = manuscript()
    main.save(PACKET / "manuscript.docx")
    export_pdf(main, PACKET / "manuscript.pdf")
    export_pdf(supplement(), PACKET / "supplement.pdf")
