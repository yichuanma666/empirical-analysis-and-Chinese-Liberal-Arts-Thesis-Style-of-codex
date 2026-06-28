from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph


def set_para_text(paragraph: Paragraph, text: str) -> None:
    rpr = None
    if paragraph.runs and paragraph.runs[0]._r.rPr is not None:
        rpr = deepcopy(paragraph.runs[0]._r.rPr)
    clear_paragraph(paragraph)
    run = paragraph.add_run(text)
    if rpr is not None:
        run._r.insert(0, rpr)


def clear_paragraph(paragraph: Paragraph) -> None:
    for child in list(paragraph._p):
        if child.tag != qn("w:pPr"):
            paragraph._p.remove(child)


def remove_paragraph(paragraph: Paragraph) -> None:
    paragraph._p.getparent().remove(paragraph._p)


def copy_run_format(src_run, dst_run) -> None:
    dst_run.bold = src_run.bold
    dst_run.italic = src_run.italic
    dst_run.underline = src_run.underline
    dst_run.font.superscript = src_run.font.superscript
    dst_run.font.subscript = src_run.font.subscript
    if src_run.font.name:
        dst_run.font.name = src_run.font.name
    if src_run.font.size:
        dst_run.font.size = src_run.font.size
    if src_run.font.color and src_run.font.color.rgb:
        dst_run.font.color.rgb = src_run.font.color.rgb


def set_para_from_source(dst: Paragraph, src: Paragraph) -> None:
    clear_paragraph(dst)
    if not src.runs:
        dst.add_run(src.text)
        return
    for src_run in src.runs:
        run = dst.add_run(src_run.text)
        copy_run_format(src_run, run)


def insert_para_after(ref: Paragraph, text: str | None = None, src: Paragraph | None = None) -> Paragraph:
    new_p = deepcopy(ref._p)
    for child in list(new_p):
        if child.tag != qn("w:pPr"):
            new_p.remove(child)
    ref._p.addnext(new_p)
    paragraph = Paragraph(new_p, ref._parent)
    if src is not None:
        set_para_from_source(paragraph, src)
    elif text is not None:
        paragraph.add_run(text)
    return paragraph


def first_heading(doc: Document, text: str) -> Paragraph:
    for paragraph in doc.paragraphs:
        if paragraph.text.strip() == text and paragraph.style.name.startswith("Heading"):
            return paragraph
    raise ValueError(f"Heading not found: {text}")


def first_following_normal(heading: Paragraph) -> Paragraph:
    current = heading._p.getnext()
    while current is not None:
        if current.tag == qn("w:p"):
            paragraph = Paragraph(current, heading._parent)
            if not paragraph.style.name.startswith("Heading"):
                return paragraph
        current = current.getnext()
    raise ValueError(f"No following content paragraph after heading: {heading.text}")


def fill_after_heading(doc: Document, heading_text: str, items: Iterable[str | Paragraph]) -> None:
    heading = first_heading(doc, heading_text)
    placeholder = first_following_normal(heading)
    items = list(items)
    if not items:
        set_para_text(placeholder, "")
        return
    first = items[0]
    if isinstance(first, Paragraph):
        set_para_from_source(placeholder, first)
    else:
        set_para_text(placeholder, first)
    cursor = placeholder
    for item in items[1:]:
        cursor = insert_para_after(cursor, src=item) if isinstance(item, Paragraph) else insert_para_after(cursor, text=item)


def set_table(table, rows: list[list[str]]) -> None:
    if not rows:
        return
    while len(table.rows) < len(rows):
        table.add_row()
    while len(table.rows) > len(rows):
        table._tbl.remove(table.rows[-1]._tr)
    col_count = len(table.columns)
    for row, values in zip(table.rows, rows):
        padded = list(values) + [""] * max(0, col_count - len(values))
        for cell, value in zip(row.cells, padded[:col_count]):
            cell.text = value


def source_table_rows(src: Document, idx: int) -> list[list[str]]:
    table = src.tables[idx]
    return [[cell.text.replace("\n", " ").strip() for cell in row.cells] for row in table.rows]


def cleanup_template_leftovers(doc: Document, residue_terms: Iterable[str]) -> None:
    residue_terms = [term for term in residue_terms if term]
    for paragraph in list(doc.paragraphs):
        text = paragraph.text.strip()
        if not text:
            continue
        if any(term in text for term in residue_terms):
            remove_paragraph(paragraph)
            continue
        if len(text) <= 32 and text[0] in "一二三四五六七八九十" and text[1:2] == "、":
            remove_paragraph(paragraph)


def inspect_doc(path: Path) -> None:
    doc = Document(path)
    print(f"{path}")
    print(f"paragraphs={len(doc.paragraphs)} tables={len(doc.tables)} sections={len(doc.sections)}")
    print("styles=" + ", ".join(sorted({p.style.name for p in doc.paragraphs if p.text.strip()})))


def main() -> None:
    parser = argparse.ArgumentParser(description="Strictly fill a thesis draft into a Word template.")
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--inspect-only", action="store_true")
    args = parser.parse_args()

    if args.inspect_only:
        inspect_doc(args.template)
        inspect_doc(args.source)
        return

    # This script is a safe scaffold. Patch the mapping block below for the actual template.
    doc = Document(args.template)
    src = Document(args.source)

    title = next((p.text.strip() for p in src.paragraphs if p.text.strip() and "毕业论文" not in p.text), "")
    if title and len(doc.paragraphs) > 8:
        set_para_text(doc.paragraphs[8], title)

    residue_terms = ["写作要求", "学生应在此处替换", "企业财务报表分析", "张三. 物流服务质量评价研究"]
    cleanup_template_leftovers(doc, residue_terms)
    doc.save(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
