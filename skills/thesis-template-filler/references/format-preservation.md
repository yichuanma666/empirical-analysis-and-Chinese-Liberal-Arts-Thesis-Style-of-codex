# Format Preservation Checklist

Use this checklist before returning a filled thesis template.

## Structural Checks

- The output opens with `python-docx`.
- The output path is a new file, not the original template or draft.
- `len(output.sections)` matches the template in strict mode.
- `len(output.tables)` matches the template in strict mode, unless the user asked to add/remove tables.
- Heading styles remain template styles, typically `Heading 1`, `Heading 2`, `Heading 3`.
- TOC paragraph styles remain template styles, typically `toc 1`, `toc 2`, `toc 3`.
- Cover, declaration, authorization, abstract, English abstract, TOC, body, references, appendix, and acknowledgement regions still appear in order.

## Content Residue Checks

Search the final document for template residue:

- `写作要求`
- original sample title, such as `企业财务报表分析`
- original sample company, such as `XX物流公司`
- sample names, such as `张三`, `李四`
- sample references, such as `张三. 物流服务质量评价研究`
- placeholder sentences such as `学生应在此处替换`

It is acceptable for blank student fields to remain as underscores when the source document has no personal data.

## Table Checks

- Tables stay in the same logical locations as the template.
- Header rows retain the template's table styling.
- Table captions remain normal paragraphs before the table, following the template pattern.
- If the draft table has different columns from the template, map content into the template columns instead of replacing the table object when strict formatting matters.

## Validation Snippet

```powershell
$env:PYTHONIOENCODING='utf-8'
[Console]::OutputEncoding=[System.Text.Encoding]::UTF8
& '<python.exe>' -c "from docx import Document; from pathlib import Path; p=Path(r'<output.docx>'); d=Document(p); print(len(d.paragraphs), len(d.tables), len(d.sections)); print(sum('写作要求' in x.text for x in d.paragraphs))"
```
