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


## 8. Additional anthropometry and JME sources verified after PR #127

Two additional official references were identified and their official metadata pages verified:

- **SRC-D2-07 — WHO Child Growth Standards (2006):** official publication dated 11 November 2006; ISBN 924154693X; 312 pages. The WHO IRIS PDF endpoint exposes the publication title page and cataloguing metadata, including the ISBN and 2006 copyright. This is the primary standard basis for length/height-for-age, weight-for-age and weight-for-length/height measures used in D2-O01–O04. Official landing page: https://www.who.int/publications/i/item/924154693X ; official PDF endpoint: https://iris.who.int/bitstream/handle/10665/43413/924154693X_eng.pdf?sequence=1
- **SRC-D2-08 — UNICEF-WHO-World Bank JME standard methodology (2024):** official publication dated 30 September 2024; ISBN 9789240100190; 51 pages. The publication describes the harmonized process for national, regional and global estimates, including source compilation, data-quality assessment, source inclusion/review, modelling and trend production. It is a population-estimation methodology and should not be mistaken for an individual clinical diagnostic protocol. Official landing page: https://www.who.int/publications/i/item/9789240100190 ; official PDF endpoint: https://iris.who.int/bitstream/handle/10665/379080/9789240100190-eng.pdf

### Binary preservation and checksum status

Direct binary download attempts for both official PDFs failed in this execution environment. Therefore the companion register records `Binary_Preserved_in_Repo=NO` and `SHA256=NOT_COMPUTED`. This is deliberate: an official landing page, indexed PDF text, or URL is not equivalent to possessing and hashing the original binary. Exact table/page mapping for O01–O04 remains pending until the PDF files are preserved and inspected.

### Updated next actions

1. Preserve both original WHO PDFs from the official endpoints in the audit source archive, without conversion or editing; record original filenames, byte sizes, retrieval timestamps and SHA-256.
2. Inspect the locked PDFs and add precise page/table/annex references for O01–O04; separately identify which JME controls apply only to population-level data inclusion and estimation.
3. Keep the source register status partial until binary checksums and exact page mappings are available.
4. Do not interpret these additions as expert approval, clinical authorization, or approval to collect child-level data.
