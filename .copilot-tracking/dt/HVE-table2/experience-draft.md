---
title: Health Claims Studio Experience Draft
description: Evidence-labelled draft of the claims workflow, pain-point hypotheses, design constraints, and validation plan.
ms.date: 2026-11-30
ms.topic: concept
---

| Field | Value |
|---|---|
| Status | Draft for human review. No end-user research or usability validation has been completed. |
| Date | 2026-11-30 |
| Evidence type | Secondary only (strategy and planning documents) plus design inference. No observed evidence. |
| Sources | See Sources and precedence below. |
| Data boundary | Synthetic or public workshop material only. No customer, claims, policy, or clinical records are copied into this folder. |

## Purpose and evidence boundaries

This draft describes a proposed experience for Health Claims Studio as a supervision and exception-management workbench within the ThaiDoc AI Health Claims service. It reflects the latest project strategy and related Copilot-tracking artifacts. It does not claim that the proposed workflow, benefits, or system capabilities have been validated or implemented.

Evidence labels used below:

| Label | Meaning |
|---|---|
| Observed | User behavior directly witnessed, or a measured result. None exists yet. |
| Reported | Stated in project or workshop artifacts, not necessarily independently verified. |
| Assumed | A design hypothesis that needs validation with intended users. |
| Open question | Evidence or a decision is not available in the reviewed materials. Also written as Unknown in the tables below. |

## Sources and precedence

* [Project context](../../../workshop/table2/project-context.md), dated 2026-11-30, is the current strategic source for the product framing, operating model, scenarios, and six experience surfaces.
* [Health Claims Studio research](../../research/2026-11-30/health-claims-studio-research.md) confirms that the older canvases retain a four-screen framing and are not current authority over the revised project context.
* [User research notes](./user-research.md) and [journey notes](./journey-notes.md) were revised on 2026-11-30 to the six-surface framing and trace each statement to the project context. The [workshop lean canvas](../../research/workshop-input/leancanvas.md) keeps the older four-screen framing and numeric proposals, so it does not override the newer six-surface source.
* The [cashless inpatient journey map](../../ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md) contains a separate, provisional exploration of Microsoft 365, Teams, and Outlook concepts and proposed research.
* The session-context file, `.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md`, is present. It had been staged for deletion and was restored from the committed version. After line-ending normalization its hash matches the fingerprint the research report records. It is a product-intent record, not independent evidence.

## Observed

None. No interviews, contextual observation, usability tests, or operational analytics exist for this scenario. Nothing in this draft is observed user behavior.

## Reported context

* The intended customer is a private health insurer in Thailand. Claims assessors and medical specialists are identified as central operational users, with operations, policy, hospital billing, risk, compliance, audit, and customer-service roles also in scope.
* The requester previously selected claims assessors as the primary intended user for this draft. This is a scope clarification, not evidence from an assessor interview.
* Cashless inpatient discharge is the initial workflow. The five-day workshop demonstration is intended to use synthetic appendicitis/appendectomy claims and synthetic invoice, discharge-summary, and policy documents.
* The demonstration defines four prospective cases: routine qualifying claim, billing discrepancy, policy exception, and clinical evidence gap. Approval is simulated; this is not production authorization.
* The latest strategy names six experience surfaces: Claims Queue, Claims Intake, Assessment Workbench, Exception Workbench, Claims Assessment Report, and Operations Dashboard. The exact subset included in the representative demonstration remains unresolved.
* The stated objective is net operating-cost reduction, accounting for service, infrastructure, integration, and governance costs. No insurer baseline or realized savings are provided.
* The reviewed tracking material reports no interviews, contextual observations, usability tests, or operational analytics. Current user workflow, pain severity, accessibility needs, and Microsoft 365 usage remain unknown.

## Primary user and core job

The design track asks the team to select one primary user and one core job. Neither is validated. This draft proposes them as assumptions for review.

