# Incident Classification, Minimum Recording, Evidence Preservation and Referral Method
**Document ID:** WI-GOV-METHOD-004 | **Version:** 0.1 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** R-05 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001; related to F-07 in WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001 and WI-GOV-PROTOCOL-002

## 1. Purpose and position
This method provides a descriptive, traceable framework for identifying, recording, classifying, preserving evidence of, and referring incidents and near misses. It addresses R-05's ambiguity among operational incidents, data breaches, fraud, complaints, continuity crises and misconduct; defines minimum recording data; clarifies evidence-preservation principles; and coordinates with the Complaint Protocol.

It supplements WI-GOV-FRAMEWORK-004, WI-GOV-FRAMEWORK-003, WI-GOV-METHOD-001, WI-GOV-METHOD-002, WI-GOV-PROTOCOL-002 and WI-GOV-PROTOCOL-003. Incident recording, risk assessment, complaint handling, misconduct review and emergency response are distinct activities. They may be needed in parallel for the same underlying facts, with linked identifiers, but must not be collapsed into one another.

## 2. Authority boundaries and no-start principle
This method:
- does not create or activate a reporting channel, intake system, telephone number, emergency-response authority, investigative body, disciplinary body, committee or decision-maker;
- sets no legal reporting duty, deadline, severity threshold, definitive classification criterion or risk appetite;
- grants no permission to access, collect, record, monitor, disclose, transfer, retain or process personal/sensitive data;
- grants no judicial, investigative, disciplinary, remedial or risk-acceptance authority.

Actual use requires prior determination of jurisdiction, legal and contractual basis, authorized authorities and roles, approved channels and referral routes, data-protection policy, security controls, retention period and specialist review. Until then, this document remains a design template; no operational channel or case is active in the name of WisdomPact, and the no-start principle remains in force.

## 3. Concepts and distinctions
- **Incident:** an occurrence or condition that has affected, or may affect, an objective, service, asset, data, person or control.
- **Near miss:** a condition or sequence that exposed the possibility of a consequence, but the anticipated consequence has not occurred.
- **Operational incident:** disruption, error, process/service failure, asset damage or deviation from expected operations.
- **Information-security incident/data breach:** a suspected or confirmed event threatening or impairing confidentiality, integrity or availability of information or systems. A data breach is a subset involving unauthorized or unintended disclosure, access, alteration, loss or destruction of data.
- **Suspected fraud:** an indication or allegation of intentional deception, forgery, misuse or improper benefit; recording suspicion does not establish fraud.
- **Complaint:** a specific allegation about conduct, decision or omission within a validly accepted commitment, accompanied by a request for review; it is subject to WI-GOV-PROTOCOL-002 and its readiness gates.
- **Alleged misconduct:** an allegation of breach of law, policy, commitment or conduct criterion; a substantive determination belongs only to an authorized authority following a valid process.
- **Business/service continuity crisis:** disruption or threat materially affecting continuity or recoverability of a service; response is subject to a valid continuity/recovery plan and competent external authority.
- **Multi-label incident:** an incident fitting more than one category; categories are descriptive routing aids and are not necessarily mutually exclusive.

## 4. Classification principles
1. **Initial classification is not a final determination:** record the initial label based on available information and revise it when evidence changes.
2. **Multiple labels are permitted:** an incident may be operational, security-related, data-related, complaint-related or conduct-related at the same time.
3. **Separate fact, allegation and hypothesis:** record the source and verification status of each statement.
4. **Distinguish near misses from incidents with realized harm:** absence of realized consequences does not mean absence of significance or need for protective referral.
5. **Do not substitute category for severity:** this method creates no severity ranking or threshold; urgency and potential impact must be described by reference to valid criteria in the relevant domain.
6. **Make uncertainty visible:** do not conceal missing information, conflicting accounts or unknown provenance.
7. **Minimize data and prohibit retaliation:** process identities only as necessary and authorized; good-faith participation must not trigger retaliation.

## 5. Descriptive incident taxonomy
Consider all relevant categories for each input. A category alone is not a substantive finding, proof of misconduct or determination of liability.

