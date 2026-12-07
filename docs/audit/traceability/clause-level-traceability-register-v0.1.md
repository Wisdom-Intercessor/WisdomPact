# WisdomPact — Clause-Level Traceability Register v0.1

**Date:** 2026-12-07  
**Status:** Working audit instrument — NOT a completeness or equivalence certification  
**Parent crosswalk:** [24-domain operational mapping v0.2](24-domain-operational-mapping-v0.2.md)  
**Structured source:** [24-domain operational mapping v0.2 CSV](24-domain-operational-mapping-v0.2.csv)

## 1. Purpose

This register establishes a controlled, auditable unit of work for comparing the 107-page Persian mother-source PDF with the current operational Persian and English Charter texts. It converts the existing 24-position structural crosswalk into a clause-level workflow. It does not amend Charter wording, approve any interpretation, or change the release disposition.

## 2. Source snapshots

| Source | Snapshot / identifier |
|---|---|
| Mother source | Persian scanned PDF, 107 pages |
| Mother-source SHA-256 | `adc8a9b50cf89f56ac9ed4a1680618fbc1e2af161e560054744ddd012464bff3` |
| Operational Persian | `charter/CHARTER.md`, blob `169c5efcf444670ad7290a75a7514411a941fa5b`, 1181 lines |
| Operational English | `charter/CHARTER-EN.md`, blob `e485e811a69c743d9128779851c73ae547dd1343`, 1166 lines |

Line numbers and blob identifiers are snapshot-specific. Recompute them whenever either source changes. The scanned Persian mother source remains the authority for source wording; OCR is a search aid, not a substitute for visual inspection.

## 3. Unit of comparison

Create one register row for each independently meaningful source clause, not merely one row per heading. Where a source paragraph contains multiple duties, rights, exceptions, sanctions or evidence claims, split it into atomic rows while preserving its original page and sequence.

Every completed row must contain:
1. Stable source ID: `M-[page]-[sequence]` (for example, `M-050-01`).
2. Exact mother-source page and visual locator (heading, paragraph, list item or table).
3. Short source proposition in Persian; quote only the minimum needed to identify the clause.
4. Operational Persian destination: stable heading plus exact clause text/locator.
5. Operational English destination: stable heading plus exact clause text/locator.
6. Disposition and rationale.
7. Evidence / exception / implementation / sanction fields, each independently checked.
8. Reviewer, review date and unresolved question.

Do not infer missing source clauses from a heading-level match. Do not silently normalize source wording or number sequences.

## 4. Controlled disposition vocabulary

| Code | Meaning | Acceptance rule |
|---|---|---|
| PRESERVED | Meaning and operative effect are retained | Evidence and scope match; cite destination clause |
| MERGED | Source clause is combined with one or more clauses | List all source and destination IDs; show no lost duty or exception |
| SPLIT | One source clause is distributed across multiple clauses | List every destination; verify combined coverage |
| MOVED | Clause is relocated without intended substantive change | Record old/new locations and confirm unchanged effect |
| REWRITTEN | Wording changes while intended meaning remains | Human semantic review required |
| OMITTED | No operational destination found | Must remain an open gap; never auto-accept |
| ADDED | Operational clause has no identified mother-source counterpart | Record rationale and authority for addition |
| UNRESOLVED | Evidence is insufficient or meaning is ambiguous | Keep open; do not certify |
| NOT_ASSESSED | Clause-level comparison has not yet been performed | Default state for all unreviewed items |

A heading-level overlap is only a candidate mapping. It cannot be marked PRESERVED without clause-level evidence.

## 5. Mandatory comparison dimensions

For each source clause, independently inspect:
- normative force: right, duty, principle, permission, prohibition or recommendation;
- subject and beneficiary: who acts, who benefits and who is accountable;
- scope and conditions: jurisdiction, trigger, threshold, exception and limitation;
- evidence and explanatory material: historical, scientific, ethical, religious, literary or empirical support;
- implementation: responsible actor, process, timing and resources;
- accountability and remedy: monitoring, review, correction, liability and sanction;
- bilingual parity: whether Persian and English preserve the same subject, modality, scope and effect.

Use `NOT_STATED` where the source is silent; do not fill gaps by assumption. Distinguish source silence from extraction failure.

## 6. 24-position work queue

The table below is a queue, not a completed comparison. Candidate destinations are copied from v0.2 and must be verified at clause level.