| Item | Proposal | Label | Basis | Validation |
|---|---|---|---|---|
| Primary user | Claims assessor handling cashless inpatient discharge claims | Assumed | The requester selected assessors as primary. This is a scope choice, not assessor evidence. Project context names assessors first among operational stakeholders. | Contextual interviews with assessors (Q1, Q2) |
| Core job | Decide, with the evidence in front of them, whether a claim that needs a person can be accepted, corrected, or routed | Assumed | Project context assigns exceptions and adverse or complex decisions to humans and requires evidence-linked findings. | Task walkthrough on a synthetic claim (Q4, Q5) |
| Secondary users | Medical specialist (routed clinical exceptions); claims operations manager (supervision) | Assumed | Project context lists both and assigns clinical determinations and supervision to them. | Interviews (Q4, Q11, Q12) |

## Proposed user path

The sequence below is a target-state hypothesis mapped to the six current surfaces. The actual insurer process, handoffs, channels, and demonstration coverage need confirmation.

| Stage | Surface and proposed user activity | System response and recovery path | Evidence status |
|---|---|---|---|
| 1. See work | **Claims Queue:** An assessor reviews claim status, priority, processing stage, exceptions, and assigned reviewer. | Show what needs attention and why. The source of priority, queue ownership, and service-level timing are not yet defined. | Surface is reported; interaction and queue rules are assumed. |
| 2. Register claim | **Claims Intake:** A claim package is submitted or reviewed with its invoice, discharge summary, and policy documents. | Identify document completeness and extraction issues. Allow a person to correct or supplement data; actual submission channels and integrations are unknown. | Document types are reported for the synthetic demo; the interaction is assumed. |
| 3. Assess evidence | **Assessment Workbench:** The assessor reviews structured charges, coverage, clinical evidence, cost findings, calculated benefits, and explanations. | Present source-linked findings and deterministic calculations. Make missing or conflicting evidence visible instead of silently filling gaps. | Displayed information is reported; sequence and usability are assumed. |
| 4. Resolve or route | **Exception Workbench:** The assessor or specialist handles a billing discrepancy, unresolved policy issue, or clinical evidence gap. | Explain the reason for escalation, provide the supporting evidence, and support clarification or specialist review. Do not independently reject a claim for an evidence gap. | Scenario behaviors are reported as demonstration intent; operational handoffs are unknown. |
| 5. Review outcome | **Claims Assessment Report:** A reviewer checks assessed charges, eligible amounts, decision status, source evidence, rule versions, and review history. | Preserve an auditable record. For the demo, approval remains simulated; real decision authority is not established. | Report fields are reported; review and sign-off steps are assumed. |
| 6. Supervise service | **Operations Dashboard:** An operations lead reviews volume, processing performance, straight-through processing, human involvement, exceptions, and estimated cost impact. | Distinguish estimates from measured results and expose the period, denominator, and data source. | Measures are reported; thresholds, definitions, and user actions are unknown. |

The dashboard is a supervisory view across claims, not necessarily the final step in an individual claim journey.

The current (as-is) journey is not mapped. No source describes how reviewers handle these claims today, so the path above is a target-state hypothesis only. [Journey notes](./journey-notes.md) record the stage detail, questions to test, and validation priorities.

## Surface wireframes

Lo-fi sketches for all six surfaces are in `wireframes/`. Each image carries an on-image strip stating that it is a sketch, its evidence label (Assumed), date, review status, basis IDs, and the synthetic-data limit. Each callout names its basis and any open question. The tables in this file and the callouts in each image are the record. The images are a projection and do not supersede them.

| Surface | File | Purpose (Assumed) | Basis | Open questions |
|---|---|---|---|---|
| Claims Queue | [claims-queue-wireframe.svg](./wireframes/claims-queue-wireframe.svg) | Triage by status and reason; show held and error states | R6, R8, R10, T2, T4 | Q6, Q9 |
| Claims Intake | [claims-intake-wireframe.svg](./wireframes/claims-intake-wireframe.svg) | Check documents and extracted values; block start when evidence is missing | R6, R7, R11, T1, T7 | Q6, Q7, Q13 |
| Assessment Workbench | [assessment-workbench-wireframe.svg](./wireframes/assessment-workbench-wireframe.svg) | Review charges, coverage, clinical evidence, cost findings, and benefits with source and rule version | R5, R6, R8, T1, T7 | Q4, Q5 |
| Exception Workbench | [exception-workbench-wireframe.svg](./wireframes/exception-workbench-wireframe.svg) | Present reason, decision needed, and evidence for human review; record a human decision | R6, R8, R12, T3, T5 | Q5, Q12 |
| Claims Assessment Report | [assessment-report-wireframe.svg](./wireframes/assessment-report-wireframe.svg) | State simulated decision status; show charges, calculation, rule versions, and review history | R5, R8, R10, T4 | Q4, Q5, Q7 |
| Operations Dashboard | [operations-dashboard-wireframe.svg](./wireframes/operations-dashboard-wireframe.svg) | Show volume and performance; separate estimated from measured impact | R9, T6 | Q11, Q14 |

