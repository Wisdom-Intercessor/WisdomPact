# External Scientific Source Review — Child Growth, Nutrition and Evidence Governance

**Review date:** 2026-12-05  
**Repository:** `Wisdom-Intercessor/WisdomPact`  
**Scope:** Bibliographic verification and evidence-based preliminary mapping of two newly uploaded WHO publications. This is a source review, not a charter amendment, medical guideline, or endorsement by the publishing organizations.

## 1. Source identity and provenance

| Repository file | Verified publication | Publisher / date | Official record |
|---|---|---|---|
| `docs/audit/924154693X_eng.pdf` | *WHO Child Growth Standards: Length/height-for-age, Weight-for-age, Weight-for-length, Weight-for-height and Body Mass Index-for-age: Methods and Development*; ISBN 924154693X; 312 pages | World Health Organization, 11 November 2006 | https://www.who.int/publications/i/item/924154693X |
| `docs/audit/9789240100190-eng.pdf` | *The UNICEF-WHO-World Bank Joint Child Malnutrition Estimates (JME) Standard Methodology*; ISBN 978-92-4-010019-0; 51 pages | UNICEF, WHO and World Bank, 2024 | https://www.who.int/publications/i/item/9789240100190 |

The publication identities match the uploaded filenames and the official publisher records. The repository blobs were fetched successfully; their Git blob SHAs at review time were:
- `924154693X_eng.pdf`: `ed77c20871d94e0bf962a0d7597165b073d405ad`
- `9789240100190-eng.pdf`: `cfeee2537673a2629bb2209afc051f8c1f09e7b6`

**Integrity limitation:** these are Git blob identifiers, not SHA-256 checksums. A byte-for-byte checksum comparison against the official publisher downloads has not been completed. The first file's GitHub preview error is not evidence of PDF corruption; the second file's preview was visible in the user's screenshot.

## 2. Source A — WHO Child Growth Standards (2006)

### What the source establishes
The WHO publication describes the design and methods of the WHO Multicentre Growth Reference Study (MGRS), and the construction of child growth standards for length/height-for-age, weight-for-age, weight-for-length/height and BMI-for-age. WHO reports that the MGRS was conducted from 1997 to 2003 and collected primary growth data from 8,440 healthy breastfed infants and young children in Brazil, Ghana, India, Norway, Oman and the United States.

The publication's contents identify, among other topics:
- study design and anthropometry methods;
- sample description and data cleaning/exclusions;
- statistical methods for constructing growth curves;
- indicator-specific standards and comparisons with earlier NCHS and CDC references.

The WHO description characterizes these standards as a tool for assessing physiological growth under optimal environmental conditions, intended for use across populations. This is a growth-assessment reference, not a complete child-health, nutrition-policy, or social-protection framework.

### Relevance to WisdomPact
- **Primary conceptual fit:** the charter's child-rights protocol (Protocol 2), and its provisions on birth, health, growth and equal dignity.
- **Secondary fit:** the global health and pandemic protocol (Protocol 8), where population-level health monitoring and early identification of risks are addressed.
- **Evidence role:** supplies a recognized technical reference for defining and interpreting selected under-five growth indicators. It does not by itself establish the causes of growth outcomes or prescribe a complete policy response.

### Limitations to preserve
- The source dates from 2006. It is foundational for the standards it documents, but should not be treated as the only or newest operational guidance.
- Its population and methods must be described accurately; a standard is not a diagnosis of an individual child and should not be converted into a rigid social or legal judgment.
- Any proposed charter indicator must specify its population, age range, measurement protocol, disaggregation, data source, uncertainty and safeguards.

## 3. Source B — UNICEF-WHO-World Bank JME Standard Methodology (2024)

### What the source establishes
The 51-page methodology documents how the Joint Child Malnutrition Estimates group compiles, reviews, harmonizes and analyses data to produce national, regional and global estimates for SDG indicators 2.2.1 (child stunting), 2.2.2(1) (child overweight) and 2.2.2(2) (child wasting).

Its structure covers:
1. the JME process and SDG context;
2. review of household surveys and administrative/surveillance sources;
3. harmonization and standardization of microdata;
4. special adjustments, including rural-to-national, growth-standard and age adjustments;
5. calculation of national, regional and global estimates;
6. future methodological considerations;
7. consultation with national SDG focal points;
8. dissemination and reporting;
9. tools, databases and products.

Specific methodological safeguards visible in the source include preference for microdata where available; documented review and exclusion reasons for data sources; standardized methods to improve comparability; attention to sampling frames, response rates and missing measurements; anonymized identifiers; and equity-monitoring variables such as residence, geography, wealth and mother's education. The document also describes country consultation and reporting responsibilities.

