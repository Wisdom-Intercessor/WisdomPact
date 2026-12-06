# Incident Classification, Minimum Data Recording, Evidence Preservation and Referral Method
**Document ID:** WI-GOV-METHOD-004 | **Version:** 0.1 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** R-05 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001; aligned with WI-GOV-PROTOCOL-002 and its audit

## 1. Purpose and position
This method provides a traceable model for preliminary classification of an input/incident, recording minimum necessary data, proportionate evidence preservation, and mapping referral to an existing route. It addresses R-05's ambiguity in distinguishing operational incidents, data breaches, suspected fraud, complaints, continuity crises and alleged misconduct. It does not establish an operational intake or investigation process.

It supplements WI-GOV-FRAMEWORK-004, WI-GOV-PROTOCOL-002, WI-GOV-PROTOCOL-003, WI-GOV-METHOD-002 and the controlled glossary. Preliminary classification is for routing and analysis only; it is not proof, complaint acceptance, a finding of misconduct, attribution of liability, a legal breach determination or authority to intervene.

## 2. Authority boundaries and no-start principle
This method:
- does not create or activate a reporting channel, intake system, hotline, mailbox, operational register, security operations center, response team, crisis committee or adjudicative body;
- grants no investigative, disciplinary, arbitral, mediation, judicial, binding referral or contact authority;
- sets no response deadline, escalation time, binding severity level, legal reporting threshold, evidentiary standard, notification obligation, definitive classification criterion or risk appetite;
- does not authorize access to, collection, recording, monitoring, copying, transfer, retention, processing or disclosure of personal/sensitive data or evidence except under a separately established lawful basis and valid permission;
- appoints no incident owner, response lead, evidence custodian or decision-maker.

Any actual intake, data access, preservation/technical imaging, investigation, notification, referral or protective measure requires a valid structure, documented competence and delegation, necessary legal/consent basis, data-protection policy, resources and approved security controls. Until those prerequisites exist, the no-start principle remains in force. Immediate danger to life or safety should be handled through existing authorized emergency and protective services in the relevant jurisdiction; this document is not a substitute.

## 3. Core terms and distinctions
- **Risk event:** realization or change in an uncertain state within a risk scenario; record it separately from cause and consequence.
- **Incident:** an occurrence that has happened and causes disruption, loss, breach of an obligation or a need for response.
- **Near miss:** a condition or occurrence revealing the possibility of an adverse outcome where the relevant outcome has not yet occurred.
- **Report/input:** information submitted about a condition, concern, incident, allegation or request; its accuracy has not yet been established.
- **Complaint:** a specific allegation about conduct, decision or omission within a validly accepted commitment, accompanied by a request for review; governed by the complaint protocol.
- **Data breach:** a security incident leading to, or credibly involving, destruction, loss, alteration, disclosure of, or unauthorized access to personal or protected data; legal determination is subject to applicable law and competent authorities.
- **Suspected fraud:** an indication or allegation of intentional deception, falsification, misuse or concealment for improper gain; this label is not a final finding or proven accusation.
- **Alleged misconduct/non-compliance:** an allegation of breach of law, contract, policy or valid commitment; the rule, scope of acceptance and competence must be separately established.
- **Continuity crisis:** a condition that disrupts, or places at serious risk, the continuity of a service or critical function.
- **Referral/escalation:** documented transfer of a matter to an existing route or competent authority for further consideration; it does not itself create permission, a decision or an official reporting channel.

One input may fall into several categories at once. Categories are not mutually exclusive and must not be collapsed into one label for convenience.

## 4. Unit of record and preliminary status
The unit of record is the “reported input/occurrence,” not a person, group or accused party. Until verified, use neutral terms such as “reported,” “alleged,” “possible” and “pending verification.” Initial recording:
- does not confirm accuracy;
- must not rewrite an allegation as an established fact;
- must not presume that a complainant, reporter, witness or named person is at fault or responsible;
- must preserve the distinction between direct observation, hearsay, interpretation, hypothesis and technical data.

Where several related occurrences exist, assign separate identifiers and record causal, sequential, dependency or temporal relationships as links. Co-occurrence or correlation alone does not prove causation.

## 5. Multi-axis classification
Record all relevant categories as multi-label classifications, with rationale:

| Axis | Descriptive categories | Guiding question |
|---|---|---|
| Operational nature | Service disruption, process error, control failure, outage/delay, near miss | Which function or process is affected? |
| Security and data | Unauthorized access, disclosure, loss, alteration, destruction, integrity/availability failure, suspected cyber event | Which data/system and protection state are involved? |
| Financial and fiduciary | Error or discrepancy, suspected misuse, suspected fraud, conflict of interest, asset loss | Which asset/transaction/record and what evidence are implicated? |
| Complaint and rights | Complaint, alleged discrimination, retaliation, denial of right to respond, safety/protection concern | Is there a specific allegation about an accepted commitment and a request for review? |
| Compliance and conduct | Alleged violation, contractual/policy non-compliance, conduct inconsistent with a commitment | What rule or commitment is cited, and is it applicable? |
| Continuity and crisis | Broad disruption, loss of recoverability, critical dependency, continuity crisis | Is an essential service/function at risk of interruption? |
| External and supply chain | Provider incident, third-party infrastructure, external dependency, cascading impact | Which external party or system is in the impact path? |
| Environmental and physical | Physical accident, pollution, environmental damage, premises/asset harm | What physical or environmental condition is evidenced? |
| Evidence status | Direct observation, third-party report, system data, document, indication, unknown | What is the source and limitation of current knowledge? |

This taxonomy is open-ended; add a descriptive category and rationale where needed. Do not assign severity rankings, scores, thresholds or legal conclusions without approved criteria. If urgency is noted, record the observable basis rather than an invented number or level.

## 6. Distinguishing inputs from review routes
Consistent with WI-GOV-PROTOCOL-002, keep these routes distinct:
1. **Feedback/public criticism:** no specific allegation of breach of an accepted commitment; existing dialogue or participation route.
2. **Charter/protocol amendment request:** proposed text or policy change; document-control and amendment route.
3. **Complaint:** specific allegation about conduct, decision or omission within a valid commitment; governed by the complaint protocol only after authorization, competence and readiness gates are met.
4. **Risk or incident report:** information about a threat, occurrence, near miss or disruption; an existing risk/incident route, if validly established.
5. **Urgent matter requiring specialist/legal services:** referral to existing authorized services or authorities in the relevant jurisdiction, subject to law and necessary consent/basis.

A matter may simultaneously be a complaint and an operational incident or possible data breach. Preserve links between records while applying each route's separate competence, confidentiality, evidence and right-to-respond safeguards. Classification must not be used to bypass the complaint protocol or reduce the right to respond.

Where a complaint concerns the founder, principal officer or the whole authority, internal review must not begin unless a pre-authorized independent fallback and valid competence route already exist; otherwise the internal stop condition in WI-GOV-PROTOCOL-002 applies. An urgent referral does not cure that competence gap.

## 7. Minimum data for recording
Record only data necessary and proportionate to the purpose. Where unknown, mark “unknown”; never fill gaps with assumptions.

| Field | Minimum descriptive content |
|---|---|
| Input identifier | Unique ID, record version and creation time |
| Occurrence time | Date/time or range, time zone if known, discovery time and report time; keep them distinct |
| Report source | Authorized channel/source, authorized recipient if any, direct/indirect/anonymous |
| Neutral description | What is reported, where/in which system or process, without unproven conclusions |
| Categories | Multi-axis labels, rationale and descriptive uncertainty |
| Related persons/entities | Only necessary identifiers; distinguish reporter, witness, respondent and affected person |
| Asset/data/service | Type and identifier of involved system, data, service, asset or process; avoid unnecessary sensitive content |
| Observed impact | Disruption, loss, disclosure, delay or alleged impact; distinguish observation from estimate |
| Scope and persistence | Known scope, current/stopped/unknown state and possible effects on others |
| Prior actions | Actions taken by an authorized body, time, basis and result; do not encourage self-directed intervention |
| Evidence | Evidence ID, type, provenance, time, authorized storage location, integrity and limitations |
| Dependencies | Related occurrences, provider, third-party system, risk or control |
| Referral | Proposed route, rationale, required competence/basis, decision status and handoff record |
| History | Changes, authorized record author, time and reason |

Do not place sensitive data such as health, identity, financial details, credentials, security data or exploitable details in a general description. Where needed, record only a reference to an authorized restricted repository. Anonymous or incomplete reports may limit verification and the right to respond; state the limitation rather than treating it as automatic rejection or proof.

## 8. Recording time and sequence
Distinguish four times:
- probable time of occurrence;
- time of discovery/awareness;
- time of report/intake;
- time of each action or status change.

If the exact time is unknown, record the estimated range and its basis. Preserve time zone, system clock source and possible clock differences in technical incidents. Do not infer event order merely from the order in which reports were received. Time corrections must be versioned, retaining the prior value, reason and new source.