| Category | Indicative signals | Potential subject route |
|---|---|---|
| Operational/process | Execution error, service disruption, process failure, delay or missing output | Incident recording and risk/control assessment |
| Technology/availability | System outage, infrastructure failure, unavailable service or failed recovery | Authorized technical and continuity route |
| Information security | Unauthorized access, malware, exposed credentials, tampering or suspected security disruption | Authorized security response and data-incident assessment |
| Privacy/data breach | Unauthorized disclosure, access, alteration, loss, deletion or transfer of personal/confidential data | Data-protection policy and competent legal/protection authority |
| Financial/suspected fraud | Unusual transaction, forgery, inconsistent records, asset misuse or alleged intentional deception | Financial controls and competent referral |
| Continuity/crisis | Broad disruption, loss of critical capacity, critical dependency or uncertain recovery | Valid continuity/recovery plan and specialist services |
| Conduct/alleged misconduct | Alleged harassment, retaliation, conflict of interest, commitment breach or role abuse | Competence screening and valid review route |
| Complaint/accountability | Specific allegation within a valid commitment and request for review | WI-GOV-PROTOCOL-002, only after its gates are met |
| Rights/person safety | Potential serious threat or harm to health, safety, rights or vulnerable groups | Existing authorized protective, legal or emergency services |
| Environmental/physical | Physical accident, pollution, environmental damage or asset harm | Competent technical, protective or legal route |
| Near miss | Exposed hazard without the anticipated final consequence | Recording and cause/control analysis, preserving uncertainty |
| Unknown/under assessment | Insufficient information to select a category | Minimum authorized clarification, without delaying necessary referral |

Select a primary category for indexing, but record secondary categories, links to other incidents and the reason for the primary selection. If classification is disputed, preserve differing views and the evidence supporting each.

## 6. Initial identification and routing logic
The following sequence is an analytical guide, not a mandatory workflow or permission to act:
1. Is there an indication of immediate danger to life, health, safety, fundamental rights or a critical service? If so, priority belongs to existing authorized emergency, protective or legal services; this method is not a substitute.
2. Is there a possible data breach, unauthorized access, information disclosure or security disruption? Apply security/data labels and consider an authorized specialist route.
3. Does the matter concern a transaction, asset, forgery or suspected intentional deception? Record a suspected financial/fraud label; avoid definitive accusation or unauthorized investigation.
4. Is there a specific allegation of breach of an accepted commitment and a request for review? Separately flag a potential complaint and refer only to the gates in WI-GOV-PROTOCOL-002.
5. Has a service disruption or process failure occurred? Record the operational/continuity category and its relationship to controls and risks.
6. If information is insufficient, record “unknown/under assessment.” Classification must not prevent referral of a potentially serious risk apparent from preliminary evidence.

One incident may require multiple parallel routes. Creating multiple cases or transferring data between routes is permitted only with authorization, necessity, minimization and transfer logging.

## 7. Minimum data for an incident record
Where an authorized channel and legal/valid basis exist, the initial record should contain only the following information to the extent necessary and proportionate. Missing data must be marked “unknown/not provided”; do not guess or auto-complete.

| Field | Minimum content |
|---|---|
| Record identity | Unique identifier, version and record-creation time |
| Time | Occurrence or approximate period, discovery time, report time and time zone; distinguish known and estimated times |
| Location/system | Relevant location, process, service, system or asset, to the extent necessary and authorized |
| Description | Neutral, factual account of what was observed/reported; separate quotation from interpretation |
| Source | Source type, intake method, direct/secondary status and reliability limitations |
| Persons/entities | Minimum necessary identifier or role; actual identity only where necessary and authorized |
| Classification | Primary and secondary categories, near miss/realized incident, and verification status |
| Impact/consequence | Observed and potential effects, scope, affected persons/services/data and unknowns |
| Descriptive urgency | Whether a current danger exists, rationale and valid referenced criterion; no invented threshold |
| Initial actions | Only actions actually taken by an authorized role, with time, basis and limitations |
| Evidence | Identifier, type, provenance, time, authorized storage location, integrity and limitations |
| Referral | Destination/route type, competence basis, consent or legal duty where applicable, time and transfer status |
| Data protection | Data category, processing basis, access/disclosure limits and need for de-identification |
| History | Amendments, reclassification, reasons, new sources and prior versions |
| Links | Related risk, control, complaint or incident identifiers, without merging independent records |

Avoid unnecessary sensitive information, exploitable security details, speculation about motive, or definitive labels such as “criminal” or “fraudster” in the initial record.

## 8. Evidence preservation and chain of custody
Evidence preservation must be lawful, proportionate, authorized and involve the least possible alteration. This method creates no authority to seize, search, secretly record, access accounts, extract data or retain information indefinitely.

