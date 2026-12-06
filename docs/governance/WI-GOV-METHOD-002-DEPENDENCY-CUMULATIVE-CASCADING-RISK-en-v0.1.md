# Method for Dependency, Cumulative and Cascading Risk Analysis
**Document ID:** WI-GOV-METHOD-002 | **Version:** 0.1 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** R-02 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001

## 1. Purpose and position
This method provides a reproducible descriptive approach to mapping dependencies and analyzing correlated, cumulative and cascading risk scenarios. It supplements WI-GOV-FRAMEWORK-004 and WI-GOV-METHOD-001. It addresses the methodological gap identified in R-02; it does not establish an operational risk system or authorize decisions.

The method is designed to make relationships, assumptions, evidence, propagation pathways and shared consequences visible. It does not convert a network diagram into a probability model or a composite risk score.

## 2. Authority and methodological safeguards
This document:
- creates no institution, committee, role, risk owner, decision authority, escalation channel or operational workflow;
- approves no risk appetite, tolerance, threshold, rating scale, weight, score, correlation coefficient or aggregation formula;
- does not authorize risk acceptance, control implementation, suspension, resource allocation or external communication;
- does not infer causation from correlation, temporal sequence or visual proximity alone;
- does not treat missing dependency data as evidence of independence or absence of risk.

Any operational criteria, data access, specialist method or decision authority must be established separately through valid instruments. Until then, outputs are analytical drafts.

## 3. Analytical concepts
Use the controlled glossary meanings:
- **Risk dependency (RSK-034):** a relationship in which realization, change or control of one risk affects another risk's likelihood, consequences or status.
- **Correlation (RSK-035):** association between variables or risks; not, by itself, proof of causation.
- **Cumulative risk (RSK-036):** combined effects of multiple risks or exposures in a context and time horizon, with shared consequences counted only once in the aggregate.
- **Cascading risk (RSK-037):** propagation of effects through dependent systems, services or objectives in successive stages.

Distinguish a risk, its source/driver, an uncertain event, a consequence, a control, a dependency and an affected objective. Do not use these terms interchangeably.

## 4. Unit of analysis and boundaries
Define before mapping:
1. the objective(s), rights, services or values under examination;
2. organizational, geographic, technical and stakeholder boundaries;
3. the observation period and forward-looking time horizon;
4. the system-of-interest and material external interfaces;
5. the level of detail and inclusion/exclusion rationale;
6. available evidence, access restrictions and known blind spots.

A map is incomplete by definition when relevant external dependencies cannot be observed. Mark such boundaries explicitly rather than silently treating them as independent.

## 5. Dependency register: node model
Assign each element a stable identifier and version. A node may represent:
- a risk scenario;
- a source, driver or initiating event;
- an asset, service, process, supplier or infrastructure component;
- a control or shared control;
- an objective, stakeholder group or consequence;
- an external condition or environmental factor.

For each node record, where applicable:
- ID, type, concise description and scope;
- related objective and risk-register reference;
- owner/source named in an existing authoritative record, if any (do not appoint one);
- evidence references, dates and provenance;
- time validity, assumptions and confidence limitations;
- status: observed, inferred, proposed or unknown;
- inclusion rationale and known omissions.

Do not place personal or sensitive data in a map unless its use is independently authorized and necessary. Prefer role or system identifiers over personal names.

## 6. Dependency register: edge model
Represent a relationship as a directed or undirected edge only when the direction is supported or is explicitly marked unknown. Record:
- source-node ID and target-node ID;
- relationship type: causal, enabling, inhibiting, resource, operational, data, contractual, control, temporal or contextual;
- direction and mechanism, or why direction is unknown;
- evidence and provenance;
- time window and conditions under which the relation applies;
- whether the relation is observed, tested, inferred, hypothesized or disputed;
- alternative explanations and confidence limitations.

A directed arrow is a representation of a stated hypothesis or supported mechanism, not proof. For each material edge, state what evidence would falsify or materially weaken it.

## 7. Relationship classification
Classify relationships without assigning numeric strength:
- **Causal:** evidence supports a mechanism by which one condition contributes to another.
- **Enabling/constraining:** a condition makes another event more or less feasible without being sufficient to cause it.
- **Shared cause:** one upstream driver may affect multiple risks or outcomes.
- **Common dependency:** multiple elements rely on the same supplier, service, infrastructure, dataset, person-role or external condition.
- **Common control:** multiple risks rely on the same control or control environment.
- **Resource competition:** multiple activities depend on a constrained resource.
- **Temporal/sequential:** events are ordered in time, with causality not necessarily established.
- **Statistical association:** variables co-vary in observed data; causal interpretation remains unproven.
- **Feedback:** an effect may alter a condition that subsequently influences the initiating or another event.
- **Unknown/disputed:** available evidence does not support a defensible classification.

