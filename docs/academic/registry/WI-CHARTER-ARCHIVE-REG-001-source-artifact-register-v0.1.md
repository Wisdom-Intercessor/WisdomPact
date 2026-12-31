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
- Economic pillar audit WI-CHARTER-AUD-8P-01: GitHub PR #222 (OPEN / DRAFT / UNMERGED).
- Technology pillar audit WI-CHARTER-AUD-8P-02: file commit dbe66809ee0268e7087bc1b4314e8cfb43725171; blob SHA 6c8e8ba6bcb0f1f09f99536cdfc893f53ea30aa3; GitHub PR #224 (OPEN / DRAFT / UNMERGED).
- Environmental pillar audit WI-CHARTER-AUD-8P-03: file commit 5c11eab274957f04568e16d7df33e3f5a03427a2; blob SHA 6754bcf4f632a5b8eaaaa3be197d57fcea96bbd3; GitHub PR #225 (OPEN / DRAFT / UNMERGED).
- Security, peace and civilizational justice audit WI-CHARTER-AUD-8P-04: file commit 03d84583bf5a67da61e2b549dc1961fdc49fee72; blob SHA d6cc75b99fd9882e5fe8a1c2f1726222c9d8af62; GitHub PR #226 (OPEN / DRAFT / UNMERGED).
- Creativity, arts and civilizational inspiration audit WI-CHARTER-AUD-8P-05: file commit bd06dd2af69e194f3842218b1bcb62727d589483; blob SHA acc3e4219bfbc398476694152f457695967f317b; GitHub PR #227 (OPEN / DRAFT / UNMERGED).
- Generations and intergenerational responsibility audit WI-CHARTER-AUD-8P-06: file commit 10aaf924ffa1a823f2487af9591457549fb8445b; blob SHA bc8ba338e409cb2225e4c04b353401605cf8ac31; GitHub PR #228 (OPEN / DRAFT / UNMERGED).
- Wisdom-centered governance and global cooperation audit WI-CHARTER-AUD-8P-07: file commit da7079ca91b9ef93c533fb1bf9a331ac847cdea2; blob SHA f2266a2b8a14dcd98cb9b13b8c34ecb8195a54c6; GitHub PR #229 (OPEN / DRAFT / UNMERGED).
- Cosmic connection and human future audit WI-CHARTER-AUD-8P-08: file commit e3ee5ce8d41fce33e6c0e922dd5d3162ad895bb4; blob SHA 0286d87bdc3c4a94365782bd2fe4e91efc9159f3; GitHub PR #230 (OPEN / DRAFT / UNMERGED).
- PR status is a review/workflow status, not a source approval or a legal/academic certification.

## 5. Verification and remaining controls

- Raw-file materialization succeeded for all five listed artifacts.
- SHA-256 calculation completed against those materialized bytes.
- Page counts and sizes are recorded from source metadata; they do not replace visual/page-level verification.
- Missing at this stage: original DOCX's source upload date/author metadata review; PDF embedded metadata and page-by-page OCR verification; English PDF clause-level mapping; any external signature or authenticity validation.
- The two Persian sources remain co-primary and independent. The English file is a comparison edition, not a replacement.
- GitHub PR merge state is not a source approval. No PR is to be merged without explicit user approval.