### Relevance to WisdomPact
- **Primary conceptual fit:** child-rights Protocol 2 and global-health Protocol 8.
- **Data and accountability fit:** Principle 14-4, “Open knowledge, responsible data and privacy”; the charter's monitoring, reporting and accountability section; and its annex on monitoring, evaluation and review.
- **Governance implication:** a charter indicator system should document data provenance, inclusion/exclusion criteria, definitions, methods, uncertainty, revisions, country consultation and privacy safeguards. Comparability must not erase national context or within-country inequalities.

### Limitations to preserve
- JME estimates are specifically about child malnutrition indicators; they are not a general-purpose measure of wisdom, human development or institutional performance.
- Modelled estimates and observed survey estimates are not interchangeable. The method documents where modelling is used and why.
- Data gaps, source exclusions, measurement bias and update schedules must remain visible. A single headline estimate must not conceal uncertainty or unequal outcomes.
- The publication describes the methodology at the time of writing; future editions may revise criteria and methods.

## 4. Preliminary traceability to the current Persian charter

The current `charter/CHARTER.md` was fetched from `main` for this review (blob SHA `a4d885f75feed170461131be4e352dfef5160fb8`). The following are candidate evidence links, not amendments or approval decisions:

| Source evidence | Existing charter location | Proposed use in the next traceability pass |
|---|---|---|
| WHO growth standards and anthropometric indicators | Human/birth and health provisions; Protocol 2 — Children's Rights | Check whether child growth, nutrition, early development and access to preventive services are explicitly covered and operationally measurable |
| JME data-source review, standardized analysis and quality checks | Protocol 8 — Global Health and Pandemics | Add traceability for reliable population-health monitoring, surveillance quality and transparent reporting |
| Anonymized IDs, data dictionaries and privacy-sensitive microdata | Principle 14-4 — Open Knowledge, Responsible Data and Privacy; Protocol 9 — Cybersecurity, Privacy and Data Sovereignty | Verify that data openness is balanced with purpose limitation, minimization, anonymization, access controls and accountable stewardship |
| Disaggregation by residence, geography, wealth and maternal education | Monitoring and Accountability section; Annex E — Monitoring, Evaluation and Review | Test whether monitoring detects distributional inequality rather than reporting only national averages |
| Country consultation and reporting roles | Governance institutions; reporting and accountability provisions | Clarify national ownership, independent review, public explanation, correction and appeal mechanisms |

The mapping above is intentionally limited to existing headings and provisions verified in the current Persian source. English-language equivalence and article-level coverage have not been re-audited in this source review.

## 5. Findings and recommended next actions

1. Retain both publications as distinct reference sources: the 2006 WHO growth-standard methods and the 2024 inter-agency JME estimation methodology.
2. In the next traceability matrix revision, map each relevant source concept to exact charter articles and clauses, distinguishing **direct coverage**, **partial coverage**, **indirect coverage** and **unresolved gap**.
3. For any proposed child-health or nutrition indicator, require a technical specification: definition, denominator, age band, data source, collection frequency, disaggregation, uncertainty, quality checks, privacy basis, responsible institution and review pathway.
4. Do not copy WHO/UNICEF/World Bank logos or imply institutional endorsement. The JME publication is licensed CC BY-NC-SA 3.0 IGO; adaptations and translations must preserve the licence and the required disclaimer. Verify the rights statement of the 2006 publication before reproducing its figures or tables.
5. Keep the release candidate on **HOLD**. This source review does not resolve the existing Persian/English parity, PDF rendering, source-mother reconciliation or charter-approval blockers.

## 6. Review boundaries

- No charter text, policy, principle, protocol or indicator was changed.
- No health target, threshold or score was invented.
- No claim is made that the two uploaded PDFs have been checksum-verified against the publisher originals.
- The 2024 JME PDF was reviewed through its official WHO-hosted full text. The 2006 WHO publication was checked against its official publication record and indexed contents; a full page-by-page re-review of the 312-page uploaded copy remains outstanding.

## References

1. World Health Organization. (2006). *WHO child growth standards: length/height-for-age, weight-for-age, weight-for-length, weight-for-height and body mass index-for-age: methods and development*. https://www.who.int/publications/i/item/924154693X
2. UNICEF, World Health Organization & World Bank. (2024). *The UNICEF-WHO-World Bank Joint Child Malnutrition Estimates (JME) standard methodology*. https://www.who.int/publications/i/item/9789240100190
3. WHO Child Growth Standards toolkit and indicators. https://www.who.int/toolkits/child-growth-standards/standards
4. UNICEF JME methodology resource. https://data.unicef.org/resources/jme-standard-methodology/
