# D2 v0.3 — Official Source Register and Version-Control Status
## Version 0.1 — documentary source verification
**Audit date:** 2026-12-04  
**Status:** Internal audit artifact; non-normative; not independent expert review  
**Baseline:** `main` after PR #125 merge

## 1. Purpose
This register identifies the six official WHO/UNICEF sources cited by the D2 validation plan, verifies their official landing pages and visible bibliographic/indicator metadata, and records whether the source binary has been preserved and cryptographically hashed.

## 2. Verification findings
- WHO GHO MAD metadata page: official page verified; IMRID 7047. The page defines MAD for children 6–23 months and explicitly adds at least two milk feeds for non-breastfed children.
- WHO GHO MMF metadata page: official page verified; IMRID 7045. The page defines age/breastfeeding-specific thresholds and clarifies that feedings include meals and snacks other than trivial amounts; it also defines milk feeds.
- WHO/UNICEF 2021 IYCF publication: official landing page verified; publication date 12 April 2021, ISBN 9789240018389, 122 pages. The page describes 17 recommended indicators and survey collection/calculation tools. The linked 2.5 MB PDF was exposed, but binary retrieval failed in this runtime; no checksum is claimed.
- WHO IYCF NLiS page: official guidance page verified. It is contextual guidance, not a replacement for the technical 2021 definitions.
- WHO malnutrition NLiS page: official guidance page verified. It defines underweight as weight-for-age below -2 SD of the WHO Child Growth Standards median and notes that underweight is a composite indicator.
- UNICEF Personal Data Protection: official landing page and PDF text verified. The PDF identifies POLICY/DFAM/2020/001 and an effective date of 15 July 2020. It is UNICEF's internal policy, not a generally binding law or proof of compliance in a jurisdiction. The PDF binary could not be downloaded in this runtime, so no checksum is claimed.

## 3. Source-lock status
**Status: PARTIAL — bibliographic and page-level verification completed; binary source lock remains open.**

No SHA-256 values are supplied for these six sources because the binary source files were not preserved in this repository and binary downloads failed in this runtime. A URL, landing page, page crawl, or web citation is not a cryptographic source lock. The dynamic WHO GHO and NLiS pages do not expose a stable edition date in the reviewed page view; their content should be captured with an access timestamp and, where available, an archived response or export.

## 4. Methodological controls discovered
1. Keep MAD and MMF as distinct indicators with explicit breastfeeding branches.
2. Preserve the WHO GHO MMF distinction between milk feeds and other dairy/food groups; do not treat milk-feed counting as identical across breastfed and non-breastfed branches.
3. Use the WHO/UNICEF 2021 technical publication as the primary method reference for questionnaire wording, food-group coding, and calculation—not the summary NLiS page.
4. Treat underweight as a population indicator and composite measure; do not infer cause or individual diagnosis from it.
5. Scope UNICEF's data-protection policy correctly: it governs UNICEF processing systems/personnel and is a benchmark reference only. D2 still needs jurisdiction-specific legal analysis and a project-specific data protection assessment.

## 5. Remaining source-lock actions
- Obtain the official 2021 IYCF PDF and UNICEF policy PDF as files; record original filename, byte size, SHA-256, retrieval date and exact official URL.
- Obtain the primary WHO Child Growth Standards reference and the exact technical reference needed for D2-O04, then record edition, relevant tables/pages and checksum.
- Capture dated copies or metadata exports for the two WHO GHO indicator pages and the two NLiS pages; record capture method and checksum.
- Reconcile each D2 indicator dictionary row against exact page/table/paragraph locations in the locked sources.
- Only after the above, produce survey instrument, food codebook and synthetic test vectors. Do not collect child data until ethical, consent/assent, data-protection and jurisdictional approvals exist.

## 6. Governance boundary
This register does not approve D2, select F1/F2, authorize field research, contact reviewers, amend the Charter or change RC. D2 remains non-approved; F1/F2 remain undecided; RC remains `HOLD`.

## 7. Official source URLs
All six URLs and their verified metadata are recorded in the companion CSV. Access date for this documentary review: 2026-12-04.
