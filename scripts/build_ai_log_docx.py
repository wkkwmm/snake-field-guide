from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "AI协作记录.md"
OUTPUT = ROOT / "docs" / "AI协作记录.docx"

GREEN = RGBColor(0x31, 0x5A, 0x3B)
DARK = RGBColor(0x1D, 0x28, 0x1F)
MUTED = RGBColor(0x69, 0x74, 0x6B)


def set_font(run, size: float = 10.5, bold: bool = False, color: RGBColor | None = None):
    run.font.name = "Microsoft YaHei"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def clean_inline(text: str) -> str:
    text = text.replace("`", "")
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"\[(.*?)\]\((.*?)\)", r"\1（\2）", text)
    return text.strip()


def add_heading(doc: Document, text: str, level: int):
    paragraph = doc.add_heading(level=level)
    paragraph.paragraph_format.space_before = Pt(10 if level > 1 else 14)
    paragraph.paragraph_format.space_after = Pt(6)
    run = paragraph.add_run(clean_inline(text))
    set_font(run, size=18 if level == 1 else 14 if level == 2 else 12, bold=True, color=GREEN if level == 1 else DARK)


def add_paragraph(doc: Document, text: str, style: str | None = None, bold: bool = False):
    paragraph = doc.add_paragraph(style=style)
    paragraph.paragraph_format.space_after = Pt(5)
    paragraph.paragraph_format.line_spacing = 1.5
    run = paragraph.add_run(clean_inline(text))
    set_font(run, size=10.5, bold=bold)


def add_table(doc: Document, rows: list[list[str]]):
    if not rows:
        return
    cols = len(rows[0])
    table = doc.add_table(rows=1, cols=cols)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, value in enumerate(rows[0]):
        cell = table.rows[0].cells[i]
        set_cell_shading(cell, "E0EBDF")
        p = cell.paragraphs[0]
        run = p.add_run(clean_inline(value))
        set_font(run, size=9, bold=True)
    for row in rows[1:]:
        cells = table.add_row().cells
        for i, value in enumerate(row[:cols]):
            p = cells[i].paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            run = p.add_run(clean_inline(value))
            set_font(run, size=8.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def parse_table(lines: list[str], start: int) -> tuple[list[list[str]], int]:
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        raw = lines[i].strip().strip("|")
        cells = [cell.strip() for cell in raw.split("|")]
        if not all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells):
            rows.append(cells)
        i += 1
    return rows, i


def main():
    text = SOURCE.read_text(encoding="utf-8")
    lines = text.splitlines()
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2.1)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)
    normal = doc.styles["Normal"]
    normal.font.name = "Microsoft YaHei"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    normal.font.size = Pt(10.5)

    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    paragraph.paragraph_format.space_before = Pt(30)
    run = paragraph.add_run("「蛇鉴」AI 协作与迭代记录")
    set_font(run, size=22, bold=True, color=GREEN)
    paragraph = doc.add_paragraph()
    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = paragraph.add_run("课程项目关键节点与人工取舍说明")
    set_font(run, size=11, color=MUTED)
    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    i = 0
    in_code = False
    code_lines: list[str] = []
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped.startswith("```"):
            if in_code:
                paragraph = doc.add_paragraph()
                paragraph.paragraph_format.left_indent = Cm(0.5)
                paragraph.paragraph_format.space_after = Pt(5)
                run = paragraph.add_run("\n".join(code_lines))
                set_font(run, size=9)
                code_lines = []
            in_code = not in_code
            i += 1
            continue
        if in_code:
            code_lines.append(line)
            i += 1
            continue
        if not stripped:
            i += 1
            continue
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            add_heading(doc, stripped[level:].strip(), min(level, 3))
            i += 1
            continue
        if stripped.startswith("|"):
            rows, i = parse_table(lines, i)
            add_table(doc, rows)
            continue
        if stripped.startswith("> "):
            add_paragraph(doc, stripped[2:], bold=True)
            i += 1
            continue
        if re.match(r"^[-*] ", stripped):
            add_paragraph(doc, stripped[2:], style="List Bullet")
            i += 1
            continue
        if re.match(r"^\d+\. ", stripped):
            add_paragraph(doc, re.sub(r"^\d+\. ", "", stripped), style="List Number")
            i += 1
            continue
        add_paragraph(doc, stripped)
        i += 1

    doc.save(OUTPUT)
    print(f"Saved {OUTPUT}")


if __name__ == "__main__":
    main()
