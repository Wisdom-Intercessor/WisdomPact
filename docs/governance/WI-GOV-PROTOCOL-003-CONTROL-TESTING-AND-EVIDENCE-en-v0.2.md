# Control Testing and Evidence Sufficiency Protocol
**Document ID:** WI-GOV-PROTOCOL-003 | **Version:** 0.2 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** R-03 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001; aligned with findings F-02 and F-05 in WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001

## 1. Purpose and position
This protocol provides a documented, reproducible method for testing control design, verifying implementation, testing operating effectiveness and assessing evidence sufficiency. It addresses the methodological gap in R-03 and supports examination of compensating controls and control-testing programmes. It does not, by itself, establish a control, institution, authority or acceptance decision.

This protocol supplements WI-GOV-FRAMEWORK-003 and WI-GOV-FRAMEWORK-004 and should be read with the evidence-assessment method in WI-GOV-METHOD-001. Control testing, risk assessment and independent audit are distinct activities; a conclusion from one must not be transferred to another without explicit reasoning and evidence.

## 2. Authority boundaries and safeguards
This document:
- appoints no institution, committee, office, control owner, reviewer, auditor or decision authority;
- does not expand or reallocate existing authority and does not replace WI-GOV-AUTHORITY-MATRIX-001;
- prescribes no confidence level, deviation threshold, fixed sample size, mandatory frequency, score, ranking or binding severity classification;
- grants no authority to accept risk, approve a control, close a finding, implement remediation or publish a result;
- does not treat the existence of a document, an operator's assertion or the absence of observed exceptions as proof of effectiveness.

Any actual test requires valid authorization, a defined scope, lawful access to data, information safeguards and identification of a competent reviewer/authority through separate instruments. Without these preconditions, outputs remain analytical drafts.

## 3. Concepts and units of testing
- **Control objective:** the outcome a control is intended to achieve in relation to a defined condition.
- **Control activity:** a specific action or mechanism designed to achieve that objective.
- **Design test:** an assessment of whether the control, if performed as described, is suitably designed for its stated objective and context.
- **Implementation test:** verification that the designed control has actually been established and deployed in the relevant environment.
- **Operating-effectiveness test:** examination of whether the control operated as designed and with supportable consistency during the defined period and conditions.
- **Test population:** the complete set of events, transactions, periods or items to which a test conclusion relates.
- **Sample unit:** an identifiable item within the test population.
- **Exception:** an observation inconsistent with the documented design, expectation or pre-established test criterion.
- **Control deficiency:** a weakness in control design, implementation or operation supported by test evidence.
- **Compensating control:** another control presented as mitigating the absence or limitation of a primary control; its existence alone does not establish adequacy or independence.

## 4. Preconditions and scope definition
Before testing begins, the test record should identify:
1. control identifier and version of the control description;
2. control objective, related risk/process/asset and assertion being tested;
3. test type: design, implementation, operating effectiveness or combined;
4. organizational, system, geographic and temporal boundaries;
5. test period and evidence cut-off date;
6. criteria and authoritative sources used, including version and date;
7. test population, extraction source, completeness procedure and access limitations;
8. sample-selection method and rationale, where sampling is used;
9. expected evidence and collection method;
10. known limitations, conflicts of interest or independence constraints;
11. test authorization and access boundaries under a valid authority instrument.

If the objective, scope, criteria or population cannot be defined, the test must not be reported with a definitive conclusion. The gap should be recorded as a scope limitation or unresolved precondition.

## 5. Baseline control description
For each control, record, to the extent supported by evidence and valid records:
- stable identifier, name and version;
- objective and covered risk/process;
- triggering event and execution conditions;
- activity, logic and expected precision;
- operator and reviewer roles, only where defined in an existing valid instrument;
- frequency or timing stated in the control's authoritative description;
- inputs, outputs, systems and dependencies;
- expected execution evidence and its repository;
- foreseeable exceptions and how they are documented;
- follow-up or remediation mechanism, only to the extent authorized;
- dependent or compensating controls and their relationship to the primary control.

Missing information must be marked “unknown/not recorded”; the analyst must not appoint an owner or invent a frequency or criterion on the organization's behalf.

## 6. Stage 1: Design testing
Design testing asks whether the control, if performed correctly, is logically suitable for its stated objective. Depending on the control, examination may include:
- Is the objective and condition addressed clear and traceable?
- Are the trigger, input, action, output and expected result specified?
- Does the control operate at an appropriate process point and before the relevant consequence, or is its timing limitation explicit?
- Is the control logic and precision descriptively appropriate to the type of error, fraud or disruption considered?
- Are execution and review responsibilities, as documented in valid instruments, free of an evident conflict?
- Does the control depend on data, a system, provider or another control, and has that dependency been examined?
- Are exception, non-performance and control-failure paths and evidence records defined?
- Does a compensating control address the same objective or only part of the primary control's coverage?

