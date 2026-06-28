---
name: thesis-empirical-writing
description: Chinese liberal-arts undergraduate thesis workflow for empirical-analysis chapters, questionnaire/data-result interpretation, literature review drafting, sequential superscript citations, and humanities/social-science academic prose. Use when the user asks for 实证分析, 问卷分析, 数据分析章节, 信度效度, 描述性统计, 相关性/回归分析解释, 文献综述, 国内外研究现状, 顺序引用, 一句一个引用, 引用上标, 文科论文写作, or needs empirical findings and literature synthesized into a Chinese thesis draft.
---

# Thesis Empirical Writing

## Core Purpose

Use this skill to write or revise Chinese liberal-arts and social-science undergraduate thesis sections, especially:

- literature review / 国内外研究现状;
- empirical analysis / questionnaire analysis / statistics interpretation;
- problem-cause-countermeasure chapters;
- academic prose polishing for management, education, logistics, marketing, accounting, service quality, and similar applied humanities/social-science topics.

For Word formatting or final template insertion, use this skill first for content quality, then use `thesis-template-filler` for `.docx` template filling.

## Routing

If the task is mostly about literature review citation style, read `references/literature-review-rules.md`.

If the task is about questionnaire data, SPSS/Excel tables, reliability, validity, descriptive statistics, correlation, or regression, read `references/empirical-analysis.md`.

If the task asks to polish, expand, reduce AI flavor, or make the prose sound like a Chinese undergraduate thesis, read `references/liberal-arts-style.md`.

Use `scripts/check_ordered_citations.py` when the user provides a draft text/file and wants citation-order checking.

## Non-Negotiable Citation Rule

For literature-review sections, apply this rule unless the user explicitly provides another citation standard:

- Cite in first-appearance order: `[1]`, `[2]`, `[3]` ...
- Use superscript form in DOCX/HTML/Markdown contexts: `<sup>[1]</sup>` or Word superscript run.
- Prefer one citation marker per sentence in literature review.
- Do not put multiple unrelated citations after one sentence merely to inflate citation density.
- Do not cite a source that is absent from the reference list.
- Do not invent references. If source metadata is incomplete, mark it as needing verification.

## Standard Workflow

1. Identify the thesis topic, research object, chapter target, and available materials.
2. For literature review:
   - group references by theme;
   - write from broad theory to applied context to research gap;
   - attach one ordered superscript citation to each source-backed sentence;
   - end with a review paragraph that identifies limitations and leads to the user's study.
3. For empirical analysis:
   - state data source and sample structure;
   - explain reliability/validity only when results are available;
   - interpret tables in prose instead of repeating every number;
   - connect findings to problem identification, causes, and countermeasures.
4. For writing:
   - use sober, concrete Chinese academic prose;
   - avoid slogans, empty intensifiers, and AI-like connective padding;
   - keep each paragraph centered on one claim.
5. Before final output, check:
   - citation order;
   - claim-evidence alignment;
   - no fabricated methods or data;
   - no unsupported numerical claims;
   - chapter headings match the user's template or thesis outline.

## Output Preferences

When drafting Chinese thesis content, output direct usable manuscript text, not meta commentary. If the user asks for a chapter, include headings. If the user asks for a paragraph or subsection, write only that unit.

When working from data tables, include a concise interpretation after each table:

`从表X可以看出，……。这一结果说明……，为后文的问题分析提供了依据。`

When data are missing, provide a fillable framework and clearly mark placeholders such as `（此处填入Cronbach's Alpha值）`.
