# F-01 — P28-06 / P28-07 Register Correction

**Date:** 2026-12-09  
**Source:** `Eternal Wisdom Global Charter(Wisdom Pact).pdf`, PDF page 28 (1-indexed)  
**Purpose:** Correct item boundaries in the source-audit sequence without deleting prior audit history.

## 1. Correct source segmentation

Direct reinspection of the original page-28 scan confirms two distinct historical propositions:

- **P28-06:** «تمدن‌های ایران، مصر، بین‌النهرین، هند و چین بر «عدالت زمین» بنا شده‌اند.»
- **P28-07:** «امپراتوری‌هایی که زمین را تخریب کردند (روم متأخر، تمدن مایا، برخی تمدن‌های صنعتی) دچار فروپاشی اکولوژیک شدند.»

The propositions have separate subjects and claims. P28-06 is a comparative civilizational-foundation claim about «عدالت زمین». P28-07 is a historical and causal claim about environmental destruction and ecological collapse.

## 2. Audit history and correction

PR #195 added `F-01-P28-06-Historical-Ecological-Claims-Source-Check-v0.1.md` and examined selected environmental-stress case studies. That work is relevant to P28-07, but the file's P28-06 identifier incorrectly combined the two adjacent propositions and did not separately assess the «عدالت زمین» claim.

The earlier merged file is retained for traceability. It is not deleted or silently rewritten. The following dedicated records provide the corrected item mapping:

- `F-01-P28-06-Earth-Justice-Civilizational-Claim-Check-v0.1.md`
- `F-01-P28-07-Ecological-Collapse-Causal-Claim-Check-v0.1.md`

The base inventory `F-01-Earth-Evidence-Review-PDF-pp26-28-v0.1.md` already lists P28-06 and P28-07 separately; this correction aligns the detailed audit records with that inventory.

## 3. Current dispositions

- **P28-06:** Source presence verified; definition of «عدالت زمین» absent; universal founding claim NOT VERIFIED.
- **P28-07:** Source transcription verified; selected regional environmental-stress cases are supported with qualifications; blanket ecological-collapse and causal claim NOT VERIFIED; industrial-civilization examples unresolved.
- **P28-01 to P28-04:** attribution/quotation questions remain unresolved as documented in their individual audit records.
- **P28-05:** Saadi attribution and *Golestan* locator verified; definitive first-line variant remains unresolved; Earth–human gloss is commentary, not Saadi's verse.

## 4. Release boundary

This correction is documentation-only. It does not change operative Charter text, release artifacts, deployment, GitHub Pages, DNS, hosting, or repository visibility. WisdomPact RC remains **HOLD**.
