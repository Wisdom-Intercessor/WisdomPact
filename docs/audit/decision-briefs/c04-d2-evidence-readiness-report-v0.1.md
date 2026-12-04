# D2 v0.3 — Evidence Readiness Inventory
## Version 0.1 — repository and evidence availability audit
**Date:** 2026-12-04  
**Status:** Internal audit artifact; non-normative; not an expert review  
**Scope:** D2 v0.3 package, supporting methods, and independent-review preparation  
**Baseline:** `main` after PR #123 merge

## 1. Executive result

The eight internal D2 package files named by the expert-review dossier were fetched successfully from the repository. The independent-review referral register added in PR #123 was also fetched successfully. This confirms repository presence and content identity by Git blob SHA; it does not establish scientific validity, legal conformity, field readiness, or independent approval.

The dossier's outstanding evidence list remains materially open: the actual questionnaire/interviewer guide, food codebook, executable indicator calculations and synthetic test vectors, field dataset with sampling metadata, costing/supply inputs, jurisdiction-specific complaint procedure, and jurisdiction-specific legal analysis were not present among the inspected D2 package files.

**Critical provenance blocker:** D2 materials cite page 84 of a 107-page scanned mother source. In this pass, that exact 107-page source PDF and page image were not verified. The current `charter/CHARTER.md` fetched from `main` begins with literal PDF extraction markers and identifies itself as a 57-page operational rewrite. It must not be substituted as proof of the cited 107-page source or page-84 wording. The canonical source PDF, version, checksum and page image must be recovered and checked.

## 2. Classification

- `PRESENT_REPO_FILE`: exact repository file fetched from `main`; presence only.
- `REFERENCED_NOT_RECHECKED`: cited in a repository report, but source copy/version/hash was not captured in this audit.
- `NOT_PROVIDED`: not present among the inspected D2 package files; do not infer nonexistence elsewhere.
- `BLOCKED_PROVENANCE_CHECK`: a source claim cannot be closed until the exact source artifact and cited page are inspected.

The companion CSV records each item, evidence basis, gap and next action. Blob SHAs are Git object identifiers, not independent SHA-256 checksums of downloaded files.

## 3. Verified repository package

| ID | File | Git blob SHA | Audit disposition |
|---|---|---|---|
| D2-E01 | Assessment framework v0.3 | `91fa8d8b293eb6974138a7b5616b7f50aa94f443` | Present; draft |
| D2-E02 | Indicator dictionary v0.3 | `a936ca12da2cd2b6a16058e4000be8ce8fc63213` | Present; proposed indicators |
| D2-E03 | Normative draft v0.3 | `a0e546cf5693eba0b563585604585b97282e86a1` | Present; non-approved |
| D2-E04 | Essential package method v0.1 | `a921b387ab5b1eb7aa73b492a751bb82d66a87d6` | Present; no package or costing decision |
| D2-E05 | Validation/review plan v0.1 | `6855fe3ed29f1ec97b63c217c6aaae4c2d8cce58` | Present; documentary review only |
| D2-E06 | N02 coding control protocol v0.1 | `1135fab32f143848fd918bc6422b0a8156c2b44c` | Present; not field-ready |
| D2-E07 | Complaint measurement note v0.1 | `420601e1c83576d060b133714eb58a1d9fa6bfa3` | Present; no real jurisdiction workflow |
| D2-E08 | Internal review register v0.3 | `d85468b3eff585e2082e0260f70530a3f6dd932e` | Present; not independent endorsement |
| D2-E09 | Independent reviewer referral register v0.1 | `d58a84d96f842319de9b37e70e02993e18bb0a21` | Present; all six reviewer rows remain uncontacted |

## 4. Outstanding evidence

1. **Mother-source provenance:** exact 107-page scanned source, its version and checksum, and visual verification of page 84.
2. **Survey instrument:** actual questionnaire and interviewer guide.
3. **Food coding:** source-mapped codebook, including mixed dishes, local foods and missing/ambiguous cases.
4. **Reproducibility:** calculation implementation, synthetic test data, expected outputs and edge-case tests.
5. **Field evidence:** lawfully obtained dataset, sampling frame, weights, field dates, nonresponse and quality metadata; absent data means no empirical performance claim.
6. **Costing and supply:** dated prices, population denominators, supply/capacity and budget inputs; no numerical costing or F1/F2 comparison is supportable yet.
7. **Complaint operations:** real process, deadlines, appeal route and competent authority for a named jurisdiction.
8. **Legal analysis:** jurisdiction-specific applicable-law map and qualified review.
9. **External standards preservation:** version-locked official WHO/UNICEF and UNICEF documents. The validation plan cites official URLs, but this audit did not capture the source files, exact editions, access dates or hashes.

## 5. Safe next sequence

- First resolve the mother-source provenance blocker and verify the page-84 quotation against the page image.
- Then assemble a source bundle with exact versions, access dates, page/table references and cryptographic hashes.
- Build the questionnaire, codebook and synthetic test suite only against the locked official methodology; do not collect child data until ethics, consent/assent, data protection and jurisdictional approvals are established.
- Keep field evidence and costing explicitly unavailable until lawful, authoritative inputs exist.
- Complete the complaint and legal evidence only after the implementing jurisdiction is selected.
- Populate reviewer invitations only after the review bundle is complete and the user separately approves any external outreach.

## 6. Governance boundary

This inventory does not amend the Charter, approve D2, choose F1/F2, set a nutrition package or budget, validate legal rights, authorize field research, contact reviewers, or change the release status. D2 remains non-approved; F1/F2 remain undecided; RC remains `HOLD`.
