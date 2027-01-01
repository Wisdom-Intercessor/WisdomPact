# WI-CHARTER-ARCHIVE-REG-001 — Source & Artifact Register v0.1

**Parent record:** WI-CHARTER-ACADEMIC-ARCHIVE-001  
**Record status:** WORKING / metadata verified for listed artifacts  
**Date:** 2027-01-01  
**Rule:** SHA-256 values were calculated from the exact raw bytes materialized from the Library. They identify these exact byte sequences; they do not certify authenticity, authorship, or legal validity.

## 1. Primary source register

| ID | Artifact | Role / version | Extent | Bytes | SHA-256 | Audit status |
|---|---|---|---:|---:|---|---|
| SRC-FA-WORD-001 | Immortal Wisdom Global Charter_8888.docx | Persian mother-source A; source edition, 158 pages | 158 pp. | 2,588,279 | b7a89e885f42e1cf4aeb3f345e7328c3a55f7daaee5bca7ea3b2605084f6cfbd | Primary; structural extraction available; clause-level comparison ongoing |
| SRC-FA-PDF-001 | Eternal Wisdom Charter (Wisdom Pact).pdf | Persian mother-source B; scanned PDF | 107 pp. | 9,728,861 | 4930a9ff2e563df4d5662fc066827edbe0a67af2e1d0e68207ca604b06a04a1a | Primary; image-based; complete OCR/page audit pending |
| SRC-EN-PDF-001 | Eternal-Wisdom-Charter-v1.0-EN.pdf | English structured edition v1.0 (2026) | 60 pp. | 2,002,150 | bae2dfc9a2f6636b8b6292d37d9fefaba286649520188597f6c50fd2f783ad98 | Comparison edition; clause-level alignment not established |

## 2. Working audit artifacts

| ID | Artifact | Version / role | Bytes | SHA-256 | Status |
|---|---|---|---:|---|---|
| AUD-REPORT-0020 | Eternal_Wisdom_Charter_Master_Comparative_Audit_v2.0_WORKING.docx | Comparative audit framework/report | 46,038 | 73df95d10875604b133742e51f513f5a714e556e95fd1004af061705e2c860d4 | WORKING; not a certified concordance |
| AUD-REGISTER-0020 | Eternal_Wisdom_Charter_Clause_Register_v2.0_WORKING.xlsx | Clause-level working register | 25,239 | ea5fedc824903ea489043acb6b5f5c1357e53393fa0771eb8ddb6ce9d0cff3a4 | WORKING; completeness and row-level validation pending |

## 3. Provenance and immutable references

- Library file IDs: Word `file_0000000007e4821184cc083d64761640`; Persian PDF `file_000000009c70922fadf121055bd4f1f3`; English PDF `file_000000005a68921083d34183b78691db`; audit DOCX `file_00000000ec64922f82ef53a1d8de683e`; register XLSX `file_000000004d3c922fbf368f5a85c0daa7`.
- The duplicate Library listing for the Persian PDF has a separate Library entry ID but the same byte size; the hash above is calculated from the materialized source file ID listed here.
- Do not replace, normalize, OCR-overwrite, or silently rename the primary sources. Any OCR/transcription must be a separately versioned derivative with page-level provenance.
- No version numbers have been inferred where the source metadata does not establish them. Record the original source identity separately from the audit record version.

## 4. Cross-system links

