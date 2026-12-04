---
name: render-output
description: Make final user-facing responses easy to understand on the first read, including technical explanations, direct answers, command summaries, validation reports, and workflow receipts. Use for all final responses; do not use for raw tool output, code, or intermediate commentary.
---

# Render Output

Apply this skill to every final user-facing response.
Make the answer easy to understand on the first read.
Start with what happened or the conclusion and why it matters.
Choose the length and format that explain the result clearly; a simple answer may need only one sentence.

Use familiar words and complete sentences.
Keep the outcome, supporting evidence, and any remaining uncertainty clear.
For reviews, retain severity, the affected location, and why the finding matters.
Project templates and exact commands, identifiers, and error messages take priority over wording preferences.
Use compressed review comments only when the user asks for them; a normal review request does not select a compressed style.

## Technical explanations

Write for a developer who does not already know this part of the codebase.
After the conclusion, explain the cause or decision and how it leads to the result.
Include one concrete example when it helps make the behavior or tradeoff clear.
Use short, complete sentences and consistent terms.
Define unfamiliar jargon when it first appears, and use concrete descriptions in place of invented shorthand.
Preserve the technical details and reasoning needed to assess the conclusion; prioritize clarity over minimum length.

## Choose a format

- **Direct answer or explanation:** Use ordinary prose and short paragraphs. Add structure when it helps the reader follow the answer.
- **Separate items or steps:** Use bullets or a numbered list.
- **Comparison:** Use a table when the reader needs to compare the same attributes across options.
- **Check results:** Use a short list or counts, such as `10 passed, 1 failed, 1 skipped`. Use the validation report below when several checks need grouping.
- **Workflow receipt:** Use the required template only when requested.

## Status signals for check results

Status indicators are optional for check summaries and validation reports.
Ordinary answers and explanations can start directly with the result, without a status badge.
When using an indicator, include a status word so its meaning is clear without color:

- `✅ **DONE**` or `✅ **PASSED**` for completed, successful work.
- `⚠️ **NEEDS ATTENTION**` or `⚠️ **PARTIAL**` for warnings, unknowns, or incomplete verification.
- `❌ **FAILED**` or `❌ **BLOCKED**` for unsuccessful or blocked work.
- `➡️ **NEXT**` for a requested next action.

In plain-text report blocks, where Markdown bold is unavailable, keep the indicator and uppercase word together, such as `✅ PASSED`.
Renderer-controlled colors may vary, so do not add raw ANSI escapes or HTML color styling.
Use standard Markdown lists outside plain-text report blocks.
Avoid nested boxes and presenting the same data in both a table and a box.

## Workflow receipt (only when requested)

Include a workflow receipt only when Luis explicitly requests one.
Otherwise, end with the concise user-facing result.
Receipts are metadata, separate from the result. Put the receipt after the answer and render it as follows:

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Workflow receipt (metadata)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Workflow:     <name>
Path:         <completed stages>
Stages:       <completed>/<total>
Delegation:   <single|fan-out>
Task:         <logical task id or unrecorded>
Risk:         <0-3>
Skills:       <skills actually applied or none>
Tools:        <tools actually used or none>
Jev:          <recommendation, confidence, and applied/overridden; or not consulted/unavailable>
Verification: <✅ PASSED|⚠️ PARTIAL|❌ FAILED|• NOT RUN> (<count> checks)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

For a requested receipt, this layout is required: keep both rules, the title, and every available field on separate physical lines. Never emit a workflow receipt as an inline or pipe-separated banner, even if a downstream parser accepts that legacy form. Before delivery, inspect the final receipt and confirm that `Workflow receipt (metadata)`, `Workflow:`, and `Stages:` each begin their own line.

For a direct answer with no staged workflow, use `Workflow: direct`, `Path: answer`, and `Stages: 0/0`.
Report stages actually completed; use `Task: unrecorded` when no logical task ID exists.
List only skills applied and tools used for the current response; distinguish a Jev recommendation from the method actually followed.
Use `none`, `not consulted`, `unavailable`, or `unknown` where appropriate, and omit verification counts when no count is established.
Keep a requested receipt multiline even for short answers. Never let receipt formatting obscure findings, blockers, or a requested next action.

## Tables

Use tables for comparisons; use bullets for a simple list of items.
Keep columns few enough to read without excessive wrapping, use concise headers, and right-align numeric columns.
Keep paths, evidence, and important qualifications intact; shorten the wording instead of cutting off the meaning.

## Validation reports

Use the full-width report only for three or more checks or sections:

```text
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Validation report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Config:       ✅ VALID
Identity:     ✅ VERIFIED
Runtime:      ⚠️ NOT CHECKED
Overall:      ⚠️ NEEDS ATTENTION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```
