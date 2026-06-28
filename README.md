# My Codex Thesis Skills

Personal Codex skills for Chinese undergraduate thesis workflows.

## Skills

- `thesis-template-filler`: fills thesis drafts into Word `.docx` templates while preserving template formatting.
- `thesis-empirical-writing`: supports liberal-arts thesis literature reviews, empirical-analysis writing, ordered superscript citations, and questionnaire/statistics interpretation.

## Install

Copy the skill folders into your Codex skills directory:

```powershell
Copy-Item -Recurse .\skills\thesis-template-filler "$env:USERPROFILE\.codex\skills\"
Copy-Item -Recurse .\skills\thesis-empirical-writing "$env:USERPROFILE\.codex\skills\"
```

Restart Codex if the skills do not appear immediately.
