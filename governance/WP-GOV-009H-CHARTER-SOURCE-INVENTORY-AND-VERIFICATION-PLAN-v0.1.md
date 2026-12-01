# Stage 009H — Charter Source Inventory and Verification Plan

**Status:** Documentary inventory and plan; source verification incomplete.
**Baseline:** `bc3b543e79aaac6dd02eae9b8244a6fadf211972` (main as inspected on 2026-12-01).
**Scope:** Identify Charter source and release artifacts; define next verification steps.

## 1. Inventory confirmed from repository tree

| Artifact | Repository path | Observed |
|---|---|---|
| Persian editable Markdown | `charter/CHARTER.md` | Present; 99,579 bytes |
| English editable Markdown | `charter/CHARTER-EN.md` | Present; 69,533 bytes |
| Combined PDF | `charter/Eternal Wisdom Charter(Wisdom Pact).pdf` | Present; 9,728,861 bytes |
| English DOCX | `charter/en/Eternal_Wisdom_Global_Charter_EN.docx` | Present; 3,065,937 bytes |
| Persian DOCX | `charter/fa/Eternal_Wisdom_Global_Charter_FA.docx` | Present; 3,025,861 bytes |
| English PDF | `charter/en/Eternal_Wisdom_Global_Charter_Wisdom_Pact_EN'.pdf` | Present; 725,161 bytes |
| Persian PDF | `charter/fa/Eternal_Wisdom_Global_Charter_Wisdom_Pact_FA'.pdf` | Present; 991,890 bytes |
| Release copies | `charter/releases/` | English DOCX/PDF and Persian DOCX/PDF present |

The release copies appear to share blob identifiers with the corresponding language-directory artifacts. This is a repository-level observation, not a byte-for-byte download validation.

## 2. Preliminary integrity and naming observations

- The editable Markdown editions are the most accessible text sources for ongoing paragraph-level review; their canonical status and relationship to release artifacts should be confirmed from the release policy.
- Several filenames contain apostrophes immediately before extensions (for example `FA'.pdf`, `EN'.pdf`). This is unusual naming and may affect scripts, links, or downstream publishing; do not rename automatically.
- The combined PDF and separate language PDFs are all present. Their intended precedence and release relationship are not yet established by visual inspection.
- No PDF page rendering, page count, font, pagination, figure, table, or visual layout check was performed in this inventory.
- The connector did not provide binary PDF/DOCX visual inspection in this step. File presence and sizes are metadata only.

## 3. Verification plan

1. Confirm release-policy precedence and version identifiers for Markdown, DOCX, and PDF artifacts.
2. Obtain accessible copies of the source PDFs and inspect page-by-page: page order, missing/duplicated pages, headings, tables, RTL/LTR rendering, footnotes, quotes, and page breaks.
3. Compare Persian and English Markdown at paragraph/section level, using the existing Stage 009A–009F register; verify the Part VIII Persian source is complete.
4. Check whether release artifacts are reproducibly generated from the editable sources; document any discrepancies without silently modifying canonical text.
5. Produce a discrepancy list with severity, evidence, and proposed resolution; submit any changes through a separate PR.

## 4. Limits and non-authorization

This inventory does not certify the Charter, establish source precedence, verify scientific/legal claims, validate PDF layout, amend canonical editions, or authorize publication, outreach, consultation, institution formation, or service launch. The next visual audit requires actual inspectable source files.

## 5. Suggested next stage

Stage 009H-1: source artifact/page-layout verification, pending access to inspectable PDFs.
Stage 010: independent source and scientific-claim review, with citations and limitations.
