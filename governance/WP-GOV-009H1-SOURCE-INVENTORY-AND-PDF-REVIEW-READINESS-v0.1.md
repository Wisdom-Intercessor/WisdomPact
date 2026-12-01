# Stage 009H1 — Charter Source Inventory and PDF Review Readiness

**Document ID:** WP-GOV-009H1  
**Version:** 0.1  
**Status:** Audit record / review proposal  
**Audit date:** 2026-12-01  
**Repository baseline:** `bc3b543e79aaac6dd02eae9b8244a6fadf211972`  
**Scope:** Repository path, source-lineage, artifact identity and review-readiness inventory only.

## 1. Verified inventory

Paths were checked against the WisdomPact `main` Git tree at the stated baseline.

| Artifact | Repository path | Observed identity / size | Inventory note |
|---|---|---|---|
| Persian operational text | `charter/CHARTER.md` | 99,579 bytes | Markdown text representation; controlled review status, not approved by presence alone |
| English operational text | `charter/CHARTER-EN.md` | 69,533 bytes | Markdown text representation; bilingual comparison remains in progress |
| Initial mother-source PDF | `charter/Eternal Wisdom Charter(Wisdom Pact).pdf` | 9,728,861 bytes | Preserved source artifact; binary not page-inspected in this inventory |
| Persian DOCX | `charter/fa/Eternal_Wisdom_Global_Charter_FA.docx` | 3,025,861 bytes; blob `442cc09a0555e18e21f8cb2675d81830a7c59e1f` | Same blob is also referenced under release path |
| Persian PDF | `charter/fa/Eternal_Wisdom_Global_Charter_Wisdom_Pact_FA'.pdf` | 991,890 bytes; blob `f215d8443117b20ccdcefb872f2f4df2d56f8843` | Same blob referenced under releases path |
| English DOCX | `charter/en/Eternal_Wisdom_Global_Charter_EN.docx` | 3,065,937 bytes; blob `b079780ddd402f82ccb0cf74569b683243508b86` | Same blob is also referenced under release path |
| English PDF | `charter/en/Eternal_Wisdom_Global_Charter_Wisdom_Pact_EN'.pdf` | 725,161 bytes; blob `8f796b09b7cfbf3ee3941a43470702471eaac808` | Same blob referenced under releases path |

## 2. Duplicate-path observations

The tree shows repeated artifact references under `charter/releases/` that share blob SHA with the language-directory files:

- Persian DOCX: identical blob SHA at `charter/fa/` and `charter/releases/`.
- Persian PDF: identical blob SHA at `charter/fa/` and `charter/releases/`.
- English DOCX: identical blob SHA at `charter/en/` and `charter/releases/`.
- English PDF: identical blob SHA at `charter/en/` and `charter/releases/`.

This confirms byte-identical Git blobs at these paths; it does not establish that these are the approved or final release artifacts.

## 3. Naming and document-control mismatch to resolve

The directory README `charter/releases/README.md` describes releases as “Eternal Wisdom Global Charter,” while `charter/README.md` states that “Global” is no longer part of the current official title and legacy filenames are retained pending verified canonical replacements and a migration decision.

This is a documentation-control inconsistency. Do not rename, move, delete, or promote files based on this finding alone.

## 4. Lineage/control information already recorded

The current `charter/README.md` identifies the proponent-confirmed lineage as:

1. Initial/original mother source: `charter/Eternal Wisdom Charter(Wisdom Pact).pdf`.
2. Operational/executable edition: 2026 Version 1.0 Persian/English pair, represented by `CHARTER.md` and `CHARTER-EN.md`, with Word/PDF artifacts in language folders and duplicate release paths.
3. Controlled canonical approved transcription/release: not yet designated; required gates include provenance, clause-level bilingual comparison, render verification, exact file checksums and approval record.

The README also explicitly warns that the Markdown texts are under review and are not, by themselves, approved or ratified canonical baselines.

## 5. PDF and DOCX visual-review status

**Not performed in Stage 009H1.** The GitHub connector can inspect repository metadata and UTF-8 files, but binary PDF/DOCX content was not downloaded/rendered for page-level inspection in this stage. File size and Git blob SHA are inventory metadata, not visual or textual verification.

Required inputs for the next stage:
- Obtain accessible copies of the mother-source PDF and the Persian/English operational PDFs (and DOCX only where needed).
- Render page images and inspect page order, Persian RTL shaping, fonts, tables, headers/footers, page numbering, missing text, clipping, and alignment.
- Compare each PDF with its corresponding editable source and Markdown representation.
- Record page-level evidence, file SHA-256 checksums, and exact edition/version identifiers.
- Treat incomplete/ambiguous pages as unresolved; do not infer missing content.

## 6. Proposed next stages

- **009H2:** PDF/DOCX visual and page-level inspection, contingent on accessible binary files.
- **009H3:** Persian Part VIII annex A–J source verification and extraction comparison.
- **010:** Independent scientific/source checks of flagged claims and citations, with evidence and uncertainty recorded.

## 7. Limitations and safeguards

This inventory is not a full text comparison, scientific/legal review, approval, ratification, publication authorization, or certification. No Charter text was changed. No website deployment, institutional formation, appointment, authorization, or activation is implied.

## 8. Review decision

**Inventory result: LIMITED PASS for repository-path and duplicate-blob inventory.**  
**Visual/source verification: PENDING.**  
**Canonical approved baseline: NOT CONFIRMED.**