Design evidence may be collected through document inspection, interviews, process observation, walkthroughs, logical scenario re-performance and comparison with valid criteria. An interview or verbal assertion alone is not sufficient to establish design or operation.

The result should identify which design elements are supported, which have gaps and which cannot be determined. Suitable design does not prove implementation or operation.

## 7. Stage 2: Implementation testing
This stage verifies that the control exists and is deployed in the environment and scope under examination. Depending on the control, procedures may include:
- direct observation of the control or relevant configuration;
- inspection of configuration, workflow, permissions or system records;
- tracing an actual item from trigger through output and evidence;
- comparing the control description with the live environment under authorized access;
- examining training, communication or handover evidence where relevant.

An approved document, screenshot or interviewee statement, without verification that it relates to the environment and test period, does not by itself establish implementation. Differences between documented design and observed state must be recorded.

## 8. Stage 3: Operating-effectiveness testing
Operating testing examines how the control operated during the defined period. The test method should fit the control's nature:
- **Inspection:** examine a document or trace evidencing performance;
- **Observation:** observe control performance at the time of testing;
- **Inquiry:** obtain an explanation from an operator or reviewer and corroborate it with independent evidence;
- **Re-performance:** repeat a step or calculation to assess the result;
- **Tracing/reconciliation:** follow an item from source to outcome or in the reverse direction;
- **Data analysis:** test data while documenting its source, transformations, rules and limitations.

For each procedure, record the date, tester, source, items examined, steps, result, exceptions and evidence references. Observing a control on one occasion does not establish continuous performance throughout the period. Conclusions must remain bounded to the period, population and conditions actually covered by evidence.

## 9. Population and sample selection
First define the complete population and sample unit. Test population completeness through reconciliation to an independent source, sequence checks, system reports or another explainable procedure. If completeness cannot be established, report the limitation and its effect on the conclusion.

Selection may use a census, statistical sampling or non-statistical/judgmental selection:
- **Census:** examine every item in the population;
- **Statistical sampling:** select items probabilistically using a documented design that reflects population characteristics and the intended inference;
- **Judgmental selection:** target items based on characteristics such as period, type, prior exception, system change or complexity.

For every selection, record the population, unit, method, rationale, temporal/subject coverage, limitations and whether/how conclusions may be generalized. A judgmental sample does not support statistical generalization to the full population. For statistical sampling, the method and sample size must be determined by a competent person using authorized and documented assumptions and parameters; this protocol prescribes no fixed number, tolerable deviation rate or default confidence level.

Selecting only successful or easy items, excluding unusual items without rationale, silently replacing items or ignoring periods with missing data is not acceptable. Every replacement and its reason must be recorded in the workpaper.

## 10. Evidence sufficiency and reliability
Evidence sufficiency is not merely the number of documents. Assess evidence across these dimensions:
- **Relevance:** does it directly address the test assertion and control objective?
- **Source reliability:** what is the source, how is the evidence generated, and can it be altered?
- **Authenticity and integrity:** can identity, timing, integrity and chain of custody be established?
- **Completeness:** are all claimed items or steps covered?
- **Accuracy:** do data and calculations reconcile to the source and criteria?
- **Timeliness:** does the evidence relate to the test period and conditions?
- **Reproducibility:** can an authorized reviewer reconstruct the steps and conclusion?
- **Independence and corroboration:** is an independent source or complementary evidence available?

Direct evidence generated during control performance differs from uncorroborated oral statements; however, every source must be assessed in context. A screenshot or system output without adequate metadata, identifiers, timestamps and provenance may not be reliable.

Contradictory, incomplete, late or unverifiable evidence must not be discarded; it must be recorded and its effect on the conclusion explained. Absence of a record does not necessarily prove non-performance. However, where evidence retention is part of the control design, missing evidence is itself a material test observation.

## 11. Compensating controls and segregation of duties
In response to F-02, a compensating control must be described and tested separately from the primary control. Examination should cover at least:
- the limitation or reason full segregation of duties is impracticable;
- the objective and scope covered by the compensating control, including uncovered elements;
- operational independence and whether the primary control operator can influence performance or outcome of the compensating control;
- conflicts of interest, access rights and shared dependencies;
- reviewer competence and access, only within existing valid instruments;
- actual execution frequency and its relationship to the timing of the primary activity, without inventing a new frequency;
- execution evidence, exception examination and follow-up;
- design, implementation and operating tests of the compensating control itself;
- dependence on a shared control or system that could fail concurrently.

