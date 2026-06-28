---
name: thesis-template-filler
description: Fill a thesis or graduation-paper draft into a provided Word .docx template while preserving the template's formatting. Use when the user asks to "按模板填进去", "严格按照模板格式", "套模板", "论文模板填充", "把初稿放进模板", or needs a Chinese undergraduate thesis/manuscript copied into a school Word template with cover pages, TOC styles, heading styles, tables, references, appendix, and acknowledgements kept consistent with the template.
---

# Thesis Template Filler

## Core Workflow

Use this skill together with `wps-word` or offline `.docx` processing when the user provides:

- a Word template document;
- a thesis or paper draft document;
- a request to insert the draft into the template, especially with strict formatting preservation.

Default to creating a new output file beside the template or in `Downloads`; never overwrite the template or draft unless the user explicitly asks.

## Process

1. Inspect both documents before editing.
   - Count paragraphs, tables, sections, and styles.
   - Identify template regions: cover, declaration/authorization, Chinese abstract, English abstract, directory, body, references, appendix, acknowledgements.
   - Identify draft regions: title, abstract, keywords, body, tables, references, appendix/questionnaire.

2. Choose the safest filling mode.
   - For strict formatting requests, start from the template and replace content inside the template skeleton.
   - Keep template sections, page breaks, margins, headers/footers, paragraph styles, table count, and table positions.
   - Insert extra paragraphs by cloning the nearest template paragraph style, not by adding default Word paragraphs.
   - Use source text/runs only for content; let template formatting dominate unless preserving citation superscripts is important.

3. Use the bundled script when it fits.
   - Read `scripts/fill_thesis_template.py` before modifying it for a specific template structure.
   - Run it as a starting point for Chinese thesis templates with numbered chapters, abstracts, references, appendix, and template tables.
   - Patch mapping dictionaries or section logic for the user's actual template.

4. Validate output before replying.
   - Read `references/format-preservation.md` for the checklist.
   - Confirm no template placeholders remain, such as `写作要求`, sample titles, sample names, or sample references.
   - Confirm paragraph/table/section counts are plausible and, for strict mode, sections and table count match the template unless intentionally changed.
   - Confirm the output `.docx` can be opened by `python-docx`.

## Output Convention

Name outputs clearly:

- `原题名_按模板填入.docx` for normal filling.
- `原题名_严格按模板格式.docx` for strict template-preserving filling.

In the final response, provide the absolute path as a clickable link and summarize the validation checks. Mention any fields that remain blank because the source draft did not include them, such as student name, student number, college, major, or supervisor.

## Common Pitfalls

- Do not append the draft after the template body for strict requests; replace template placeholder content within the template skeleton.
- Do not rely on fixed paragraph indices after inserting paragraphs; use heading text or structural anchors.
- Do not delete section breaks or table placeholders unless the template requires it.
- Do not leave template instructions or sample references mixed into the final document.
- Do not regenerate a new visual style; the template is the source of truth.
