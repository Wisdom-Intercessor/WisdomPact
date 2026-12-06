# Control Testing and Evidence Sufficiency Protocol
**Document ID:** WI-GOV-PROTOCOL-001 | **Version:** 0.1 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** Findings F-02 and F-05 in WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001 and finding R-03 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001

## 1. Purpose and position
This protocol provides a descriptive and reproducible method for assessing control design, verifying implementation, testing operating effectiveness and evaluating evidence sufficiency. Its purpose is to prevent a control from being described as effective merely because a document exists, a person makes a verbal assertion, a single execution is observed or incomplete evidence is available.

It supplements the Internal Controls Design Framework and the Risk Management and Assessment Framework. It does not, by itself, create a control, legal obligation, selected professional standard, approved audit programme or authorization for operational use.

## 2. Authority boundaries and safeguards
This protocol:
- appoints or creates no institution, committee, auditor, manager, control owner, reviewer or competent authority;
- creates no power to approve, accept risk, close findings, suspend activity, allocate resources or direct remediation;
- approves no audit standard, assurance level, materiality threshold, acceptable deviation rate or fixed sample size;
- does not replace jurisdictional law, professional standards or a valid audit mandate;
- does not treat a control as effective solely because it is well-designed, documented or asserted to have been performed.

Any organizational use requires separate valid instruments establishing the legal basis, engagement scope, personnel competence, authorized data access, information safeguards, professional standards and decision authority. Until then, outputs remain design analysis.

## 3. Terms and distinct testing layers
Three layers must be assessed and reported separately:

1. **Design adequacy:** Are the control objective, relevant risk/cause, control activity, frequency, responsibilities established by an authoritative instrument, expected evidence and exception response designed so that proper execution could support the intended objective?
2. **Implementation verification:** Is the described control actually established in the relevant environment and scope, supported by reliable evidence of deployment? A policy or procedure alone is not sufficient.
3. **Operating effectiveness:** During the period tested, was the control performed consistently as designed, at the required frequency, by an authorized role, with deviations appropriately addressed?

Record each layer independently. Passing one layer does not imply passing another. A control may be adequately designed but not yet implemented, or implemented but not operating reliably during the period tested.

## 4. Define scope and test criteria
Before any test, the test-planning record should state:
- test ID, protocol version, preparation date and status;
- control objective and related risk/scenario, with source references;
- control description, type (preventive/detective/corrective; manual/automated/hybrid) and process/system boundary;
- period under test, including start and end dates;
- expected criterion and its source: law, approved policy, contract, control design or other authoritative record;
- test population, sampling unit, extraction source and method for demonstrating population completeness;
- test method and rationale for its selection;
- access, data, confidentiality and other limitations that may affect the conclusion;
- roles and reviewers already established by an authoritative instrument, if any, without appointing or creating new roles.

If the criterion, period, population or control boundary cannot be established, record the limitation explicitly and do not state a conclusion beyond the available evidence.

## 5. Assess design adequacy
At minimum, consider:
- Is the control objective clear and linked to a defined risk or obligation?
- Is the cause or condition addressed and the point of intervention identified?
- Does the control activity define inputs, outputs, frequency and execution conditions?
- Are segregation of duties and relevant compensating controls addressed?
- Is expected execution evidence observable, dated and traceable?
- Are exceptions, control failures and response paths defined in an authoritative instrument?
- Does the control depend on another system, provider, dataset or control?
- Is the design vulnerable to human error, circumvention, inappropriate access or changed conditions?

Record a reasoned descriptive result: “design adequacy supported,” “design adequacy not supported,” or “indeterminate/insufficient evidence.” These are analytical conclusions, not operational approval or risk acceptance.

## 6. Verify implementation
Implementation verification determines whether the described control is actually established in the real environment within scope. Depending on the control, suitable methods may include direct observation, inspection of settings/configuration, review of procedure version and date, inspection of relevant training records, tracing one item end-to-end, and evidence-supported inquiry.

Inquiry or verbal assertion alone does not prove implementation. A policy stating that a control exists is insufficient without evidence of relevant deployment or execution. Record the observed scope, date, environment and any difference between documented design and observed state.

