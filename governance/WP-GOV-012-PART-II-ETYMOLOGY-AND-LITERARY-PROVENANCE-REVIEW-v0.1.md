# Stage 012 — Part II Etymology and Literary Provenance Review

**Status:** Focused source-critical desk review  
**Version:** 0.1  
**Scope:** Persian etymology, Hafez citation, Shakespeare attribution, and the Baltes/Sternberg naming issue in Part II  
**Baseline:** `main` at `64df7de7c8e6ced186862e8fe4b85b053e9485c4`  
**Change boundary:** Report only. No Charter text, translation, PDF, DOCX, or release asset is modified.

## 1. Purpose and method

Stage 009A recorded unresolved source questions in Part II. Stage 011 reviewed the scientific claims but intentionally left Persian etymology and the Hafez/Shakespeare primary-text checks open. This report addresses those specific items against the currently committed Persian and English Markdown extractions and accessible dictionary/literary source records.

This is a focused desk review, not a critical edition of Hafez, a full historical-linguistics study, or a certified translation review. Digital text witnesses can establish wording and common numbering, but do not by themselves settle all manuscript and edition variants.

## 2. Findings

### 012-01 — The derivation “فرزانگی از فرز (هوش، خرد)” is not supported as written

**Severity:** MODERATE — etymological accuracy  
**Assessment:** CONTRADICTED / MISLEADING AS CURRENTLY WORDED

The Persian Charter says: «فرزانگی از “فرز” (هوش، خرد)»; the English version says “From ‘farz’ (intelligence, reason).” The reviewed dictionary evidence does not support treating modern Persian فرز as the stated lexical root meaning intelligence/reason.

The Dehkhoda entry for **فرزانگی** defines it as wisdom, intellect, sound-mindedness and prudence, and records the Middle Persian form **فرزانکیه**, derived from **فرزانک**. Its entry for **فرزانه** also records Middle Persian **فرزانک**. A separate etymological reference traces **فرزانه** through Middle Persian *farzānag* and a Sanskrit form, rather than deriving it from a standalone modern Persian word فرز. These sources differ in the depth and detail of their historical derivations; they converge against the Charter's simplified gloss “farz = intelligence/reason.”

**Sources:**
- Dehkhoda, “فرزانگی” (via Vajehyab): https://api.vajehyab.com/dehkhoda/فرزانگی
- Dehkhoda, “فرزانه” (via Vajehyab): https://vajehyab.com/dehkhoda/فرزانه
- *An Etymological Dictionary of the Persian Language*, entry “فرزانه” (PDF page 130): https://parsianjoman.org/wp-content/uploads/2022/12/An-Etymological-Dictionary-of-the-Persian-Language.pdf

**Editorial disposition:** Remove the claim “from فرز (intelligence, reason)” from both languages. A conservative replacement would state that فرزانگی is the abstract noun related to فرزانه, and that Dehkhoda records the Middle Persian form فرزانکیه from فرزانک. Do not assert a deeper ultimate origin unless a specialist historical-linguistic source is selected and cited. The exact replacement wording requires owner approval.

### 012-02 — Hafez verse is identifiable as Ghazal 3 in the consulted digital edition; edition/translation attribution remains incomplete

**Severity:** MODERATE — literary provenance and translation attribution  
**Assessment:** PERSIAN VERSE IDENTIFIED; EDITION AND ENGLISH TRANSLATION PROVENANCE PARTIALLY OPEN

The Persian Charter attributes the couplet beginning «حدیث از مطرب و می‌گو...» to “غزل ۳”. The consulted Ganjoor digital text places the couplet in Hafez, Ghazal 3, and gives the corresponding second hemistich as «که کس نگشود و نگشاید به حکمت این معما را». The English Charter also labels it “Hafez (Ghazal 3)” and supplies an English rendering.

The identification is therefore supported for the consulted digital edition. Ghazal numbering can vary between editions and editorial arrangements; the number should not be treated as a universal locator without naming the edition. The English rendering has no translator or edition attribution in the Charter files reviewed. It must not be presented as a verified published translation until that source is identified.

**Sources:**
- Ganjoor, Hafez, Ghazal 3: https://ganjoor.net/hafez/ghazal/sh3/
- Perseus/Scaife ATLAS, Hafez text record for the opening hemistich: https://atlas.perseus.tufts.edu/nodes/urn:cts:farsiLit:hafez.divan.perseus-far1-hemis:1.3.8.1/

**Editorial disposition:** Preserve the Persian couplet subject to final selection of the preferred Divan edition. Add an edition-specific locator (publisher/editor/year/page or stable digital corpus identifier). Identify the English translator and edition; if it is the Charter team's own rendering, label it “English translation prepared for this Charter” rather than implying a published translation. No translator should be invented.