- Notion archive parent: https://app.notion.com/p/4471e4cae7e5818f9426f2540c0b1f50
- GitHub repository: https://github.com/Wisdom-Intercessor/WisdomPact
- Related economic pillar audit: Notion page WI-CHARTER-AUD-8P-01; GitHub PR #222 MERGED (audit artifact only). Clause-level supplement WI-CHARTER-AUD-8P-01-CL v0.1: PR #232 MERGED on 2026-12-31 22:52:00 UTC (audit artifact only). Technology clause-level supplement WI-CHARTER-AUD-8P-02-CL v0.1: PR #233 MERGED (merge commit 887fa1c0e7e6df6e4367d3e52365928dbc833e8e); audit artifact only.
- Eight individual Part III audit files are in GitHub main:
  - WI-CHARTER-AUD-8P-01 — PR #222 — blob SHA `02d27de134c9a62bbc28be089b86ca3ecebc7332`.
  - WI-CHARTER-AUD-8P-02 — PR #224 — blob SHA `6c8e8ba6bcb0f1f09f99536cdfc893f53ea30aa3`.
  - WI-CHARTER-AUD-8P-03 — PR #225 — blob SHA `6754bcf4f632a5b8eaaaa3be197d57fcea96bbd3`.
  - WI-CHARTER-AUD-8P-04 — PR #226 — blob SHA `d6cc75b99fd9882e5fe8a1c2f1726222c9d8af62`.
  - WI-CHARTER-AUD-8P-05 — PR #227 — blob SHA `acc3e4219bfbc398476694152f457695967f317b`.
  - WI-CHARTER-AUD-8P-06 — PR #228 — blob SHA `bc8ba338e409cb2225e4c04b353401605cf8ac31`.
  - WI-CHARTER-AUD-8P-07 — PR #229 — blob SHA `f2266a2b8a14dcd98cb9b13b8c34ecb8195a54c6`.
  - WI-CHARTER-AUD-8P-08 — PR #230 — blob SHA `0286d87bdc3c4a94365782bd2fe4e91efc9159f3`.
- Cross-pillar synthesis WI-CHARTER-AUD-8P-X v0.1: GitHub PR #231 MERGED on 2026-12-31 22:43:45 UTC; merge commit `9d4e081730714e4e142ef579b93e3fad9787fbf2`. The PR merge accepts the audit record only; it is not Charter approval.
- Synthesis file: https://github.com/Wisdom-Intercessor/WisdomPact/blob/main/docs/audit/traceability/WI-CHARTER-AUD-8P-X-Cross-Pillar-Synthesis-Conflict-Register-fa-en-v0.1.md
- Notion synthesis page: https://app.notion.com/p/4471e4cae7e5817cb3cef06463bacc00?pvs=204
- The merged status of PRs #222 and #224–#231 means the audit records are in main; it does not certify or approve the Charter.
- Economic clause-level supplement WI-CHARTER-AUD-8P-01-CL v0.1 is merged in PR #232; this is acceptance of the audit record only, not Charter approval. It records visually verified Persian PDF pp. 90–91 alongside Word pp. 133–134 and English clauses.
- Technology clause-level supplement WI-CHARTER-AUD-8P-02-CL v0.1 is tracked in PR #233 (OPEN / DRAFT / UNMERGED). It corrects Word pagination to pp. 134–136 and confirms Persian PDF pp. 91–92, where p. 92 contains the remaining references and begins Pillar 3.

## 5. Verification and remaining controls

- Raw-file materialization succeeded for all five listed artifacts.
- SHA-256 calculation completed against those materialized bytes.
- Page counts and sizes are recorded from source metadata; they do not replace visual/page-level verification.
- Missing at this stage: original DOCX's source upload date/author metadata review; PDF embedded metadata and page-by-page OCR verification; English PDF clause-level mapping; any external signature or authenticity validation.
- The two Persian sources remain co-primary and independent. The English file is a comparison edition, not a replacement.
- GitHub PR merge state is not a source approval. No PR is to be merged without explicit user approval.


## Clause-level audit supplements — 2027-01-01

| Record | Scope | GitHub status | Evidence note |
|---|---|---|---|
| WI-CHARTER-AUD-8P-01-CL v0.1 | Persian Part III, Pillar 1 — Economy | PR #232 MERGED 2026-12-31 22:52:00 UTC | Word pp. 133–134; PDF pp. 90–91; audit artifact only |
| WI-CHARTER-AUD-8P-02-CL v0.1 | Persian Part III, Pillar 2 — Technology, Science and Ethical Innovation | PR #233 MERGED | Word pp. 134–136, extract lines 1650–1671; PDF pp. 91–92; audit artifact only |

The technology supplement also records a pagination correction to the earlier thematic audit: Word pp. 134–136 (not pp. 135–136). PDF pp. 91–92 remains correct because page 92 carries the Pillar 2 references before Pillar 3 begins.


## Current clause-level supplement status — refreshed 2027-01-01