## 7. Test operating effectiveness
The test method must fit the control and the assertion being examined. Methods may include:
- **Inspection:** examining records, logs, approvals, reports, configurations or system traces;
- **Observation:** observing control performance at a specified time;
- **Inquiry:** asking relevant personnel, corroborated independently;
- **Reperformance:** independently executing a control step and comparing the result;
- **Technical/automated testing:** examining logic, settings, inputs/outputs, event logs and change controls under valid access and authorization;
- **Walkthrough/tracing:** following one item from initiation to final recording to understand the path; this is not a substitute for period-based sample testing.

For each method, document the objective, steps, evidence source, execution date, limitations and result. Reliance on a single method—particularly inquiry or brief observation—must be evaluated against bias and coverage limitations.

## 8. Population, period and sample selection
First define the complete population relevant to the test assertion. Select a sample only after considering:
- the nature and execution frequency of the control;
- the period claimed and changes during that period;
- the total number of items and ability to establish population completeness;
- risk arising from control failure and potential consequences;
- changes to systems, providers, procedures, personnel or access;
- prior test results and known exceptions;
- an applicable professional criterion or approved test programme, if one exists.

State the selection method: full-population examination, risk-based targeted selection, random selection, or statistical sampling under a valid design with documented assumptions. This protocol sets no fixed sample size, confidence level, deviation rate or statistical formula. Such parameters may be used only where supported by a valid professional basis and separately approved.

Targeted samples can help identify high-risk cases but do not, by themselves, support statistical projection to the full population. Random selection does not guarantee a valid conclusion without a complete population and an appropriate design. Record selection, substitution, exclusion, inaccessibility and out-of-scope items. Do not silently replace an inconvenient or inaccessible sample item.

## 9. Evidence sufficiency and reliability
Evidence is suitable to support a conclusion only after considering its relevance to the criterion, source reliability, authenticity, completeness, accuracy, timeliness, traceability and scope coverage.

For each item of evidence, record:
- identifier, type, source/system and authorized storage location;
- preparer or system producer, creation date and receipt date;
- period and control/sample supported;
- acquisition method and any transformation, filtering or extraction;
- authenticity, integrity and completeness checks, where possible;
- limitations, contradictions, dependencies or potential alteration;
- links to the finding, exception and conclusion it supports.

Evidence generated independently of the operating unit, traceable system records and records contemporaneous with control execution may provide stronger support; however, no evidence type is automatically reliable. Screenshots, exports and extracted reports must be assessed for source, period, filters, completeness and reproducibility.

Do not eliminate or average conflicting evidence. Record the conflicting sources, plausible explanations, effect on the conclusion and evidence needed to resolve the conflict. Absence of evidence is not evidence that the control operated.

## 10. Compensating controls and segregation of duties — response to F-02
Where full segregation of duties is impracticable, a compensating control should be described as a separately testable control. Its assessment should address:
- the risk or conflict it is intended to address;
- the actual separation between the primary activity performer and compensating reviewer;
- the reviewer's independence from the person/process performing the primary activity;
- the reviewer's access to complete, timely information without inappropriate filtering;
- review frequency in relation to the timing of the activity and opportunity for correction;
- exception-detection criteria and evidence of follow-up;
- traceable records of review, conclusion and follow-up;
- separate testing of the compensating control's design, implementation and operation.

The label “independent review” or a second signature does not, by itself, establish independence or effectiveness. If the reviewer relies on the same incomplete data, approval path or conflicted dependency, record the limitation. Any final acceptance criterion or reviewer appointment is outside this protocol and requires a valid authority instrument.

## 11. Record deviations, exceptions and deficiencies
Record every deviation from the expected criterion separately, even if later corrected:
- identifier and description of the observed fact;
- breached criterion/expectation and its source;
- date, period, sample and related control;
- supporting and contradictory evidence;
- stated cause and whether it was independently corroborated;
- actual or potential effect and possible scope;
- recurrence, pattern, similar exceptions and dependent controls;
- reported remediation and retest evidence, if any;
- limitations and unresolved status.

Distinguish documentation error, incomplete execution, late execution, missing review, unauthorized access, control circumvention, design deficiency and absence of evidence. Correction after the event does not erase a deviation during the test period; it is recorded separately as remediation.

This protocol establishes no formal severity scale, binding deficiency classification or materiality threshold. Severity assessment and acceptance of consequences must refer to another valid method and authority.