If independence or coverage cannot be established, the limitation must be recorded explicitly. This protocol does not accept a compensating control or create an acceptance authority or substitute power.

## 12. Exception recording and deficiency description
Each exception should have a unique identifier and include at least:
- related control, population and sample unit;
- criterion or documented expectation used;
- observed condition and date;
- evidence and provenance;
- precise description of the deviation or gap;
- possible cause, only where supported by evidence;
- potential effect on the control objective, distinguishing fact from hypothesis;
- recurrence, extent and related items, where established;
- management/operator response, if obtained;
- need for additional evidence or retesting.

Observation types may include design deficiency, non-implementation, operating deviation, missing/weak evidence, scope limitation, inconsistent data or recurring exception. These categories are descriptive; they do not assign severity, risk rating or acceptance decisions.

## 13. Test conclusions
Report each stage separately:
- **Design:** supported; gaps identified; or not determinable from available evidence.
- **Implementation:** verified; not verified; or not determinable.
- **Operation during the test period:** evidence supports the described performance; deviations were observed; or evidence is insufficient for a conclusion.

The report must state scope, period, population, sampling method, limitations and exceptions alongside the conclusion. The word “effective” must not be used absolutely or outside the tested scope. A test conclusion alone is not risk acceptance, final control approval, finding closure or authorization to act. Where valid criteria or decision authority are absent, that absence remains an unresolved precondition.

## 14. Retesting and follow-up
Retesting must be linked to the deficiency and claimed remediation and record:
- exception identifier and prior result;
- claimed change and implementation date;
- control version and scope of change;
- period and population relevant to the retest;
- method and new evidence;
- retest conclusion and remaining limitations.

Implementation of a correction alone does not prove that a deficiency is resolved. Retesting should address the same control objective and the cause/pathway of the deficiency. Formal finding closure is possible only under an existing valid authority; this protocol creates no closure authority.

## 15. Minimum test workpaper
Each workpaper should contain:
- test, control and version identifiers;
- objective, scope, criteria, period and test date;
- test type and procedures performed;
- population, population source, completeness test and sample unit;
- selection method, rationale and generalization limits;
- evidence index with identifier, provenance, timestamp and storage location;
- test steps and results for each step;
- exceptions and links to related records;
- responses, disagreements and contradictory evidence;
- separate design, implementation and operating conclusions;
- limitations, follow-up needs and change history;
- tester and reviewer name/role only where recording is authorized.

## 16. Quality control and reproducibility
Before a result is submitted for review, verify that:
- scope, criteria and test period are clear;
- the population and its completeness are documented;
- sample selection and generalization limits are reproducible;
- every conclusion is linked to specific evidence;
- design, implementation and operation are distinguished;
- exceptions, responses and contradictory evidence are retained;
- evidence is appropriate to the assertion and verifiable;
- conclusions do not exceed the evidence;
- independence or authority limitations are not concealed;
- source versions, data and analytical steps are recorded.

This checklist is a documentation-quality test, not a pass threshold or operational authorization.

## 17. Limitations and preconditions for use
This protocol does not replace professional auditing standards, jurisdictional law, data-protection requirements or specialist judgment. Sampling limits generalization; past evidence does not guarantee future performance; observation may change behaviour; and incomplete data may distort conclusions.

Before organizational use, permitted scope, valid criteria, evidence access, tester/reviewer competence, confidentiality, record retention and decision authority must be established through separate instruments. This document creates none of those powers.

## 18. Status and references
- Status: design draft; non-normative; unapproved.
- No fixed sample size, deviation rate, threshold, confidence level, severity ranking or universal acceptance criterion is prescribed.
- No role, control owner, committee, approval authority or finding-closure power is created.
- WI-GOV-FRAMEWORK-003, WI-GOV-FRAMEWORK-004, WI-GOV-METHOD-001 and WI-GOV-AUTHORITY-MATRIX-001 remain unchanged.
- WisdomPact RC: **HOLD**.

References:
- `docs/governance/WI-GOV-FRAMEWORK-003-INTERNAL-CONTROLS-AUDIT-INDEPENDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.2.md`
- `docs/governance/WI-GOV-METHOD-001-RISK-ASSESSMENT-CRITERIA-en-v0.1.md`
- `docs/governance/WI-GOV-AUTHORITY-MATRIX-001-v0.1.md`
- `docs/audit/WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001-en-v0.1.md`
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
