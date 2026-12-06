# Technology, Security and Data Control Assessment Method
**Document ID:** WI-GOV-METHOD-006 | **Version:** 0.1 | **Date:** 2026-12-06  
**Status:** Design draft; non-normative; unapproved  
**Audit response:** Finding R-07 in WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001

## 1. Purpose and position
This method provides a documented model for identifying systems and information assets, mapping data flows, reviewing access, data lifecycle, security and privacy controls, supplier dependencies, and service resilience. It translates the high-level technology and data principles in the risk framework into reviewable questions, records, and evidence.

It complements WI-GOV-FRAMEWORK-004, WI-GOV-PROTOCOL-003, and WI-GOV-METHOD-004. Technology assessment, privacy assessment, control testing, and independent audit are distinct activities; a result from one must not be extended to another without separate reasoning and evidence.

## 2. Scope and boundaries
The design scope includes:
- identifying systems, services, data stores, interfaces, integrations, and information assets;
- mapping data from source through use, storage, sharing, archiving, and deletion;
- reviewing identity, authentication, authorization, and privileged access;
- reviewing retention, deletion, backups, and retention limitations;
- mapping security controls and evidence of design, implementation, and operation;
- security and privacy incidents and linkage to incident-classification methods;
- supplier risk, outsourced services, and supply-chain dependencies;
- service continuity, backup, and recovery.

This method is not, by itself, a live technical assessment, penetration test, vulnerability scan, configuration audit, legal review, formal privacy impact assessment, or security approval of any system. Audit finding R-07 expressly states that no live system was examined.

## 3. Authority and safeguards
This document:
- creates or activates no system, account, repository, data-collection channel, or processing activity;
- authorizes no access, collection, viewing, transfer, modification, or deletion of data;
- appoints no system owner, security officer, data-protection officer, response team, or decision authority;
- approves no classification level, retention period, recovery-time objective, security threshold, or risk-acceptance criterion;
- does not replace jurisdictional law, contracts, professional standards, or specialist security and privacy advice.

Any real assessment requires a written mandate and scope, competent authority, least-privilege controlled access, a lawful processing basis, confidentiality safeguards, appropriate expertise, and separate approval of methods and criteria. Until these preconditions are met, the no-start principle remains in force.

## 4. Assessment lifecycle

### 4.1. Context and system boundary
For each assessment, record its objective, supported service or process, organizational and technical boundaries, environments, stakeholders, jurisdiction, time horizon, external dependencies, and exclusions. Distinguish development, test, production, backup, and third-party environments; verify the existence of each environment with evidence.

### 4.2. System and information-asset inventory
The design inventory may include applications, services, databases, files and document repositories, APIs, interfaces, devices, identity providers, service accounts, analytics tools, backups, logs, cloud services, and manual processes.

Record, to the extent authorized:
- identifier, name, version, and verification status;
- purpose and supported service;
- contractual/technical ownership, if evidenced, and its source instrument;
- environment, hosting location, and jurisdiction, if known;
- related data, services, interfaces, and suppliers;
- descriptive criticality and its rationale, without an approved score or threshold;
- lifecycle, support status, and exit plan, if documented;
- unknowns, assumptions, evidence date, and source.

If inventory completeness or the system boundary cannot be established, record it as “unknown/incomplete”; absence of a record does not prove absence of an asset.

### 4.3. Data and processing-flow mapping
Map each data flow from source to destination and intermediate points. Suggested minimum fields:
- flow identifier and map version;
- data category and related group of people, at a high level and without actual records;
- source, collection method, and stated purpose;
- legal basis or consent, marked “unverified” if no evidence exists;
- receiving systems, processors, stores, and backups;
- internal access, external recipients, and subprocessors;
- processing/storage location and cross-border transfer, if known;
- retention period or trigger and deletion/anonymization method;
- existing controls, evidence, and mapping limitations.

Where applicable, include automated, manual, scheduled, exported, reported, telemetry, logging, and backup flows. Do not place real personal data, direct identifiers, secrets, keys, or unnecessary confidential content in public documentation or audit records.

### 4.4. Classification, minimization, and processing purpose
For each data category, assess:
- whether the data is necessary for a specified purpose or can be removed/reduced;
- whether purpose, legal basis, consent, and notice are evidenced;
- whether sensitive, child-related, financial, credential, location, or re-identifiable data is involved;
- whether an approved classification scheme and access rules exist;
- whether secondary use, automated analysis, sharing, or a new transfer is compatible with the original purpose;
- whether privacy/rights impact assessment or specialist review is needed.

