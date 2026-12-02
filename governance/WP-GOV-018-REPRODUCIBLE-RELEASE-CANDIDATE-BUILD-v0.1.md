# Stage 018 — Reproducible Release-Candidate Build

**Status:** Build workflow prepared for review; no candidate has been built or approved.
**Release gate:** HOLD.

## Purpose

Provide a repeatable, manually triggered GitHub Actions workflow that converts the two operational Markdown editions into review-only DOCX and PDF candidates and records source and output SHA-256 checksums.

## Source inputs

- Persian: `charter/CHARTER.md`
- English: `charter/CHARTER-EN.md`

The workflow checks out the current `main` branch at run time. The resulting provenance file records the exact commit used, build timestamp, and checksums for both source texts and all generated files.

## Safety and scope

- Manual dispatch only; an explicit boolean input must be enabled.
- Read-only repository permissions.
- Outputs are temporary GitHub Actions artifacts with a 14-day retention period.
- No GitHub Release, tag, commit, website deployment, public publication, or governance activation is performed.
- The output files are review candidates, not approved or ratified editions.

## Required review after a successful run

1. Confirm the recorded source commit is the intended source-freeze checkpoint.
2. Inspect both DOCX files for paragraph order, headings, tables, footnotes, Persian right-to-left direction, and font substitution.
3. Inspect every PDF page for glyph shaping, ligatures, directionality, page breaks, headers/footers, tables, and missing content.
4. Compare both generated editions against the operational source texts; do not infer semantic bilingual equivalence from matching section counts.
5. Compare the generated candidates with the preserved mother PDF and existing legacy DOCX/PDF artifacts.
6. Record reviewer, date, toolchain versions, source hashes, output hashes, defects, and disposition in a subsequent audit.
7. Keep release status on HOLD until provenance, clause-level bilingual alignment, visual QA, and owner approval are complete.

## Known limitation

The build workflow is a first reproducibility pass. The Persian PDF engine/font configuration and all layout details require visual validation. A successful CI job proves only that files were generated; it does not prove textual fidelity, correct RTL rendering, or approval.

## Next controlled step

After this PR is reviewed and merged, run the workflow manually with the explicit build input enabled. Download and inspect the artifacts, then open a separate QA report PR. Do not publish or tag the candidate.