One relationship may have more than one label; explain each label and avoid overstating certainty.

## 8. Reproducible mapping procedure
Apply and document the following sequence:
1. **Freeze scope:** record map ID, version, boundary, date, horizon and analyst assumptions.
2. **Collect inputs:** identify source risk records, process maps, architecture/interface records, incident and audit evidence, supplier/service dependencies and relevant environmental observations.
3. **Normalize entities:** reconcile duplicate names and IDs; preserve source identifiers and provenance.
4. **Identify nodes:** include initiating conditions, intermediate dependencies, controls, objectives and consequences.
5. **Identify edges:** document mechanism, direction, evidence, time conditions and alternative explanations.
6. **Challenge the map:** search for missing external dependencies, common causes, shared controls, feedback loops and reverse dependencies.
7. **Validate with independent evidence:** where available, compare the proposed relationship with incident chronology, tests, contracts, technical records or other independent sources.
8. **Record dissent:** retain competing maps and disputed edges; do not erase differences by averaging.
9. **Version and reproduce:** retain source snapshots or stable references, transformation steps, analyst notes and change history.

If the source records cannot be shared, retain a controlled reference, custodian/source description and retrieval date sufficient for an authorized reviewer to reproduce the analysis.

## 9. Correlation and causal reasoning
Correlation can arise from a common cause, selection effects, changing exposure, measurement artifacts, seasonality, temporal coincidence or a causal relationship. Therefore:
- identify the measured variables, population, period and data-generating process;
- test whether the association persists across relevant subsets or periods where evidence permits;
- examine plausible common causes and reverse causation;
- distinguish correlation evidence from mechanism evidence;
- document confounders, missingness, measurement error and model limitations;
- do not infer independence from a lack of observed correlation.

Any statistical analysis must identify the dataset, version, transformations, model assumptions, validation approach and reproducible procedure. No default coefficient, significance threshold or dependence parameter is prescribed here.

## 10. Cascading-scenario construction
Construct a cascade as a sequence of conditional transitions:
- initiating condition or event;
- first affected component, service or objective;
- propagation mechanism and dependency;
- intermediate event(s);
- subsequent affected component(s);
- final and secondary consequences;
- controls, barriers, recovery mechanisms and possible points of interruption.

For every transition, record:
- the condition required for propagation;
- evidence that the transition is plausible;
- time ordering and potential delay;
- conditions that could interrupt, contain or amplify it;
- alternative pathways and uncertainty.

Do not assume every downstream node will fail because an upstream event occurred. Mark conditional links and branch points. Include reverse or feedback pathways only where a mechanism is described.

## 11. Cumulative-risk analysis and double-counting controls
Cumulative analysis must distinguish:
1. **Distinct consequences:** different effects that can be described independently.
2. **Shared consequence:** one outcome produced or contributed to by multiple scenarios.
3. **Overlapping descriptions:** different records that refer to the same underlying impact.
4. **Compounding interaction:** one effect changes the scale, duration, distribution or reversibility of another.
5. **Sequential accumulation:** repeated exposures or events build over time.
6. **Systemic consequence:** an effect propagates across multiple objectives, services or boundaries.

Use a consequence ledger with a stable consequence ID. For each consequence record:
- concise outcome definition and affected objective/population;
- time and geographic/system boundary;
- contributing scenario IDs and causal/conditional pathways;
- evidence and uncertainty;
- whether it is distinct, shared, overlapping or compounding;
- primary record used for aggregate presentation and cross-references to contributing records.

Apply these controls:
- Count a shared underlying outcome once in any descriptive aggregate; cross-reference every contributing scenario.
- Do not add estimates from overlapping populations, time periods, loss categories or consequence descriptions without demonstrating that they are disjoint.
- Keep separate dimensions (human, legal, operational, financial, environmental, data, trust and intergenerational) separate unless a valid, independently approved method permits combination.
- Where interactions amplify an outcome, describe the interaction explicitly; do not simply add component estimates.
- If overlap cannot be resolved, report the possible overlap and a non-combined range or narrative; do not fabricate a point total.
- Preserve both scenario-level views and the system-level consequence ledger so that de-duplication does not hide individual pathways.