This method creates no new classification levels. If no approved scheme exists, record it as “not established” and separate any design proposal from formal approval.

### 4.5. Identity and access control
Based on authorized evidence, assess:
- account creation, change, review, and revocation lifecycle;
- authentication and protection of sensitive accounts;
- least privilege and authorization proportional to duties;
- privileged, emergency, temporary, and non-human accounts;
- segregation of duties and prevention of self-review;
- periodic access review and rationale for exceptions;
- logging and review of access events, consistent with law and privacy.

Do not store passwords, tokens, keys, recovery codes, or exploitable details in records. This method does not create, change, or revoke accounts.

### 4.6. Data lifecycle, retention, and deletion
For each data category, record purpose, retention trigger, approved period and approval source, archiving, legal restrictions, deletion holds, deletion or anonymization method, and treatment of backups. If the period or its basis is not established, report the gap explicitly; do not invent a default or uniform period for all data.

Deletion evidence must account for architecture and backup limitations. Removal from the primary environment alone does not prove removal from backups, exports, caches, reports, or supplier systems.

### 4.7. Security-control mapping
Review the following only as assessment topics, not as claims that controls exist or are effective:
- configuration and change management;
- patching and vulnerability management;
- data protection in transit and at rest and key management;
- event logging, monitoring, and log integrity;
- endpoint and network protection;
- secure software development and deployment;
- secrets and credential management;
- environment separation and interface controls;
- asset management, physical access, and secure equipment disposal.

For each control, record objective, related risk, scope, preventive/detective/corrective type, design status, implementation evidence, test period and environment, exceptions, dependencies, and an evidence-limited conclusion. Do not publish sensitive technical details in a public repository or report.

### 4.8. Security and privacy incidents
Align preliminary classification of incidents, near misses, possible disclosure, unauthorized access, disruption, and supplier incidents with WI-GOV-METHOD-004. The incident record should capture minimum data, relevant times, affected system/data, verification status, evidence provenance, scope limitations, and an authorized referral route.

This method creates no statutory breach-notification deadline, severity threshold, reporting channel, response team, or notification authority. Actual obligations depend on jurisdiction, contract, and approved procedures.

### 4.9. Suppliers and supply chain
For external services and dependencies, where authorized evidence is available, review:
- service, supplier role, and data/assets exposed to access;
- processing locations, subprocessors, and notified changes;
- contractual basis, confidentiality, security, privacy, and incident reporting;
- assurance evidence and its scope/validity date;
- dependency, concentration, data portability, and exit capability;
- service continuity, support, contract termination, and data return/deletion.

A supplier certificate or report does not prove effective control without reviewing scope, date, exceptions, and relevance to the service used. This method approves no supplier or contract.

### 4.10. Service continuity, backup, and recovery
For dependent services, record technical, human, and supplier dependencies; disruption scenarios; backup capability; backup protection and separation; recovery testing; data integrity; and dependencies for restoration.

Recovery Time and Recovery Point Objectives (RTO/RPO) may be set only after service-impact analysis, dependency review, and approval by a competent authority; this method sets no default value or time commitment. The existence of a backup, without recovery testing and integrity checks, does not prove recoverability.

### 4.11. Risk assessment and control testing
Link each finding to a cause-event-consequence scenario in the risk register. Record inherent risk, existing controls, evidence quality, implementation status, operating effectiveness, and residual risk separately.

Design, implementation, and operating tests may be performed only within an authorized scope and under WI-GOV-PROTOCOL-003. Do not generalize a control test result to an entire system or supplier. An untested control must not be described as “effective,” nor residual risk as “acceptable.”

### 4.12. Privacy and individual-rights impact screening
Screen the need for specialist assessment based on data type, scale, sensitivity, vulnerable groups, monitoring, automated decision-making, cross-border transfers, re-identification, and legal consequences. This screening does not replace a formal impact assessment or legal opinion. Purpose, legal basis, proportionality, transparency, access/correction/objection rights, and remedies must be assessed under the relevant jurisdiction.

## 5. Minimum record templates

### 5.1. System/asset record
| Field | Value |
|---|---|
| Identifier, name, version, and status | |
| Purpose and supported service | |
| Environment and system boundary | |
| Related data and assets | |
| Location/jurisdiction and hosting | |
| Interfaces and dependencies | |
| Ownership/evidence instrument | or “unknown” |
| Lifecycle and support status | |
| Evidence, assumptions, and unknowns | |