Which surfaces the representative demo includes is unresolved (Q10). All six are sketched so the team can decide with a picture in front of them. Sketching a surface does not place it in scope.

The wireframes use placeholders for every value, priority, assignee, and due time. They contain no numeric performance target. Earlier four-screen sketches and their numeric callouts were replaced on 2026-11-30.

## Anticipated pain points and benefit hypotheses

These are product-strategy signals and design hypotheses, not observed user pain or proven benefits.

| Potential friction | Evidence basis | Experience opportunity to test |
|---|---|---|
| Document-heavy intake and reconciliation may require effort across invoices, discharge summaries, and policy documents. | Reported workflow scope; actual effort and frequency are unknown. | Test whether completeness checks, structured extraction, and source-linked corrections reduce rework without hiding source evidence. |
| Coverage, billing, clinical evidence, and authority checks span different decision types. | Reported process catalogue; current tools and handoffs are unknown. | Test whether one assessment view can make evidence, deterministic calculations, and human responsibilities clear. |
| Billing discrepancies, policy exceptions, and clinical evidence gaps may require different reviewers. | Reported demonstration scenarios; real escalation patterns are unknown. | Test whether reason-coded exception routing and complete review packages reduce repeated clarification. |
| Operational cost and service performance need case-mix-aware measurement. | Reported business objective; no baseline, metric definitions, or verified results are available. | Test dashboard comprehension and agree on denominators, cost boundaries, and how estimates become verified outcomes. |

### Conditional Microsoft 365 concepts

No reviewed evidence confirms that intended users use Outlook or Teams for claim work, have Microsoft 365 Copilot enabled, or can expose claims data to those services. Treat these as optional hypotheses, not requirements or established benefits. Keep the claims workbench as the decision record unless research and governance authorize another pattern.

* **Outlook:** If assessors currently receive claim documents or clarification requests by email, test a workbench-linked summary or a human-reviewed reply draft that retains source references. Potential benefit to validate: less repeated context gathering or follow-up preparation.
* **Teams:** If assessors coordinate exceptions or specialist reviews in Teams, test a structured handoff that links to the workbench record and identifies the reviewer action. Potential benefit to validate: fewer incomplete handoffs or repeated explanations.
* **Microsoft 365 Copilot:** If claim evidence is already distributed across permitted Microsoft 365 content, test whether an approved, permission-aware summary helps a reviewer find relevant context without duplicating or obscuring the system of record. Potential benefit to validate: reduced context switching while preserving traceability.

These concepts depend on verified workflows, tenant configuration, licensing, data permissions, records obligations, and security/privacy review. The separate [journey map](../../ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md) records a fuller hypothesis and research outline.

## Design and governance constraints

* Use synthetic or appropriately approved materials for workshop research and demonstrations. No production claim data access is established.
* The current strategy is Thai-first and calls for Thai/English document understanding. Validate terminology, date handling, translation, and user language preferences; do not imply that performance is proven.
* AI may understand documents, retrieve knowledge, investigate evidence, identify inconsistencies, prepare findings, and recommend routing. Financial calculations, benefit rules, authority checks, mandatory evidence checks, and final approval eligibility belong to deterministic controls.
* Humans retain complex clinical determinations, adverse decisions, unresolved policy interpretation, exceptions outside delegated authority, governance, disputes, and appeals. Generative AI must not create decision authority.
* Missing, conflicting, or insufficient evidence must block autonomous approval and trigger an appropriate escalation. This does not authorize automatic denial.
* The workshop establishes no live claim approval, denial, payment execution, or medical decision authority. Settlement support is future scope; actual payment execution is outside confirmed scope.
* The revised six-surface strategy supersedes the older four-screen framing, but the exact representative MVP surface coverage remains open. Do not expand the five-day demonstration into a claim of production completeness.
* Do not carry forward older numeric targets as approved requirements. The current source provides no validated baseline, target values, or measured savings; estimated impact must be labelled separately from results.
* Outlook, Teams, and Microsoft 365 Copilot integration are not confirmed. Any concept must preserve source attribution, human review, permission boundaries, and the claims workbench as the decision record unless governance approves otherwise.
* Accessibility needs have not been researched. Design for keyboard access and visible focus, labelled inputs, announced errors and status changes, logical headings, at least 4.5:1 text contrast, status cues that do not rely on color alone, 200% zoom, and touch targets of at least 24x24 px; validate with participants who use assistive technology.