This status snapshot supersedes earlier stale status labels in this register. **MERGED** means that an audit record was added to the repository; it does not approve the Charter or the recommendations contained in any audit.

| Record | Persian pillar | PR | Current GitHub status | Merge commit / note |
|---|---|---:|---|---|
| WI-CHARTER-AUD-8P-01-CL v0.1 | 1 — Economy | #232 | MERGED | 29d6795e101df5032fbc01e5b75b4aa8397f4ea3 |
| WI-CHARTER-AUD-8P-02-CL v0.1 | 2 — Technology, science and ethical innovation | #233 | MERGED | 887fa1c0e7e6df6e4367d3e52365928dbc833e8e |
| WI-CHARTER-AUD-8P-03-CL v0.1 | 3 — Environment and life sustainability | #234 | MERGED | 7e13437c08857bd19232f048df7c5513463ead9c |
| WI-CHARTER-AUD-8P-04-CL v0.1 | 4 — Security, peace and civilizational justice | #235 | MERGED | edd46c0e068040dcfd95c2b45307b6194dc05cfa |
| WI-CHARTER-AUD-8P-05-CL v0.1 | 5 — Creativity, arts and civilizational inspiration | #236 | MERGED | 41e8909525e6ec3e2b0df1259851ed8fc409e5bb |
| WI-CHARTER-AUD-8P-06-CL v0.1 | 6 — Generations and intergenerational responsibility | #237 | MERGED | 559dd2eaf60c7f17c1736a22a420ad2a9239b06a |

The sixth-pillar supplement also corrects a narrow omission in the parent thematic crosswalk: English Part X, Covenant 7 (“The Covenant with Future Generations”) is an additional correspondence. No Persian or English mother-source text is changed.


## Current clause-level supplement status — refreshed 2027-01-01

This status snapshot supersedes earlier stale labels in this register. **MERGED** means that an audit artifact was added to the repository; it does not approve the Charter or any recommendations.

| Record | Persian pillar | PR | Current GitHub status | Merge commit / note |
|---|---|---:|---|---|
| WI-CHARTER-AUD-8P-01-CL v0.1 | 1 — Economy | #232 | MERGED | 29d6795e101df5032fbc01e5b75b4aa8397f4ea3 |
| WI-CHARTER-AUD-8P-02-CL v0.1 | 2 — Technology, science and ethical innovation | #233 | MERGED | 887fa1c0e7e6df6e4367d3e52365928dbc833e8e |
| WI-CHARTER-AUD-8P-03-CL v0.1 | 3 — Environment and life sustainability | #234 | MERGED | 7e13437c08857bd19232f048df7c5513463ead9c |
| WI-CHARTER-AUD-8P-04-CL v0.1 | 4 — Security, peace and civilizational justice | #235 | MERGED | edd46c0e068040dcfd95c2b45307b6194dc05cfa |
| WI-CHARTER-AUD-8P-05-CL v0.1 | 5 — Creativity, arts and civilizational inspiration | #236 | MERGED | 41e8909525e6ec3e2b0df1259851ed8fc409e5bb |
| WI-CHARTER-AUD-8P-06-CL v0.1 | 6 — Generations and intergenerational responsibility | #237 | MERGED | 559dd2eaf60c7f17c1736a22a420ad2a9239b06a |
| WI-CHARTER-AUD-8P-07-CL v0.1 | 7 — Wisdom-centered governance and global cooperation | #238 | MERGED | e41194c4987917635341420b47aba71cc8e261a5 |

The seventh-pillar supplement records GOV-01–GOV-07 and distinguishes the English institutional expansion from a direct translation of the Persian pillar. No mother-source text is changed.


## Clause-level supplement — final pillar status snapshot (2027-01-01)

The following table is based on live GitHub PR states checked on 2027-01-01. **MERGED** denotes repository acceptance of an audit artifact only; it does not approve the Charter, a translation, or recommendations.