Where valid authority and infrastructure exist:
- Preserve the original source in its original state where practicable; separate working copies from originals.
- Record a unique identifier, evidence type, source/system, authorized collector, date/time with time zone and acquisition method.
- For digital files, record available metadata, format, version, authorized location and cryptographic hash where feasible and within competence; a hash alone does not prove authenticity or content accuracy.
- Log each transfer, view, copy, conversion, redaction, access or modification with time, authorized person/role, reason and outcome.
- Keep originals separate from edited or de-identified copies; identify reversible and irreversible transformations.
- Preserve contradictory, failed, incomplete and counter-hypothesis evidence; do not select only evidence supporting one narrative.
- Restrict and log access on a need-to-know and valid-authorization basis; do not assume insecure channels or personal accounts are acceptable.
- Set retention, deletion holds, secure deletion and any legal-preservation obligation only under approved policy and applicable law.

If evidence is at risk of automatic deletion or immediate alteration, refer the matter to an authorized technical/legal authority. This method itself does not authorize suspending a system, changing settings or technical access.

## 9. Referral and subject-matter coordination map
The following map identifies conceptual destinations; no destination is created or activated by this document.

| Matter | Conceptual referral/coordination | Limitation |
|---|---|---|
| Operational incident/control | Operational route and WI-GOV-FRAMEWORK-003/004 | Approved roles and process only |
| Technology/security/data | Security or data-protection function separately and validly designated | No access or disclosure permission |
| Data breach/privacy | Data-protection role/competent legal authority under applicable law | Reporting duties and deadlines come from law, not this method |
| Immediate threat to persons | Existing competent emergency, protective or legal services | Do not delay for a form or internal review |
| Suspected fraud/financial misuse | Financial controls and competent legal/specialist authority | Suspicion is not proof; avoid unauthorized investigation |
| Service continuity crisis | Valid continuity/recovery plan and provider/competent specialist | Plan and authority must independently exist |
| Complaint | WI-GOV-PROTOCOL-002 after competence, independence, consent/valid basis and data-protection gates are met | No internal intake/review begins if any gate is absent |
| Alleged misconduct | Valid and independent review route, if one exists | No authority appointment or prejudgment |
| Audit/learning | Link to risk, control and audit-finding registers | Public reporting remains subject to classification and confidentiality |

For each referral, record the reason and category, destination and known competence, legal/consent basis where applicable, data transferred and necessity, time, authorized sender, acknowledgment if available, limitations and response status. Parallel referrals must avoid duplicate and excessive disclosure.

## 10. Special coordination with the Complaint Protocol
An incident and a complaint are not the same concept. An incident may exist without a complaint; a complaint may be raised without an operational incident being established. If an input appears to involve both:
1. Separate the incident record and complaint input by purpose and competence; cross-reference identifiers only as authorized.
2. Do not treat incident classification as a competence decision or a finding on the truth of a complaint.
3. Consider the complaint route only under WI-GOV-PROTOCOL-002 and after its readiness gates are met.
4. Preserve notice and right to respond, proportionate confidentiality, non-retaliation, conflict-of-interest safeguards and independence.
5. A complaint against the founder, principal officer or the entire authority must not be reviewed internally without a pre-authorized independent fallback; the protocol's internal stop condition remains in force.
6. Referral of an urgent risk or to a legal authority does not imply that internal complaint jurisdiction has been accepted.
7. Failure to substantiate a complaint or insufficient evidence does not, by itself, establish reporter bad faith.

## 11. Escalation and urgency without invented thresholds
This method sets no numeric threshold, color level, response deadline or severity ranking. Describe urgency in each record by reference to the current situation and a valid external/approved criterion in the relevant domain. Matters that may have serious consequences for life, health, safety, fundamental rights, sensitive data, assets or service continuity should be referred to existing authorized specialist/emergency routes without waiting for a complete record or final classification.

Any statutory notification duty, data-breach reporting deadline, evidence-preservation duty or cooperation with a public authority must be determined under applicable law. If jurisdiction or duty is unclear, refer that uncertainty promptly for competent legal review; this method creates no substitute deadline.

## 12. Confidentiality, access and non-retaliation
- Information is accessible only for a defined purpose and on a valid authorization and need-to-know basis.
- Absolute confidentiality is not promised; restrictions on disclosure, reasons, scope and basis must be recorded.
- Protect the identities of reporters, witnesses, complainants and affected persons to the extent authorized and necessary; anonymity may limit verification or the right to respond.
- Separate public, restricted, confidential and sensitive data; do not place personal data or exploitable technical details in a public register.
- Screen any allegation of retaliation as a separate matter impartially; failure to substantiate the initial report is not, by itself, evidence of bad faith.
- Log access, disclosure, transfer and secondary use and ensure consistency with the original purpose and basis.