## Research to validate the experience

### Participants to involve

Recruit people who perform or govern the work, subject to access and consent:

* Claims assessors who handle cashless inpatient claims
* Medical specialists who review complex cases or evidence gaps
* Claims operations or service managers responsible for queues, exceptions, and performance
* Policy or benefit-rule owners and delegated decision authorities
* Hospital billing or clarification contacts, if they participate in the actual workflow
* Microsoft 365 administrators and privacy, security, records, or compliance representatives before testing any Microsoft 365 concept
* Participants with relevant accessibility needs, if available and voluntarily identified

These are proposed participant roles, not confirmed research access or named commitments.

### Questions to investigate

* What are the actual steps, systems, documents, handoffs, and exceptions in the current workflow? Which steps are manual, duplicated, or most difficult?
* How do assessors verify policy coverage, contracted tariffs, clinical evidence, and approval authority? What evidence must they see before acting?
* Who owns each exception, clarification, adverse decision, and final approval? What happens when evidence is missing or conflicting?
* Which information is needed in the queue, assessment, report, and supervisory view? How do users correct extraction or calculation errors?
* What does a complete, trustworthy specialist handoff contain? How are decisions and changes recorded today?
* Do users currently use Outlook or Teams for these tasks? If so, for which steps, what gets copied between tools, and what should remain in the claims system of record?
* What M365 Copilot capabilities, licenses, tenant settings, data permissions, retention rules, and security controls are actually available for this workflow?
* What language, device, keyboard, screen-reader, contrast, or other accessibility needs should the experience support?
* Which outcome measures are meaningful and auditable, and what baseline, denominator, case-mix adjustment, and error severity should be used?

### Methods and evidence of success

1. Conduct contextual interviews and workflow walkthroughs with assessors and specialists. Observe a representative current-state process where permitted; label reported recollection separately from observed behavior.
2. Map actual handoffs and exceptions with operations, policy, hospital billing, and decision-authority roles. Reconcile the findings against the six proposed surfaces and explicitly decide which are in the demonstration.
3. Test a low-fidelity prototype using the four synthetic scenarios. Observe task completion, missed or misunderstood evidence, correction behavior, exception routing, handoff completeness, and whether users can distinguish a simulated result from a real decision.
4. Only if current Outlook/Teams usage and governance permit, compare a workbench-only flow with optional linked email, Teams handoff, or Copilot summary concepts. Check permission boundaries, source traceability, duplication, and recovery from inaccurate suggestions.
5. Establish success criteria with the participating insurer before evaluation. Evidence should include observed task outcomes, time and rework measures with agreed definitions, error severity, user comprehension, accessibility findings, and independent review of safety and authority controls. Do not invent numerical thresholds before baseline and stakeholder agreement.

Research can validate usability of synthetic scenarios and workflow fit; it cannot by itself establish production safety, regulatory compliance, delegated authority, or realized cost savings.

### Ideation workshop plan

