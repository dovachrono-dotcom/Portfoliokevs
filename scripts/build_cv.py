"""Build Kevin's one-page resume with his approved formatting.

Requires ReportLab and pypdf. Run from any directory with Python.
Review the rendered PDF before updating the public website download.
"""

import argparse
import json
from html import escape
from pathlib import Path

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
PROFILE = json.loads((ROOT / "lib/profile.json").read_text(encoding="utf-8"))
CV = json.loads((ROOT / "lib/cv.json").read_text(encoding="utf-8"))
OUTPUT = ROOT / "output/pdf/Kevin_Mercado_CV.pdf"
EDITABLE = ROOT / "docs/kevin-mercado-cv.md"


def plain(text):
    return text.replace("\u2019", "'").replace("\u2013", "-").replace("\u2014", "-")


def safe(text):
    return escape(plain(text))


def build(output=OUTPUT):
    font_dir = Path("C:/Windows/Fonts")
    pdfmetrics.registerFont(TTFont("CVArial", str(font_dir / "arial.ttf")))
    pdfmetrics.registerFont(TTFont("CVArialBold", str(font_dir / "arialbd.ttf")))
    pdfmetrics.registerFontFamily("CVArial", normal="CVArial", bold="CVArialBold")
    body = ParagraphStyle(
        "Body", fontName="CVArial", fontSize=10, leading=13,
        textColor=colors.black, spaceAfter=0,
    )
    styles = {
        "body": body,
        "name": ParagraphStyle("Name", parent=body, fontName="CVArialBold", fontSize=16, leading=22),
        "section": ParagraphStyle("Section", parent=body, fontName="CVArialBold", fontSize=11, leading=14, spaceBefore=10, spaceAfter=5),
        "bullet": ParagraphStyle("Bullet", parent=body, leftIndent=14, bulletIndent=2, bulletFontName="CVArial", bulletFontSize=10),
    }
    story = []
    markdown = [f'# {PROFILE["name"].upper()}', ""]
    text_lines = [PROFILE["name"].upper(), ""]

    def p(text, style="body", bullet=False):
        return Paragraph(text, styles[style], bulletText="-" if bullet else None)

    def section(title, first, style="section"):
        content = first if isinstance(first, list) else [first]
        story.append(KeepTogether([p(title, style), *content]))
        markdown.extend([f"## {title}", ""])
        text_lines.extend([title, ""])

    story.append(p(safe(PROFILE["name"].upper()), "name"))
    contact_lines = [
        PROFILE["location"],
        f'{PROFILE["phone"]["display"]} | {PROFILE["email"]}',
        f'Birthday: {CV["birthday"]}',
    ]
    section("Contact Info", [p(safe(line)) for line in contact_lines])
    markdown.extend([*contact_lines, ""])
    text_lines.extend([*contact_lines, ""])

    if len(CV["summaryLines"]) != 3:
        raise ValueError("The professional summary must contain three lines.")
    section("Professional Summary", [p(safe(line)) for line in CV["summaryLines"]])
    markdown.extend([*CV["summaryLines"], ""])
    text_lines.extend([*CV["summaryLines"], ""])

    for index, work in enumerate(PROFILE["experience"]):
        block = [
            p(f'<b>{safe(work["role"])} | {safe(work["company"])}</b> <font size="9">| {safe(work["period"])}</font>'),
            *[p(safe(duty), "bullet", bullet=True) for duty in work["duties"]],
        ]
        if index == 0:
            section("Work Experience", block)
        else:
            story.extend([Spacer(1, 5), KeepTogether(block)])
        markdown.extend([
            f'### {work["role"]}, {work["company"]}', "",
            work["period"], "", *[f'- {duty}' for duty in work["duties"]], "",
        ])
        text_lines.extend([f'{work["role"]} | {work["company"]}', work["period"], *[f'- {duty}' for duty in work["duties"]], ""])

    for index, group in enumerate(PROFILE["skillGroups"]):
        line = p(f'<b>{safe(group["title"])}:</b> {safe(", ".join(group["skills"]))}')
        if index == 0:
            section("Skills", line)
        else:
            story.extend([Spacer(1, 2), line])
        markdown.extend([f'- **{group["title"]}:** {", ".join(group["skills"])}', ""])
        text_lines.extend([f'{group["title"]}: {", ".join(group["skills"])}', ""])

    college = PROFILE["education"][0]
    college_text = (
        f'<b>College:</b> {safe(college["school"])}<br/>'
        f'{safe(college["qualification"])} | {safe(college["period"])} | {safe(college["detail"])}'
    )
    section("Education", p(college_text, "bullet", bullet=True))
    markdown.extend([
        f'- **College:** {college["school"]}',
        f'  {college["qualification"]}', f'  {college["period"]}', "",
    ])
    text_lines.extend([college["school"], college["qualification"], f'{college["period"]} | {college["detail"]}', ""])
    capstone = PROFILE["capstone"]
    capstone_line = f'{capstone["role"]} - {capstone["name"]} capstone thesis | {capstone["teamSize"]}-member team'
    story.extend([Spacer(1, 3), p(safe(capstone_line), "bullet", bullet=True)])
    markdown.extend([f'- {capstone_line}', ""])
    text_lines.extend([capstone_line, ""])
    for school in PROFILE["education"][1:]:
        label = "Elementary" if school["qualification"] == "Elementary education" else school["qualification"].capitalize()
        graduation = school["period"].removeprefix("Graduated ")
        school_text = f'<b>{label}:</b> {safe(school["school"])} | Graduated: {safe(graduation)}'
        story.extend([Spacer(1, 4), p(school_text, "bullet", bullet=True)])
        markdown.extend([f'- **{label}:** {school["school"]}', f'  Graduated: {graduation}', ""])
        text_lines.extend([f'{label}: {school["school"]} | Graduated: {graduation}', ""])

    story.extend([Spacer(1, 6), p("<b>Certificates</b>"), Spacer(1, 2)])
    markdown.extend(["### Certificates", ""])
    text_lines.extend(["Certificates", ""])
    for cert in PROFILE["certifications"]:
        line = f'{cert["title"]} | {cert["issuer"]} | {cert["date"]}'
        story.append(p(safe(line), "bullet", bullet=True))
        markdown.extend([f'- {cert["title"]} | {cert["issuer"]} | {cert["date"]}', ""])
        text_lines.extend([line, ""])

    output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output), pagesize=letter, rightMargin=44, leftMargin=44,
        topMargin=36, bottomMargin=36, title=f'{PROFILE["name"]} - Resume',
        author=PROFILE["name"], subject="Customer service, food service, office tools, and web development",
        allowSplitting=1,
    )
    doc.build(story)
    reader = PdfReader(str(output))
    if len(reader.pages) != 1:
        raise RuntimeError(f"Expected a one-page resume; generated {len(reader.pages)} pages. Review the layout.")
    text = reader.pages[0].extract_text()
    for unwanted in ["CURRICULUM VITAE", "Fourth-year", "GitHub", "LinkedIn", "Profile"]:
        if unwanted.casefold() in text.casefold():
            raise RuntimeError(f"Unexpected text in resume: {unwanted}")
    if reader.pages[0].get("/Annots"):
        raise RuntimeError("The supplied format should not contain hyperlinks.")
    EDITABLE.parent.mkdir(parents=True, exist_ok=True)
    EDITABLE.write_text(plain("\n".join(markdown)).rstrip() + "\n", encoding="utf-8")
    text_output = output.with_suffix(".txt")
    text_output.write_text(plain("\n".join(text_lines)).rstrip() + "\n", encoding="utf-8")
    print(f"Created one-page PDF: {output}")
    print(f"Saved editable content: {EDITABLE}")
    print(f"Saved plain text: {text_output}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build Kevin's one-page resume.")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PDF export path; use a new filename if an existing PDF is open.")
    build(parser.parse_args().output.resolve())