## 13. Links to risk, control and action-plan registers
After initial recording, where authorized and supported by sufficient data:
- link causes, triggers, event, consequences and related controls to risk identifiers;
- record dependencies and cumulative/cascading effects under WI-GOV-METHOD-002;
- test control deficiencies or deviations under WI-GOV-PROTOCOL-003;
- where a corrective action or risk response is validly decided and authorized, trace it under WI-GOV-METHOD-003;
- keep incident, complaint, audit-finding and risk records independent, connecting them only through cross-references.

Closing an incident record does not prove cause remediation, control effectiveness, complaint closure or risk acceptance. Each outcome must be determined under the valid criteria and authority applicable to that domain.

## 14. Reporting and learning
Analytical reports may show trends, categories, near misses, recurrence, dependencies, control weaknesses and lessons learned; publication or aggregation is permitted only with authorization and re-identification-risk controls. Public reports must not disclose identities, sensitive data, exploitable security weaknesses or unsubstantiated allegations. Incomplete statistics must state their coverage and limitations; absence of reports does not mean absence of incidents.

## 15. Record and classification quality control
Before using a record for analysis or referral, verify that:
- incident, near miss, complaint and hypothesis are distinguished;
- multiple categories and the reason for the primary category are recorded;
- occurrence, discovery and reporting times are separate and the time zone is identified;
- unknown data have not been replaced with invented values;
- sources, provenance, limitations and contradictory evidence are preserved;
- personal/sensitive data are minimized and access is controlled;
- initial actions are recorded only if actually taken under valid authority;
- referral, destination, basis and transferred data are traceable;
- Complaint Protocol coordination does not merge areas of competence;
- classification and outcome changes are versioned and historical.

## 16. Minimum incident-record template
| Field | Value/description |
|---|---|
| Record identifier and version | |
| Occurrence/period, discovery and report time | |
| Time zone | |
| Location, process, service or system | |
| Factual description and source | |
| Primary and secondary categories | |
| Near miss or realized incident | |
| Observed and potential impact | |
| Current danger status and urgency basis | |
| Affected persons/data/assets, minimum necessary | |
| Authorized initial actions and time | |
| Evidence index and chain of custody | |
| Limitations, unknowns and conflicting accounts | |
| Referral, basis, destination and status | |
| Related risk/control/complaint identifiers | |
| Data category, access and disclosure limits | |
| Change history and rationale | |

## 17. Limitations and preconditions for use
This method is not a substitute for law, emergency response, business continuity plans, security incident response plans, data-protection policy, the Complaint Protocol or professional investigation/audit standards. Descriptive classification may change as information develops. Evidence authenticity and admissibility depend on applicable law, specialist methods and a valid chain of custody. Before operational use, roles, channels, competence, data policy, access, retention, deletion, statutory reporting and independence must be established and tested through separate instruments.

## 18. Conclusion and status
- This document is a design response to R-05; it remains non-normative and unapproved.
- It supports F-07 only in the descriptive framework for incident recording, data and referral; detailed technical controls still require separate design and testing.
- No reporting channel, review authority, investigative body, emergency route, role or new authority is created.
- No new statutory duty, deadline, severity threshold or acceptance criterion is set.
- No real data have been received, processed or transferred, and no operational action is authorized.
- The Charter, Authority Matrix and Complaint Protocol remain unchanged. WisdomPact RC remains **HOLD**.
- No live website, DNS, hosting or public release is changed.

## 19. References
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-003-INTERNAL-CONTROLS-AUDIT-INDEPENDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-AUTHORITY-MATRIX-001-v0.1.md`
- `docs/governance/WI-GOV-GLOSSARY-001-RISK-MANAGEMENT-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-001-RISK-ASSESSMENT-CRITERIA-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-002-DEPENDENCY-CUMULATIVE-CASCADING-RISK-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-003-RISK-TREATMENT-ACTION-PLAN-en-v0.1.md`
- `docs/governance/WI-GOV-PROTOCOL-002-COMPLAINT-ACCOUNTABILITY-REVIEW-REMEDY-en-v0.1.md`
- `docs/governance/WI-GOV-PROTOCOL-003-CONTROL-TESTING-AND-EVIDENCE-en-v0.1.md`
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
- `docs/audit/WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001-en-v0.1.md`
