# Stage 017 — Source Freeze Candidate & Release Build Plan

**Status:** Source-freeze candidate for owner review; not a public release or ratification  
**Repository base commit:** `7e01d34c199cbdc530c31308b6debf94f748f910`  
**Scope:** Identify the two operational Markdown text sources and define controlled release-build gates.  
**No binary assets, Charter text, website files, or publishing workflows are modified.**

## 1. Candidate source pair

| Language | Candidate operational source | Blob SHA at base |
|---|---|---|
| Persian | `charter/CHARTER.md` | `a4d885f75feed170461131be4e352dfef5160fb8` |
| English | `charter/CHARTER-EN.md` | `3ff4354fea807a3f6253c6a39e13d5887a580eb3` |

These are identified as the current operational edition text pair by repository documentation. They are **not yet declared ratified or canonical released sources**. The freeze is a reproducibility checkpoint for review only.

## 2. Current release-artifact inventory (metadata)

- Persian DOCX: `charter/fa/Eternal_Wisdom_Global_Charter_FA.docx`
- English DOCX: `charter/en/Eternal_Wisdom_Global_Charter_EN.docx`
- Persian PDF: `charter/fa/Eternal_Wisdom_Global_Charter_Wisdom_Pact_FA'.pdf`
- English PDF: `charter/en/Eternal_Wisdom_Global_Charter_Wisdom_Pact_EN'.pdf`
- Release copies also exist in `charter/releases/`; current tree metadata shows duplicate paths with matching blob SHAs for the available DOCX/PDF copies. Filename apostrophe inconsistencies and legacy “Global” naming remain unresolved.

## 3. Freeze and build protocol

1. Owner reviews and merges this candidate freeze manifest.
2. On the merged commit, record exact source file blob SHAs and repository commit SHA as the immutable build inputs.
3. Build Persian and English DOCX and PDF from the exact frozen sources using one documented reproducible conversion workflow.
4. Compare both language versions section-by-section for numbering, structure, semantic correspondence, citations, terms, and footnotes.
5. Extract text from generated binaries and compare against the frozen source text; report conversion omissions or altered text.
6. Render all PDFs to page images and inspect every page for Persian RTL, fonts, clipping, page numbering, tables, links, citations, headers/footers, and page breaks.
7. Inspect DOCX rendering in a compatible office renderer; verify page flow, tables, headings, RTL, and typography.
8. Verify duplicate release artifacts with checksums and establish canonical filenames/locations without deleting legacy files.
9. Add a release manifest with language, edition/version, build date, source commit and blob SHAs, toolchain versions, output checksums, and QA evidence.
10. Submit the Release Candidate in a separate PR for owner review. No release tag, public announcement, website deployment, or activation of governance functions without explicit approval.

## 4. Decision gates

- **G0 — Source freeze:** review and approve candidate source pair and exact commit.
- **G1 — Bilingual integrity:** clause-level alignment passes; discrepancies are resolved or explicitly recorded.
- **G2 — Build integrity:** DOCX/PDF text matches frozen sources and generation process is documented.
- **G3 — Visual quality:** page-by-page visual inspection completed for both languages and formats.
- **G4 — Provenance and identity:** canonical names, version, status, lineage, and release manifest verified.
- **G5 — Owner approval:** explicit approval of the Release Candidate before tagging or publication.

## 5. Hold points and limitations

- The initial mother-source PDF has not been fully transcribed and compared to the operational edition.
- Clause-level semantic bilingual alignment has not been completed in this stage.
- Binary files were not downloaded, text-extracted, regenerated, or visually inspected in this stage.
- This manifest does not declare the Charter ratified, legally binding, approved for external publication, or canonical.
- Stage 017 only establishes a candidate reproducibility checkpoint and controlled build procedure. Release readiness remains **HOLD** pending gates G1–G5.