## 9. Evidence preservation and chain of custody
Evidence preservation may be performed only by authorized persons and systems and within applicable law. This method does not provide technical imaging, sensitive-data collection or system-access instructions. Where authorized, the chain-of-custody design should record at least:
- unique evidence ID and link to the incident ID;
- evidence type, source and original location/system;
- authorized creating/receiving person or process and recording time;
- version, format, metadata and integrity information to the extent lawful and proportionate;
- every authorized transfer, access, copy, transformation, access restriction or deletion;
- purpose and basis of access, confidentiality level and authorized persons/roles;
- limitations, defects, time gaps, possible alteration/contamination and explanation;
- contradictory, incomplete, failed and counter-hypothesis evidence; do not preserve only material supporting one account;
- retention basis, approved period and any hold/release status.

Original evidence, working copies, summaries and analysis must be distinguished. An original must not be replaced by a note or interpretation. Any transformation or extraction must be traceable to the source and an authorized method/tool. Where a cryptographic hash is lawfully and competently recorded, treat it only as an integrity aid; a matching hash alone does not establish source authenticity, provenance, completeness or content accuracy. Unauthorized access, excessive collection or retention without a lawful basis is prohibited. If the chain of custody is incomplete, disclose the gap and assess its effect on reliability.

## 10. Confidentiality, access and protection of persons
Access and confidentiality levels must be determined under valid data classification and policy; this method creates no new access role or level. Design principles:
- data minimization and need-to-know access under valid permission;
- separation of identity data from analytical description where feasible and proportionate;
- logging of sensitive access, disclosure, transfer and changes;
- protection of reporters, witnesses, respondents and affected persons from unjustified disclosure;
- no promise of absolute confidentiality;
- fair notice and right to respond in complaint routes, subject to specific and proportionate restrictions;
- non-retaliation and independent screening of any retaliation allegation;
- anonymization and aggregation only after assessing re-identification risk.

Any protective measure must be proportionate, minimal, based on a specific risk, time-limited and reviewable; it must not be treated as prejudgment or punishment. Any restriction of rights or access requires a separate basis and valid competence.

## 11. Referral and escalation map
This map is a conceptual referral logic, not an active workflow. Any actual referral requires an existing route, authority and valid competence.

| Matter/type indicator | Reference route for consideration | Competence limitation |
|---|---|---|
| Operational disruption or near miss | Existing operations/risk-management process, if approved and active | This method creates no operations team or response owner |
| Possible data breach or security incident | Existing authorized security/privacy function; as applicable, relevant supervisory authority under law | Breach notification, statutory timing and technical response depend on law and actual structure |
| Suspected fraud or financial misuse | Financial/fiduciary control route and competent independent or legal authority, if one exists | “Suspected” is not an accusation or proof of fraud |
| Complaint about conduct/omission within a valid commitment | WI-GOV-PROTOCOL-002, only after authorization, independence and data-protection gates | This method does not accept complaints or establish a review body |
| Alleged legal/contractual violation | Qualified legal or supervisory adviser/authority in the relevant jurisdiction | Competence and referral basis must be separately verified |
| Service continuity crisis | Existing continuity/recovery plan, if actually approved and tested | This method creates no continuity plan or crisis command |
| Immediate danger to life/safety | Existing emergency and protective services in the relevant jurisdiction | Applicable law and specialist services take precedence; this method is not a substitute |
| Feedback or text amendment request | Existing dialogue or Charter document-control route | Must not be misclassified as a complaint |
| Physical/environmental incident | Existing competent technical, environmental, protective or legal service, where one exists | This method creates no authority or reporting route |

Before any referral, where possible and without creating dangerous delay, establish the matter, purpose, data required, competence basis, consent/legal basis, confidentiality and handoff responsibility. Transfer of sensitive data without authorization is prohibited. If the appropriate route or competence is unclear, record “referral pending/competence unclear”; do not fabricate a route or make an automatic transfer.

## 12. Escalation of serious matters
Indicators that may require prompt consideration by an existing specialist route include ongoing danger to persons, broad disruption of an essential service, active unauthorized access, likely exposure of protected data, credible threat to assets or evidence, or a cascading dependency with serious consequences. This list is illustrative and non-exhaustive; it sets no legal threshold or response time.

When recording such an indicator:
- distinguish observable facts, source, time and uncertainty from interpretation;
- check the existing specialist route and its competence;
- consider both delay-related risk and disclosure-related risk;
- transfer only necessary and authorized information;
- document the decision, inability to refer and rationale.

This section neither gives technical intervention instructions nor authorizes contact, disclosure, access restriction or emergency action.