| Record | Persian pillar | PR | Current status | Merge commit / note |
|---|---|---:|---|---|
| WI-CHARTER-AUD-8P-01-CL v0.1 | 1 — Economy | #232 | MERGED | 29d6795e101df5032fbc01e5b75b4aa8397f4ea3 |
| WI-CHARTER-AUD-8P-02-CL v0.1 | 2 — Technology, science and ethical innovation | #233 | MERGED | 887fa1c0e7e6df6e4367d3e52365928dbc833e8e |
| WI-CHARTER-AUD-8P-03-CL v0.1 | 3 — Environment and life sustainability | #234 | MERGED | 7e13437c08857bd19232f048df7c5513463ead9c |
| WI-CHARTER-AUD-8P-04-CL v0.1 | 4 — Security, peace and civilizational justice | #235 | MERGED | edd46c0e068040dcfd95c2b45307b6194dc05cfa |
| WI-CHARTER-AUD-8P-05-CL v0.1 | 5 — Creativity, arts and civilizational inspiration | #236 | MERGED | 41e8909525e6ec3e2b0df1259851ed8fc409e5bb |
| WI-CHARTER-AUD-8P-06-CL v0.1 | 6 — Generations and intergenerational responsibility | #237 | MERGED | 559dd2eaf60c7f17c1736a22a420ad2a9239b06a |
| WI-CHARTER-AUD-8P-07-CL v0.1 | 7 — Wisdom-centered governance and global cooperation | #238 | MERGED | e41194c4987917635341420b47aba71cc8e261a5 |
| WI-CHARTER-AUD-8P-08-CL v0.1 | 8 — Cosmic connection and the human future | #239 | OPEN / DRAFT / UNMERGED | Under review; no merge requested |

The eighth-pillar supplement corrects the Word source span to pp. 146–148 (the heading begins at the end of p. 146), adds the English Part I Preface, Part II Taoism reference and Part XI Technical Appendix to traceability, and separates cosmological evidence from philosophical, theological and metaphorical statements. It keeps outer-space law conditional; the Persian pillar does not itself establish a space programme.


## Clause-level cross-pillar integration — current status snapshot (2027-01-01)

All eight individual clause-level supplements were checked against live GitHub PR state and fetched from `main`. **MERGED** means the audit artifact is in the repository; it does not approve the Charter or the audit recommendations.

| Pillar | Clause-level record | PR | Status | Merge commit |
|---|---|---:|---|---|
| 1. Economy | WI-CHARTER-AUD-8P-01-CL v0.1 | #232 | MERGED | 29d6795e101df5032fbc01e5b75b4aa8397f4ea3 |
| 2. Technology | WI-CHARTER-AUD-8P-02-CL v0.1 | #233 | MERGED | 887fa1c0e7e6df6e4367d3e52365928dbc833e8e |
| 3. Environment | WI-CHARTER-AUD-8P-03-CL v0.1 | #234 | MERGED | 7e13437c08857bd19232f048df7c5513463ead9c |
| 4. Security and peace | WI-CHARTER-AUD-8P-04-CL v0.1 | #235 | MERGED | edd46c0e068040dcfd95c2b45307b6194dc05cfa |
| 5. Creativity and arts | WI-CHARTER-AUD-8P-05-CL v0.1 | #236 | MERGED | 41e8909525e6ec3e2b0df1259851ed8fc409e5bb |
| 6. Generations | WI-CHARTER-AUD-8P-06-CL v0.1 | #237 | MERGED | 559dd2eaf60c7f17c1736a22a420ad2a9239b06a |
| 7. Wisdom-centered governance | WI-CHARTER-AUD-8P-07-CL v0.1 | #238 | MERGED | e41194c4987917635341420b47aba71cc8e261a5 |
| 8. Cosmic connection | WI-CHARTER-AUD-8P-08-CL v0.1 | #239 | MERGED | 23b4b8dcbeffcdb0f78d8c6b1e72b710a642e7d4 |

The eight registers total **71 coded source units**. The separate cross-pillar clause integration is `WI-CHARTER-AUD-8P-X-CL v0.1`, proposed through PR #240 (OPEN / DRAFT / UNMERGED). Its record adds clause-level links to X-01–X-12 and six specific sub-issues SX-13–SX-18. The Persian Word, scanned PDF and English comparison source texts remain unchanged; RC remains HOLD.
