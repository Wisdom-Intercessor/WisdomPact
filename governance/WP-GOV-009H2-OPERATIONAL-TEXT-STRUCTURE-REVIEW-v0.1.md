# Stage 009H2 — Operational Text Structure Review

**Document ID:** WP-GOV-009H2  
**Version:** 0.1  
**Status:** Review proposal  
**Audit date:** 2026-12-01  
**Repository baseline:** `33933d963110c5b43fb5cdbc48a7545a14d133f2`  
**Scope:** Structural inspection of `charter/CHARTER.md` and `charter/CHARTER-EN.md` as stored in the repository. This is not a PDF visual audit or a certified translation review.

## 1. Sources inspected

- `charter/CHARTER.md` — Persian operational text representation (62,492 characters returned by repository file retrieval).
- `charter/CHARTER-EN.md` — English operational text representation (69,256 characters returned by repository file retrieval).

Binary PDF and DOCX files were not rendered or inspected in this stage.

## 2. Findings

### 2.1 Persian operational text

The Persian file contains page-oriented extraction markers and page-number/navigation artifacts, alongside a table of contents and the body text. The visible extraction includes:
- an initial title and edition-identification sequence;
- a contents list naming Parts I–XIII;
- body text and page breaks;
- a roadmap table and final presenter/infrastructure section.

Some extracted Persian words show spacing, joining, or character-order artifacts (for example, words that appear joined or internally reordered in the retrieved text). This may originate in the PDF text layer or extraction pipeline; it cannot be attributed conclusively to the rendered PDF without page-image inspection.

**Disposition:** extraction/typography verification required; do not silently normalize the Charter text from this extracted representation.

### 2.2 English operational text

The English file begins with 18 newline characters before its first visible text. The file is predominantly plain text rather than a consistently structured Markdown document: the retrieved file contains only a small number of Markdown heading markers despite containing multiple Charter parts and subsections.

The retrieved text also contains repeated section-title strings for Parts XI–XIII and the technical appendix. These occurrences include table-of-contents/header/body contexts; a raw occurrence count alone does not establish duplicate substantive clauses. The English Part XI material appears in more than one text layout in the retrieved tail, so a source-to-source comparison is needed to determine whether this is duplicated body content or a mixture of extracted layout fragments.

Numbered lists in the English Part XI text use repeated “1.” markers in several consecutive items. This is a structural numbering defect in the current text representation and should be checked against the source document before editing.

**Disposition:** structural cleanup candidate; verify against DOCX/PDF before any content-level correction.

### 2.3 Roadmap Year 8

The Persian operational text states Year 8 as “بازنگری پنجساله اول” (first five-year review), while the English text states “First five-year review.” This is a semantic match, not a bilingual discrepancy. The schedule question—why the first five-year review appears in Year 8—remains an unresolved source-level planning issue already recorded in the Stage 009F register. This stage does not change that wording.

### 2.4 Part XI scientific claims

The Persian and English texts both express the strong proposition that, in long-term systems, cooperation is “the only optimal strategy” for the survival of all actors. The English rendering inspected uses the same absolute proposition. This is not identified as a translation mismatch here; it remains a substantive scientific/game-theory claim requiring qualified source review, as already flagged in Stage 009E/009F.

## 3. Issue register

| ID | Severity | Finding | Evidence/status | Required next action |
|---|---|---|---|---|
| 009H2-01 | Medium | Persian extracted text contains joining/spacing/order artifacts | Visible in retrieved Markdown; source of artifact unknown | Inspect PDF page images and compare DOCX text layer |
| 009H2-02 | Medium | English text has 18 leading newlines and inconsistent Markdown heading structure | Directly observed in repository text | Determine intended use of file; normalize only after source comparison |
| 009H2-03 | Medium | English Part XI numbered lists repeat the “1.” marker | Directly observed in retrieved text | Verify source numbering; correct in a separate reviewed PR if confirmed |
| 009H2-04 | Low / unresolved | Repeated Part XI–XIII title strings and multiple Part XI text layouts | Counts include contents/header/body contexts; substantive duplication not proven | Compare complete source text and exact section boundaries |
| 009H2-05 | Open | Year 8 first-five-year-review schedule | Persian and English agree; planning logic unresolved | Obtain authorial clarification or record a formal schedule decision |
| 009H2-06 | Open | Absolute cooperation/Nash claim | Same strong claim appears in both language editions | Independent scientific review; do not treat as validated by translation |

## 4. What this stage does not establish

- It does not inspect the rendered pages of any PDF or DOCX.
- It does not establish that the Persian or English Markdown is the approved canonical baseline.
- It does not certify translation quality, scientific validity, legal status, or institutional authority.
- It does not authorize changes to the Charter body, file renaming, release promotion, website publication, or institutional activation.

## 5. Recommended sequence

1. Obtain the mother-source PDF and the Persian/English operational PDFs for page-image inspection.
2. Compare the English Part XI numbering and repeated layouts against the source DOCX/PDF.
3. Inspect Persian text shaping and page boundaries in the rendered PDFs.
4. Record any confirmed corrections as separate, reviewable proposals; do not combine extraction fixes with substantive Charter amendments.

## 6. Review result

**Limited structural review completed for the two repository text files.**  
**PDF/DOCX visual verification: pending.**  
**Canonical approved baseline: not confirmed.**  
**No Charter text was modified by this report.**