### 012-03 — Shakespeare attribution is Hamlet, Act 1, Scene 3; «خود باش» is an imprecise paraphrase

**Severity:** MODERATE — quotation meaning and translation  
**Assessment:** SOURCE VERIFIED; PERSIAN RENDERING NEEDS CLARIFICATION

The English phrase “To thine own self be true” appears in *Hamlet*, Act 1, Scene 3, in Polonius's advice to Laertes. In the same passage it is followed by the idea that, if one is true to oneself, one cannot then be false to others. The Charter's Persian rendering «خود باش» means approximately “be yourself”; it does not clearly convey the source's emphasis on being true, faithful, or honest to oneself.

**Sources:**
- Folger Shakespeare Library, *Hamlet*, Act 1, Scene 3: https://www.folger.edu/explore/shakespeares-works/hamlet/read/1/3/
- Internet Shakespeare Editions, Quarto 2 text, Act 1, Scene 3: https://internetshakespeare.uvic.ca/doc/Ham_Q2/scene/1.3/index.html

**Editorial disposition:** Cite *Hamlet*, Act 1, Scene 3, and identify the edition/translation used for Persian. If the intended meaning is fidelity or honesty to oneself, consider a Persian rendering such as «با خویشتن خویش صادق باش»; this is a proposed translation, not a claim that it reproduces an established published Persian translation. Alternatively, mark «خود باش» explicitly as a free paraphrase. The owner must select the final wording.

### 012-04 — Baltes is misspelled in Persian and incorrectly grouped with Sternberg under one “Balance Theory”

**Severity:** MODERATE — scholarly attribution  
**Assessment:** ERROR CONFIRMED IN BOTH SOURCE WORDING AND ATTRIBUTION

The Persian scientific definition currently uses «نظریه تعادل در حکمت (بالز و استرنبرگ)»; the English version says “The balance theory of wisdom (Baltes and Sternberg).” This formulation incorrectly groups two distinct research frameworks under one theory and transliterates Baltes incorrectly as «بالز».

The Berlin Wisdom Paradigm is associated with Paul B. Baltes and colleagues, including Ursula M. Staudinger. Sternberg's Balance Theory of Wisdom is a separate framework. The wording must not imply that Baltes co-authored Sternberg's Balance Theory.

**Sources:**
- Baltes, P. B. & Staudinger, U. M. (2000), “Wisdom: A Metaheuristic (Pragmatic) to Orchestrate Mind and Virtue Toward Excellence,” *American Psychologist*: https://doi.org/10.1037/0003-066X.55.1.122
- Sternberg, R. J. (1998), “A Balance Theory of Wisdom,” *Review of General Psychology*: https://doi.org/10.1037/1089-2680.2.4.347

**Editorial disposition:** Separate the descriptions and citations:
1. “Berlin Wisdom Paradigm (Baltes and colleagues; including Staudinger)” — describe only its own model.
2. “Sternberg's Balance Theory of Wisdom” — attribute only to Sternberg.
Use a consistent Persian transliteration for Baltes (for example «بالتس») and retain the Latin spelling in the citation. The exact Persian transliteration should be checked against the project's preferred scholarly style. Any correction must be made symmetrically in Persian and English.

## 3. Consolidated disposition

| ID | Item | Finding | Required owner decision |
|---|---|---|---|
| 012-01 | فرزانگی / فرز | Current derivation unsupported; Middle Persian forms recorded | Approve conservative etymological wording or omit derivation |
| 012-02 | Hafez | Ghazal 3 confirmed in consulted digital edition; English translator uncredited | Select edition and identify/label translation |
| 012-03 | Shakespeare | Hamlet 1.3 confirmed; «خود باش» is a loose paraphrase | Select faithful Persian translation or label paraphrase |
| 012-04 | Baltes / Sternberg | Distinct frameworks conflated; Persian spelling «بالز» is erroneous | Approve separate model descriptions and citations |

## 4. Safeguards and limits

- This report is an evidence and attribution review, not an amendment.
- No Charter wording, bilingual release file, PDF, or DOCX has been changed.
- Ganjoor and Scaife/Perseus are useful digital text witnesses; this report does not claim a manuscript-level critical collation of Hafez.
- No Persian Shakespeare translation has been selected or authenticated.
- Etymological sources consulted do not justify the Charter's current “farz = intelligence/reason” gloss; deeper historical derivation remains a specialist question.
- This report does not constitute peer review, legal review, translation certification, or institutional approval.
- Any amendment must be submitted as a separate owner-reviewed PR after explicit approval of the proposed wording.

## 5. Recommended next action

Prepare a separate, narrowly scoped amendment proposal showing the current Persian and English wording side by side with the proposed alternatives for owner decision. Do not modify the Charter or release assets until that decision is recorded.
