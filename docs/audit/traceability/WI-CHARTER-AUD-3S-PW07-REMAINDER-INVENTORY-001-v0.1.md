# P-W-07 Remainder Inventory — Batch A01

**Document ID:** WI-CHARTER-AUD-3S-PW07-REMAINDER-INVENTORY-001  
**Version:** 0.1  
**Status:** WORKING SOURCE INVENTORY — NOT A THREE-SOURCE MATCH  
**Date:** 2027-01-02  
**Source:** `Immortal Wisdom Global Charter_8888.docx` (Persian Word master; read-only)  
**Scope:** zero-based Word paragraph indices 2130–2150 inclusive.

## 1. Method and scope

The source DOCX was programmatically read without modifying it. Its paragraph collection contains 2,970 paragraphs, indexed 0–2969 in the extraction library; the pre-existing master index records the source range as 0–2970. This batch preserves the exact zero-based paragraph indices returned by the document parser. Empty paragraphs are retained as structural records so the paragraph-level coverage ledger remains reproducible.

This is an inventory/classification pass only. It does not establish a counterpart in the scanned Persian PDF or English v1.0, and does not assign DT/RA/TR/EA/PR/CF/RV/NA mappings.

## 2. Paragraph-level inventory

| Source locator | Exact extracted text | Provisional classification | Register treatment |
|---|---|---|---|
| P-W ¶2130 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2131 | هر فرد، یک وظیفه اخلاقی و اجتماعی دارد: | Normative proposition / lead-in | Candidate unit; retain exact wording |
| P-W ¶2132 | گسترش، تطبیق و پاسداری از حکمت. | Normative duty / completion of ¶2131 | Candidate unit; assess as one compound unit with ¶2131, not duplicate |
| P-W ¶2133 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2134 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2135 | --- | Section divider / formatting | Structural metadata; no normative unit ID |
| P-W ¶2136 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2137 | بخش ششم — سوگند نهایی هوا و حکمت | Section heading: final Air and Wisdom oath | Structural heading; preserve local wording |
| P-W ¶2138 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2139 | > سوگند به هوایی که در رگ‌های زمین می‌چرخد، | Oath / covenant text | Candidate oath unit |
| P-W ¶2140 | سوگند به حکمت که در رگ‌های انسان می‌دمد، | Oath / covenant text | Candidate oath unit; sequence with ¶2139 |
| P-W ¶2141 | به هوای مقدسِ حیات، | Oath / covenant text | Candidate oath unit |
| P-W ¶2142 | و به حکمت مقدسِ نجات، | Oath / covenant text | Candidate oath unit |
| P-W ¶2143 | که راه بشر، تنها با این دو روشن می‌شود. | Oath / covenant text; syntactic continuation | Candidate oath unit |
| P-W ¶2144 | انسان با حکمت اشرف مخلوقات است، | Oath / normative assertion | High-risk theological/anthropological claim; preserve, do not validate by inference |
| P-W ¶2145 | و انسان بی‌حکمت، مخلوقی پست. | Oath / normative assertion | High-risk dignity-language issue; preserve, flag for author review |
| P-W ¶2146 | من پاسدار هوا و حکمت خواهم بود. | First-person pledge | Candidate oath unit |
| P-W ¶2147 | تا زمین بماند و بشر بماند. | Purpose/closing line of pledge | Candidate oath unit; sequence with ¶2146 |
| P-W ¶2148 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2149 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |
| P-W ¶2150 | *(empty)* | Blank / layout | Retain in coverage ledger; no normative unit ID |

## 3. Batch findings

1. The first substantive text in this remainder is the two-paragraph duty statement at ¶2131–2132. It is provisionally treated as one compound normative unit because the second paragraph completes the grammatical and semantic construction introduced by the first.
2. ¶2137 introduces a distinct final oath section. The oath body occupies ¶2139–2147; line breaks are preserved as separate source paragraphs.
3. ¶2144–2145 contain a dignity-sensitive contrast between the wise and the unwise person. This is not silently softened, deleted, or normalized. It requires an explicit author decision and a careful comparison with the Charter’s human-dignity principle.
4. No English or PDF counterpart is assigned in this batch. A later mapping must search each independent source and record exact locators and evidence.
5. The source parser reports 2,970 paragraph objects (indices 0–2969), while the existing master index uses an inclusive-looking range ending at 2970. This indexing convention must be reconciled in a source-control note; this batch does not silently shift locators.

## 4. Coverage accounting

- Paragraph indices in scope: 21 (2130–2150 inclusive).
- Non-empty paragraphs: 9 (2131, 2132, 2135, 2137, 2139–2147; note that this list contains 12 indices, therefore the verified count is **12 non-empty paragraphs**).
- Empty paragraphs: 9 (2130, 2133, 2134, 2136, 2138, 2148, 2149, 2150).
- Structural divider: 1 (¶2135).
- Heading: 1 (¶2137).
- Candidate normative duty: 1 compound unit (¶2131–2132).
- Oath/pledge sequence: 1 sequence comprising ¶2139–2147, with internal lines retained separately.
- Author-review flag: ¶2144–2145.

**Correction to arithmetic:** the 21 paragraph indices comprise 12 non-empty and 9 empty paragraphs. The non-empty indices are ¶2131, ¶2132, ¶2135, ¶2137, and ¶2139–2147.

## 5. Open items

- [ ] Compare the duty statement and oath against the corresponding pages of the scanned Persian PDF; record page-level visual verification.
- [ ] Inventory the English v1.0 for direct, reorganized, expanded, or absent counterparts; do not assume a translation.
- [ ] Obtain author decision on the wording/ethical implications of ¶2144–2145.
- [ ] Reconcile paragraph-count/index convention (2,970 parser objects, 0–2969) against the master index’s stated 0–2970 range.
- [ ] Reconcile these paragraph units against the 193-row working register without duplicating units.

## 6. Status

**P-W-07 remainder batch A01: SOURCE INVENTORY COMPLETE FOR ¶2130–2150; THREE-SOURCE MAPPING NOT STARTED; NOT READY FOR CLOSURE.**

No master source was edited. No external reviewer was contacted. No author decision was made on the author's behalf.