No arithmetic aggregation formula is established by this method.

## 12. Shared causes, controls and concentration
Identify conditions that may affect multiple risks at once, including:
- common suppliers, cloud or communications services, utilities and infrastructure;
- shared identity, access, data, software or recovery components;
- concentration of knowledge or critical work in one role or provider;
- common legal, geopolitical, environmental or market conditions;
- controls whose failure or compromise could affect multiple scenarios.

For each shared dependency or control, document the affected nodes, failure or degradation mechanism, substitutability, recovery assumptions, evidence and uncertainty. Do not infer that a control is effective merely because it is common or centrally documented.

## 13. Feedback loops and dynamic change
For a suspected feedback loop, record the complete pathway, direction of each edge, delay, reinforcing or balancing mechanism, boundary conditions and evidence. Distinguish a conceptual loop from one observed in operation. Where timing or system behaviour is unknown, state that the loop's dynamic effect is not estimable.

Revisit maps when material changes to systems, providers, processes, objectives, controls, external conditions or evidence are documented. This method sets no mandatory review interval or alert threshold.

## 14. Scenario comparison, sensitivity and uncertainty
Compare scenarios only within a clearly stated common boundary and time horizon. Record differences in exposure, assumptions, evidence coverage and consequence definitions. Avoid rankings where comparability is not established.

For material dependencies, examine alternative states such as:
- dependency available and functioning;
- degraded or delayed;
- unavailable;
- compromised or providing misleading output;
- substituted by an alternative;
- recovery delayed or unavailable.

These are scenario states, not probability assignments. Record which assumptions change the pathway, whether a shared cause changes multiple risks, and which evidence could distinguish competing explanations. Keep epistemic uncertainty, data gaps and inherent variability separate as in WI-GOV-METHOD-001.

## 15. Minimum analysis record
A dependency/cumulative-risk analysis record should contain:
- analysis ID, version, date and status;
- objective, boundary, horizon and system-of-interest;
- source records and their versions;
- node register and edge register;
- relationship classifications and evidence;
- cascade scenarios and conditional transitions;
- consequence ledger and de-duplication decisions;
- shared causes, dependencies and controls;
- correlation/causation limitations;
- feedback loops and dynamic assumptions;
- sensitivity cases, unknowns and dissent;
- analyst, independent reviewer if one exists under a valid instrument, and change history;
- limitations and unresolved questions.

## 16. Quality-control checklist
A map is ready for analytical review only when:
- scope, boundary and horizon are explicit;
- nodes and edges have stable IDs and source traceability;
- direction and relationship type are justified or marked unknown;
- correlation is not presented as causation;
- shared causes, common dependencies and controls have been considered;
- cascade transitions are conditional and evidence-linked;
- shared and overlapping consequences are identified in a consequence ledger;
- double-counting decisions are explicit and reproducible;
- uncertainty, dissent and missing data are visible;
- conclusions do not exceed the evidence.

This checklist is a documentation-quality test, not an acceptance criterion, risk threshold or authorization to act.

## 17. Limitations and preconditions for use
The method cannot compensate for incomplete source data, inaccessible interfaces, unobserved dependencies, poor incident records or invalid assumptions. Maps are models of bounded knowledge, not complete representations of reality. Independent technical, legal, environmental, safety, privacy or financial expertise may be necessary depending on the subject.

Any organization adopting this method must separately establish lawful data access, confidentiality, retention, competent review and decision arrangements. This document creates none of those powers or processes.

## 18. Status and references
- Status: design draft; non-normative; unapproved.
- No numerical dependency strength, correlation coefficient, probability, weight, score, aggregation formula, ranking or threshold is prescribed.
- No authority, role, committee, risk owner or operational workflow is created.
- WI-GOV-FRAMEWORK-004, WI-GOV-METHOD-001, the controlled glossary, Authority Matrix and Charter remain unchanged.
- WisdomPact RC: **HOLD**.

References:
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-001-RISK-ASSESSMENT-CRITERIA-en-v0.1.md`
- `docs/governance/WI-GOV-GLOSSARY-001-RISK-MANAGEMENT-en-v0.1.md`
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-003-INTERNAL-CONTROLS-AUDIT-INDEPENDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-AUTHORITY-MATRIX-001-v0.1.md`