Plan a Microsoft AI Discovery Cards workshop (<https://aka.ms/AIDiscoveryCards>) with end users and stakeholders to explore AI capabilities. Run it only after problem framing is validated with participants, because the cards are an ideation aid and not evidence that a capability is feasible, accurate, or safe. Use the official facilitation guide for card content. Map the human-in-the-loop decision points and assumptions for each concept before technical planning. Status: planned, not scheduled. Participants are unassigned (Q1).

## Publishing and agent experience

Not assessed. This draft makes no claim about packaging, discoverability, or review requirements for Microsoft Marketplace or the Microsoft 365 Copilot Agent Store. Those facts change often and need verification from current sources and account-specific checks, which the Marketplace and Agent Store coaches perform.

* Whether a companion agent experience serves these users is unestablished. The conditional Microsoft 365 concepts above stay hypotheses until discovery (Q16) and governance review support them.
* The provisional concepts and a research outline are in the [journey map](../../ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md).
* Success criteria for any companion experience follow the agreed measures in that outline. No threshold exists.

## Accessibility and responsible AI status

Neither the Accessibility Planner and Reviewer nor the RAI Planner and Reviewer has run on this draft or the wireframes. Search of `.copilot-tracking/` found no accessibility or responsible AI artifact for this project. The constraints above are design proposals, not requirements that specialists have reviewed.

Wireframes name page regions (navigation, main, complementary) for orientation only. They make no accessibility conformance claim.

Requested follow-ups, not started:

* Accessibility planning and review for requirements, user needs, and gaps in the revised draft.
* Responsible AI planning and review for potential harms, mitigations, and human oversight around simulated approval, adverse decisions, clinical routing, and estimated cost figures.

Do not read the absence of findings here as clearance.

## Design tool status

Figma MCP is optional and is not configured in this repository. No Figma or FigJam file exists for this project, no sign-in has occurred, and no export has run. When a file exists, record its URL, artifact type, date, evidence status, and the user-flow or design decision it supports in the artifact register below. The written artifacts in this folder remain the record of what the design claims.

## Open decisions

| Decision | Current state | Evidence or owner needed |
|---|---|---|
| Exact six-surface coverage for the representative demo (Q10) | Unresolved | Product/workshop owner to approve the intended subset and acceptance boundary |
| Exception ownership, routing, and timing (Q12) | Unresolved | Claims operations, policy, and clinical owners |
| Operations dashboard audience and measure definitions (Q11, Q14) | Unresolved | Operations owner, insurer finance, service owner |
| Primary user and core job proposed in this draft | Assumed | Requester and research owner to confirm after interviews |
| Current-state steps, systems, roles, and pain severity | Unknown | Observe and interview claims assessors and related roles |
| Approved policy, tariff, and clinical evidence inputs | Unavailable in reviewed artifacts | Authorized insurer, hospital-rate, and clinical owners |
| Escalation ownership, timing, and decision authority | Unresolved | Claims operations, policy, clinical, and insurer authority owners |
| M365 use, permissions, licensing, and governance | Unverified | User discovery and tenant/privacy/security review |
| Baseline, measures, and numeric success criteria | Unresolved | Insurer operations and finance plus service owner |
| Accessibility needs and conformance evidence | Unknown | Inclusive research and accessibility evaluation |

## Artifact register

| Artifact | Evidence type | Date | Source | Label |
|---|---|---|---|---|
| user-research.md | Secondary strategy statements; planned primary research | 2026-11-30 | project-context.md; research report | Reported inputs; Assumed themes; Open questions |
| journey-notes.md | Operating-model sequence plus inference | 2026-11-30 | project-context.md; user-research.md | Assumed; as-is journey open |
| experience-draft.md | Design inference | 2026-11-30 | The files above | Assumed; open decisions listed |
| wireframes/claims-queue-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s15; R6, R8, R10 | Assumed |
| wireframes/claims-intake-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s7, s14, s15; R6, R7, R11 | Assumed |
| wireframes/assessment-workbench-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s15; R5, R6, R8 | Assumed |
| wireframes/exception-workbench-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s7, s14, s15; R6, R8, R12 | Assumed |
| wireframes/assessment-report-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s15; R5, R8, R10 | Assumed |
| wireframes/operations-dashboard-wireframe.svg | Lo-fi sketch | 2026-11-30 | project-context s13, s15; R9 | Assumed |
| ../../ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md | UX journey asset, partial | 2026-11-30 | project-context.md; research report | Assumed hypotheses; Microsoft 365 concepts conditional |
| Figma or FigJam file | None | n/a | n/a | Not created |

## Human review

* [ ] Confirm that the latest project context is the intended source of truth and approve the six-surface framing.
* [ ] Confirm the representative demo's surface coverage, boundaries, and synthetic scenarios.
* [ ] Review the proposed research roles, methods, and success evidence before user recruitment.
* [ ] Approve or reject the optional Microsoft 365 concepts after workflow and governance discovery.

**Review status:** Pending. This draft is not user-validated, an implementation commitment, or production approval.