| Source ID | Mother position | Pages | Candidate operational Persian | Candidate operational English | Priority issue from v0.2 | Clause status |
|---|---|---:|---|---|---|---|
| F-01 | Earth — dignity of Earth | 21–28 | Principles 1–3 | Principles 1–3 | Mother evidence and clauses | NOT_ASSESSED |
| F-02 | Human — dignity and responsibility | 29–40 | Principles 4–8 | Principles 4–8 | Birth/death, freedom and responsibility | NOT_ASSESSED |
| F-03 | Spacetime — motion and transformation | 41–49 | Principles 9–11 | Principles 9–11 | Renumbering/version history | NOT_ASSESSED |
| F-04 | Pure Water | 50–56 | Principle 12; 12-1–12-16 | Principle 12; 12-1–12-16 | Evidence and intentional-pollution sanctions | NOT_ASSESSED |
| F-05 | Beneficent Soil | 57–63 | Principle 13; 13-1–13-16 | Principle 13; 13-1–13-16 | Evidence and fertile-soil liability | NOT_ASSESSED |
| F-06 | Fire of Knowledge | 64–73 | Principle 14; 14-1–14-16 | Principle 14; 14-1–14-16 | Four source principles reorganized into 16 headings | NOT_ASSESSED |
| F-07 | Air–Wisdom | 74–80 | Principle 15; 15-1–15-3 | Principle 15; 15-1–15-3 | Cosmic scope and cultural evidence compressed | NOT_ASSESSED |
| C-01 | Wisdom and human judgment | 81 | Principle Zero; definition; Institutions 1–2 | Same candidate areas | Governing principle vs independent domain | NOT_ASSESSED |
| C-02 | Justice, ethics and truth | 82 | Principles 3, 7; Protocols 4–6; monitoring | Same candidate areas | Detailed justice dimensions | NOT_ASSESSED |
| C-03 | Freedom, dignity and human rights | 83 | Principles 4, 7; Protocols 1–4; Appendix H | Principles 4, 7; Protocols 1–4 | Integration vs omission | NOT_ASSESSED |
| C-04 | Family and child | 84 | Principle 5; Protocols 1–2 | Same candidate areas | No independent TOC heading | NOT_ASSESSED |
| C-05 | Health and treatment | 85 | Principle 8; Protocol 8; monitoring | Same candidate areas | Access, quality, prevention, public health | NOT_ASSESSED |
| C-06 | Education, knowledge and culture | 86–87 | Principles 14-11, 14-12; institutions; Appendix D | Principles 14-11, 14-12; institutions | Education, culture, language and local arts | NOT_ASSESSED |
| C-07 | Creativity, art — cultural placement | 87 | Principle 14-12; Institution 4 | Same candidate areas | Overlap with D-05 | NOT_ASSESSED |
| C-08 | Society, peace and coexistence | 88 | Protocols 4, 6; Institutions 1–4 | Same candidate areas | Participation, dialogue and institutional powers | NOT_ASSESSED |
| C-09 | Media and information | 89 | Principle 14-12; Protocol 9; Appendices G, J | Principle 14-12; Protocol 9 | Information access and media responsibility | NOT_ASSESSED |
| D-01 | Fair, transparent and wise economy | 90 | Principle 3; Protocol 5; Institution 5; monitoring; Appendix J | Principle 3; Protocol 5; Institution 5; monitoring | Macroeconomics, labor, resource sharing | NOT_ASSESSED |
| D-02 | Ethical technology, science and innovation | 91 | Principle 14; Protocols 9–10; Institutions 2, 4 | Same candidate areas | Enabling principles vs risk controls | NOT_ASSESSED |
| D-03 | Environment and sustainable life | 92–93 | Principles 1–3, 12, 13, 15; monitoring | Same candidate areas | Water, soil, air and ecosystem indicators | NOT_ASSESSED |
| D-04 | Security, peace and civilizational justice | 93–94 | Protocols 4, 6; Institutions 1–3; monitoring | Same candidate areas | Human, collective and institutional security | NOT_ASSESSED |
| D-05 | Creativity, art — civilizational placement | 94–95 | Principle 14-12; Institution 4 | Same candidate areas | Overlap with C-07 | NOT_ASSESSED |
| D-06 | Generations and intergenerational responsibility | 95 | Principles 1, 3, 6, 10, 11; water/soil; Appendix D | Principles 1, 3, 6, 10, 11; water/soil | Future generations' rights | NOT_ASSESSED |
| D-07 | Wisdom-centered governance and global cooperation | 96 | Protocol 4; Institutions 1–5; monitoring; Appendices F–G | Protocol 4; Institutions 1–5; monitoring | Voluntary adoption and non-compulsory authority | NOT_ASSESSED |
| D-08 | Cosmic connection and human future | 97 | Principle Zero; Principles 9–11; Appendices C–D; technical annex | Principle Zero; Principles 9–11; technical annex | Independent domain vs combined horizon | NOT_ASSESSED |

## 7. Mandatory open questions

- F-04: Is the mother-source treatment of intentional water pollution and its stated consequences explicitly retained? Identify exact source and destination clauses.
- F-05: Is the mother-source liability concerning destruction of fertile soil explicitly retained?
- F-06: Which source clauses correspond to each of the 16 operational subheadings, and what was merged, split or omitted?
- F-07: Which cosmic, cultural and six-part analogy elements were retained, compressed, relocated or omitted?
- C-07 / D-05: Are these genuinely distinct cultural and civilizational positions, or duplicate source placements? Do not merge without source-page review.
- D-07: Does the operational text preserve voluntary adoption and the absence of compulsory authority?
- D-08: Is this an independent normative domain or a combined philosophical horizon?

## 8. Bilingual parity protocol

The Persian operational edition is compared first against the Persian mother source. The English operational edition is then compared against the same source through the Persian operational clause IDs. A matching heading or sequence number is insufficient. For each clause, compare agent, modality, object, conditions, exceptions, quantifiers, scope and consequences. Record translation uncertainty explicitly. No independently verified English mother source is currently established in this audit.

## 9. Review gates and release control

- Gate A — source locator and transcription checked against PDF image.
- Gate B — Persian operational destination checked.
- Gate C — English semantic parity checked.
- Gate D — evidence, exceptions and accountability checked.
- Gate E — independent human review and owner disposition recorded.

A row is complete only when all applicable gates have evidence. Unresolved rows remain open. No automated or structural result can approve the Charter. The RC remains **HOLD** until the full review and explicit owner approval are complete.

## 10. Next execution sequence

1. Start with F-01 to F-07, one source clause at a time, using the mother PDF page images and exact operational clauses.
2. Record atomic source IDs and all destinations; do not infer from heading overlap.
3. Resolve explicit gaps in water, soil, fire/knowledge and air/wisdom before broadening to C and D groups.
4. Have a second reviewer independently check all rows marked PRESERVED, MERGED, SPLIT or REWRITTEN.
5. Update this register in a separate reviewed PR; retain this v0.1 as the baseline.

**Disposition:** This PR adds an audit instrument and a 24-position work queue only. It does not claim that clause-level comparison has been completed.
