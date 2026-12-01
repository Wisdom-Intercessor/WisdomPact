# Stage 014 — Owner Decision Matrix for Stage 013 Proposals
## WP-GOV-014 | v0.1 | Decision support only

**Status:** Recommendations prepared; owner decisions pending.  
**Scope:** Governance decision record for proposals 013-01 through 013-04.  
**Safeguard:** This document does not approve amendments or alter the Charter text, translations, PDF/DOCX files, or release assets.

---

## Decision protocol

For each item, the Charter owner should choose one option:
- **Approve recommendation**
- **Approve an alternative**
- **Defer pending evidence/review**
- **Reject / retain current wording with an explicit caveat**

After decisions are recorded, prepare a separate implementation PR containing only approved changes. No proposal is approved by merging this decision matrix.

## 013-01 — Persian «فرزانگی» etymology

**Issue:** The existing derivation from «فرز» is not adequately substantiated.

**Recommendation:** Replace the asserted derivation with conservative language: «فرزانگی» is an abstract noun associated with «فرزانه». If historical etymology is retained, cite a reliable lexicographic source and describe its evidence carefully; otherwise omit etymology.

**Options**
1. Approve conservative wording (recommended).
2. Keep a contemporary gloss only, without etymological claim.
3. Defer etymology for specialist review.

**Owner decision:** Pending.

## 013-02 — Distinguish research frameworks

**Issue:** Berlin Wisdom Paradigm and Sternberg's Balance Theory are distinct frameworks and should not be attributed as one joint theory.

**Recommendation:** Separate entries and identify authorship accurately:
- **Berlin Wisdom Paradigm** (Baltes and colleagues, including Staudinger): framework for studying expert knowledge and judgment concerning fundamental life problems, especially in complex and uncertain contexts.
- **Sternberg's Balance Theory of Wisdom:** wisdom involves applying tacit knowledge and values to balance intrapersonal, interpersonal, and extrapersonal interests toward a common good.

Keep descriptions concise and cite foundational sources in the implementation PR.

**Options**
1. Approve separate entries (recommended).
2. Use a short neutral distinction without detailed summaries.
3. Defer named-model descriptions pending a full scientific-definition review.

**Owner decision:** Pending.

## 013-03 — Hafez quotation and English rendering

**Issue:** The Persian couplet is included, but the English translation's provenance is not documented.

**Recommendation:** Retain the Persian quotation, document the consulted edition/source and numbering (noting that ghazal numbering can vary by edition), and label the English text as an in-house rendering unless a published translator and edition are verified.

**Options**
1. Approve source documentation and explicitly label the English rendering as project translation (recommended if confirmed).
2. Select a printed critical edition and record complete bibliographic details.
3. Keep the Persian text but temporarily remove the English rendering until provenance is confirmed.

**Owner decision:** Pending.

## 013-04 — Shakespeare, Hamlet 1.3

**Issue:** «خود باش» is a free paraphrase rather than a close rendering of “To thine own self be true.”

**Recommendation:** Use «با خویشتن خویش صادق باش» as a proposed project rendering, cite *Hamlet*, Act 1, Scene 3, and label the Persian as an in-house translation. If «خود باش» is retained, label it explicitly as a free paraphrase.

**Options**
1. Approve the proposed project rendering (recommended).
2. Select and cite a published Persian translation.
3. Retain «خود باش» as an explicitly labeled paraphrase.

**Owner decision:** Pending.

## Implementation and release controls

- Owner decisions must be recorded explicitly, item by item.
- The implementation PR must change only approved items and preserve bilingual parity.
- Verify citations and wording against primary or reliable sources.
- Do not regenerate or replace release assets until the implementation is reviewed and approved.
- Review PDF/DOCX rendered appearance separately; no visual inspection is claimed in this stage.

## English summary

This decision matrix offers recommended dispositions for four bilingual amendment proposals. It is advisory and does not amend or approve the Charter. The owner must make and record decisions. Approved changes will be implemented in a separate PR, followed by citation, bilingual consistency, and release-file review.