### 5.2. Data-flow record
| Field | Value |
|---|---|
| Flow identifier and version | |
| Source and purpose | |
| Data category and group of people | |
| Processing basis and verification status | |
| Intermediate systems and destination | |
| Recipients/subprocessors | |
| Processing location and transfers | |
| Retention, deletion, and backups | |
| Controls and evidence | |
| Limitations and unknowns | |

### 5.3. Control record
| Field | Value |
|---|---|
| Control identifier and related risk | |
| Objective and description | |
| System/environment and scope | |
| Design status | |
| Implementation evidence | |
| Test method/period and authorization | |
| Exception and compensating control | |
| Result and confidence limitation | |
| Evidence source and version | |

### 5.4. Supplier and recovery record
| Field | Value |
|---|---|
| Service and supplier | |
| Data/assets and access | |
| Contract and related obligations | |
| Subprocessors and processing location | |
| Dependency and exit option | |
| Disruption scenario and service impact | |
| Backup/recovery evidence | |
| Test, exception, and unknowns | |

## 6. Evidence, confidentiality, and traceability
For each assertion, record evidence identifier, source, date, version, environment, authorized collection method, preparer, limitations, and test result. Do not conceal contradictory evidence, missing coverage, sampling limitations, or inaccessible areas.

Apply data minimization: metadata, sanitized samples, or test results are generally preferable to copies of real personal data for demonstrating a control. Evidence access and retention remain subject to authorization and approved policy. Public reports should omit or appropriately summarize exploitable details, personal data, trade secrets, and sensitive security information.

## 7. Assessment quality review
Before presenting a conclusion, verify that:
- scope, environment, date, and system boundary are clear;
- asset inventory and data flows have a source and completeness status;
- data category, purpose, processing basis, and retention are distinguished;
- privileged and non-human accounts and exceptions are reviewed or recorded as unknown;
- designed controls are distinguished from implemented and tested controls;
- supplier and subprocessor dependencies are not concealed;
- tested recovery is distinguished from mere backup existence;
- individual rights, privacy, and vulnerable-group impacts are considered;
- findings link to related risks, incidents, and corrective actions;
- conclusions do not exceed evidence and uncertainty remains visible.

## 8. Preconditions before real use
Before organizational or operational use, the following must be separately established and approved:
1. jurisdiction, legal structure, and applicable requirements;
2. competent authority, delegation, and assessment mandate;
3. actual inventory of systems, data, flows, and suppliers;
4. approved policies for classification, access, retention, deletion, and data protection;
5. security and privacy criteria and their approval authority;
6. roles, independence, conflicts, and specialist competence;
7. testing method, evidence access, and conclusion criteria;
8. incident, breach-reporting, continuity, and recovery routes;
9. specialist legal, security, privacy, and contract review;
10. approval of the version and scope by a valid authority.

This list is not evidence that any gate has been satisfied.

## 9. Conclusion, limitations, and status
- This method is a design response to R-07, not a live-system security or privacy assessment.
- No actual system, data flow, control, or supplier is approved or tested by this document.
- No classification, retention period, RTO/RPO objective, threshold, acceptance criterion, or risk appetite is approved.
- No role, body, incident channel, access permission, or operational authority is created.
- No real data, credentials, or sensitive details should be added to a public repository to complete this template.
- The Charter, Authority Matrix, and reference instruments remain unchanged.
- WisdomPact RC remains **HOLD**.
- No live website, DNS, hosting, or public release is changed.

## 10. References
- `docs/audit/WI-AUDIT-RISK-MANAGEMENT-FRAMEWORK-001-en-v0.1.md`
- `docs/governance/WI-GOV-FRAMEWORK-004-RISK-MANAGEMENT-AND-ASSESSMENT-en-v0.1.md`
- `docs/governance/WI-GOV-PROTOCOL-003-CONTROL-TESTING-AND-EVIDENCE-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-004-INCIDENT-CLASSIFICATION-AND-REFERRAL-en-v0.1.md`
- `docs/governance/WI-GOV-METHOD-003-RISK-TREATMENT-ACTION-PLAN-en-v0.1.md`
- `docs/governance/WI-GOV-GLOSSARY-001-RISK-MANAGEMENT-en-v0.1.md`
- `docs/governance/WI-GOV-AUTHORITY-MATRIX-001-v0.1.md`
- `docs/audit/WI-AUDIT-INTERNAL-CONTROLS-FRAMEWORK-001-en-v0.1.md`