## 12. Evaluate deviations and limits on projection
Assess whether an exception is isolated, recurring, systemic, caused by a common factor or associated with a change during the period. Consider its effect on other items and dependent controls.

For a non-statistical sample, limit the conclusion to the sample and evidence observed; any projection to the full population must be cautious and must not claim statistical inference. If statistical sampling is used, document the design, assumptions, selection method, non-response rate, calculations and projection limitations, and have them assessed by a competent person under a valid framework.

No deviations in a limited sample do not prove that no deviations occurred in the full period or population. Missing evidence, scope limitations or lack of access must not be converted into an “effective” conclusion.

## 13. Test conclusion format
For each of the three layers—design, implementation and operation—record one of these descriptive outcomes:
- **Supported:** relevant and sufficient evidence within the stated scope and period supports the criterion;
- **Not supported:** evidence shows the criterion was not met within the tested scope/period;
- **Indeterminate:** insufficient, conflicting or scope-limited evidence prevents a defensible conclusion;
- **Not applicable:** documented reasoning shows the criterion or test does not apply to the control.

An overall conclusion must not conceal a weakness in one layer by relying on strength in another. Each conclusion should state scope, period, method, population/sample, key evidence, exceptions, limitations and rationale.

The phrase “operating effectiveness supported” may be used only for the specific control, tested scope and period, and where evidence is sufficient. It is not a future guarantee or authorization for operations.

## 14. Retesting and follow-up
Retesting must relate to a specific deficiency and claimed remediation, and examine new evidence generated after the correction. Where appropriate, retesting should cover the same risk, control point and post-remediation period; repeating the same old evidence is not a retest.

Preserve the initial test result and record retesting separately, linked to it. Formal finding closure, risk acceptance or approval of remediation may occur only through a competent authority under a valid procedure; this protocol designates no such authority.

## 15. Minimum test workpaper
Each test workpaper should include at least:
- test ID, control ID and version;
- control objective, related risk and source criterion;
- control type, process/system and test boundary;
- test layer: design, implementation or operation;
- period, population, sampling unit and population-completeness evidence;
- sample selection method and rationale;
- test method, steps and execution date;
- evidence list, identifiers and reliability assessment;
- items tested, exceptions and deviations;
- scope limitations, inaccessible items and conflicting evidence;
- result for each layer and rationale;
- retest and link to related finding;
- preparer/reviewer only if previously established by a valid instrument;
- version and change history.

## 16. Quality-control checklist
Before presenting a conclusion for analytical review, verify:
- criterion and source are identified;
- design, implementation and operation are distinguished;
- period and population match the test assertion;
- population completeness and sampling method are documented;
- test method actually examines the asserted control attribute;
- evidence has traceable origin, relevance, completeness and limitations;
- inquiry or self-report is not the sole basis for the conclusion;
- deviations, contrary evidence and projection limits are recorded;
- compensating controls are tested separately;
- conclusion does not exceed the evidence;
- no authority, appointment or operational decision is inferred from the result.

This checklist is a documentation-quality control, not a formal acceptance criterion or certification of effectiveness.

## 17. Limitations and preconditions for use
Without valid criteria, lawful access, reliable data, professional competence and a defined engagement, this protocol cannot be converted into a formal assurance test. Sampling methods and evidence requirements must be tailored to jurisdiction, control type, professional standards and engagement purpose. Automated controls, information security, privacy, financial systems and critical infrastructure may require independent specialist expertise.

No test of a live system, account, transaction, fund or operational control of Wisdom Intercessor has been performed under this document.

## 18. Status and references
- Status: design draft; non-normative; unapproved.
- No professional standard, sample threshold, confidence level, deviation threshold or formal acceptance criterion is established.
- No control, role, owner, auditor, committee or decision authority is created or appointed.
- The Internal Controls Framework, Risk Management Framework, Charter and Authority Matrix remain unchanged.
- WisdomPact RC: **HOLD**.

References:
- `docs/audit/WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001-en-v0.1.md`
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-003-INTERNAL-CONTROLS-AUDIT-INDEPENDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-001-RISK-ASSESSMENT-CRITERIA-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-002-DEPENDENCY-CUMULATIVE-CASCADING-RISK-en-v0.1.md`
- `docs/governance/WI-GOV-AUTHORITY-MATRIX-001-v0.1.md`