## 13. Linking incidents, risks, complaints and controls
An incident may link to one or more risks, controls, audit findings, complaints, corrective actions or dependencies. Preserve identifiers and links so that:
- one occurrence is not duplicated across separate registers without linkage or double-counted;
- cause, event and consequence remain distinct;
- correlation is not confused with causation;
- evidence status and limitations remain traceable in each route;
- confidential complaint information is not unnecessarily copied into a general risk register.

Where information is shared, transfer only the identifier and minimum necessary data; access to the full case remains subject to separate authorization. Recording an incident in a risk register does not constitute complaint acceptance or a finding of misconduct.

## 14. Descriptive statuses and change control
Descriptive statuses may include “reported,” “awaiting classification,” “initially classified,” “further information needed,” “referral proposed,” “referral pending due to unclear competence,” “under review through an existing route,” “awaiting evidence,” “closed in source route with reference,” or “undetermined.” These labels create no workflow, SLA or decision authority.

Any change to category, description, scope, linkage, confidentiality or referral route must be recorded with time, reason, source and version. Do not delete the initial classification; record the final category and its basis separately. Reclassification must not erase history or disagreement.

## 15. Reporting, learning and review
Analytical reporting, only where authorized and supported by sufficient data, may describe aggregated patterns, recurring categories, dependencies, data gaps, observed time intervals and lessons learned. Public reporting must exclude personal, confidential, security-sensitive and re-identifiable details. Small counts or combinations of attributes may enable re-identification even after names are removed.

Do not create performance indicators, public rankings, time targets or effectiveness claims without separate definitions, methods and approval. Lessons learned may be referred to risk review, control design, WI-GOV-METHOD-003 action plans, training or Charter text; all changes remain subject to document control and valid competence.

## 16. Record quality review
Before relying analytically on a record, check that:
- occurrence, discovery, report and action times are distinct;
- the description is neutral and does not turn an allegation into fact;
- multi-axis classification and rationale for each label are recorded;
- complaint routes are distinct from feedback, Charter amendment and incidents;
- personal/sensitive data is minimized and access restricted;
- evidence identifiers, provenance and chain-of-custody limitations are clear;
- links to related risks, controls, findings and incidents are preserved;
- referral points to an existing authorized route;
- competence ambiguity, disagreement, missing data and uncertainty remain visible;
- change history and decision rationale are preserved.

## 17. Minimum incident record template
| Field | Value |
|---|---|
| Record ID/version | |
| Occurrence/discovery/report/action times | |
| Source and report type | |
| Neutral description and verification status | |
| Multi-axis categories and rationale | |
| Related persons/entities, minimum data only | |
| Affected system/data/service/asset | |
| Observed impact and unknown scope | |
| Evidence IDs and authorized storage reference | |
| Integrity/provenance/chain-of-custody limitations | |
| Related risks/controls/incidents | |
| Proposed referral route and competence basis | |
| Referral/decision/limitation status | |
| Confidentiality and access basis | |
| Change history and sources | |

## 18. Limitations and preconditions for use
Before any real use, the legal structure and jurisdiction, competent authority, delegation, actual operations/security/privacy/continuity routes, data-protection policy, access levels, retention and deletion periods, statutory breach-notification requirements, specialist resources, independence and conflict-of-interest fallback must be separately established and approved. Actual controls and systems require separate assessment and testing.

This method is not based on empirical incident data from Wisdom Intercessor or an assessment of live systems. It creates no actual channel, institution, team, authority or process.

## 19. Conclusion and status
- This document is a design response to R-05, not an operational incident, security, complaint or crisis procedure.
- Preliminary classification is not a substantive finding, proof of an allegation, determination of fraud/misconduct or declaration of a legal breach.
- Actual evidence preservation and transfer require authorization, legal basis and approved controls.
- No reporting channel, review body, deadline, threshold or new authority is created.
- WI-GOV-PROTOCOL-002 remains unchanged; this method only refers to it.
- WisdomPact RC remains **HOLD**; no Charter, Authority Matrix, live website, DNS or hosting changes are made.

## 20. References
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.1.md`
- `docs/governance/WI-GOV-PROTOCOL-002-COMPLAINT-ACCOUNTABILITY-REVIEW-REMEDY-en-v0.1.md`
- `docs/governance/WI-GOV-PROTOCOL-003-CONTROL-TESTING-AND-EVIDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-002-DEPENDENCY-CUMULATIVE-CASCADING-RISK-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-003-RISK-TREATMENT-ACTION-PLAN-en-v0.1.md`
- `docs/governance/WI-GOV-GLOSSARY-001-RISK-MANAGEMENT-en-v0.1.md`
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
- `docs/audit/WI-AUDIT-COMPLAINT-ACCOUNTABILITY-PROTOCOL-002-v0.1.md`
