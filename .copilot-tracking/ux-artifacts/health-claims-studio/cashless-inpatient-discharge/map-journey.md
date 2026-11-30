<!-- markdownlint-disable-file -->

# UX Artifact: Cashless inpatient discharge assessment

## Artifact Context

* Project: health-claims-studio
* Subject: Cashless inpatient discharge assessment
* Mode: map-journey
* Status: partial, target-state and Microsoft 365 concepts are hypotheses for human review; current journey not evidenced
* Sources: workshop/table2/project-context.md; .copilot-tracking/research/2026-11-30/health-claims-studio-research.md; .copilot-tracking/dt/HVE-table2/user-research.md; requester clarification in this conversation; [Microsoft Copilot product overview](https://www.microsoft.com/en-us/copilot)
* Evidence boundary: Synthetic or public workshop material only. Any additional protected or de-identified data requires explicit permitted use. No customer claim, policy, or clinical data is included here.
* Session note: The research report names .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md. An earlier version of this note said the file was absent because it had been staged for deletion. It was restored from the committed version on 2026-11-30 and is present. It records product intent and is not independent evidence. The requester confirmed use of the available Health Claims Studio artifacts.

## Observed

* None. The supplied research reports no interviews, task observation, usability sessions, or analytics. No current assessor workflow or user behavior has been directly observed.

## Reported

* The requester selected claims assessors as the primary user for this journey. This is a scope clarification, not participant research.
* The requester said the assessors' current workflow is unknown and should be simulated, accessibility needs are unknown, and no user research has been conducted. These are research constraints, not participant findings.
* The current project context identifies claims assessors and medical specialists as operational stakeholders and cashless inpatient discharge assessment as the initial workflow. The primary business objective is reducing net operating cost, not a measured or achieved result.
* The strategy names manual bill assessment, policy verification, clinical evidence investigation, administrative preparation, exception handling, and operational rework as cost areas. These are strategy-reported problem areas, not verified frequency, severity, or user-reported pain.
* The proposed demonstration uses synthetic claim documents and simulated approval. No live approval, denial, payment, or medical decision authority is established. Complex clinical determinations, adverse decisions, unresolved policy interpretation, and decisions outside authority remain for human review.
* Microsoft's product overview describes Copilot as integrated into Outlook and Teams and grounded in organizational work context. This generic vendor statement does not establish the insurer's licensing, configuration, accessible claim data, supported features, or a claim-specific integration.

## Assumed

* The assessor's target-state path may include queue triage, document checking, reviewing structured findings, handling or routing exceptions, and consulting a traceable assessment report. This sequence follows the proposed service operations and application surfaces; it is not a description of today's work.
* Reviewers may need findings, applicable rules, source evidence, and exception reasons together to assess or route a claim. Validate this with assessors and specialists using synthetic examples.
* A clear distinction between simulated outcomes and live decisions may reduce misinterpretation. Validate the status language with the insurer authority owner and intended users.

## Unresolved

* What assessors actually do today, including tools, handoffs, wait states, and completion criteria.
* Which steps cause the most effort or rework, and how often each reported cost area occurs.
* What evidence and explanation assessors need, and what specialists need in a routed review package.
* Who owns missing or conflicting evidence, policy exceptions, and each decision or escalation.
* Which experience surfaces are needed for the representative demonstration; the current project context describes six surfaces, while older canvases describe four. The newer project context is the leading strategy source, but exact journey coverage remains open.
* Whether assessors or specialists use Outlook or Teams for claims work, which Microsoft 365 Copilot features are enabled, and whether any permitted integration can access the necessary information.
* Whether claim data may be used in Microsoft 365, and what tenant access, privacy, security, retention, audit, and insurer approvals would be required.
* Participant access, language and accessibility needs, and any observed emotional or trust responses.

## Scenario

* Users: Claims assessor as the selected primary journey user; medical specialist as a human reviewer for routed clinical cases.
* Starting context: A synthetic cashless inpatient discharge claim is submitted with a hospital invoice, discharge summary, and policy.
* Intended outcome: An evidence-linked assessment with unresolved or complex matters routed to an appropriate human. The broader intended business outcome is lower net operating cost per claim, which remains unvalidated.

## Experience Outline

1. A claim is presented in the proposed queue with its processing state and any exception reason.
2. The assessor checks document completeness and the information extracted from the claim package.
3. The assessor reviews policy, cost, billing, and clinical-evidence findings alongside their supporting sources.
4. Unresolved or complex matters are held or routed to an appropriate human reviewer; clinical screening does not make the final medical-necessity determination.
5. The assessor consults the assessment report for traceability and status. Any approval in the workshop is simulated, and payment execution is outside scope.

This sequence is a target-state hypothesis, not a validated current-state flow or an approved screen specification.

## Microsoft 365 Copilot, Teams, and Outlook opportunities

No workshop or research source establishes that claims assessors use Outlook or Teams for this workflow, or that Microsoft 365 Copilot is available in the insurer's tenant. The product overview supports only a generic app-embedded Copilot positioning. The concepts below are **Assumed** opportunities to investigate, not supported user benefits, approved integrations, or claims about specific feature availability. They are outside the currently described claims-workshop MVP until an owner approves scope.

| Conditional concept | Possible fit in an existing workflow | Potential benefit hypothesis | Evidence and constraint |
|---|---|---|---|
| Outlook-assisted correspondence | If assessors already use Outlook for authorized claim correspondence, test an assessor-reviewed recap or draft follow-up that returns to the claims workbench for verification. | Could reduce effort spent reconstructing correspondence or preparing routine follow-up, if those tasks are a meaningful source of administrative effort. | Assumed. Administrative preparation and rework are Reported project cost areas, but Outlook use, this task, and any time saving are unverified. Confirm exact Copilot capability, tenant configuration, and permitted data access first. |
| Teams-assisted exception handoff | If assessors and specialists already coordinate exceptions in Teams, test a human-reviewed handoff note that identifies the issue, evidence still needed, and accountable next owner, with the claims workbench remaining the record of decision. | Could reduce repeated context-setting or missing handoff details, if those problems occur in the current process. | Assumed. Specialist referrals and rework are Reported project cost areas, but Teams use and handoff friction are unverified. Confirm feature availability, access, and recordkeeping requirements first. |
| Copilot across authorized work context | If approved M365 content is part of the assessors' work, test whether an in-app Copilot entry point helps them find relevant context without leaving the review task. | Could reduce context switching, if assessors currently move between those sources and the workbench. | Assumed. Neither cross-app access to claim information nor context switching is established. The overview is not proof of tenant-specific integration or access to claims systems. |

For every concept, keep the source material inspectable, require assessor verification, distinguish drafts from decisions, and preserve the claims workbench and authorized human as the decision record. Do not send claim or clinical data to a Copilot surface unless the insurer explicitly approves the data use and configuration. No Copilot output may approve, deny, determine medical necessity, or trigger payment.

## Journey Stages

| Stage | User actions | Thoughts or questions to test | Pain points | Opportunities | Basis and source |
|---|---|---|---|---|---|
| 1. Find the claim | Proposed: locate a claim and decide whether it needs assessor attention. | What determines priority? Can the assessor tell why the claim is routed? | Reported strategy concern: manual assessment and exception handling may add operating cost; actual queue friction is unknown. | Explore showing status and route reason together, if users find that useful. | Actions and questions: Assumed. Cost areas: Reported in project-context.md, Business objectives and Claims Queue. |
| 2. Check the submission | Proposed: confirm required documents are present and inspect extracted details against the submitted material. | What is missing or inconsistent? Which source details need checking? | Reported strategy concern: policy verification, administrative preparation, and rework; no measured causes or frequency. | Test whether document completeness and source-linked extracted details help reviewers find gaps. | Actions: Assumed. Inputs and intake surface: Reported in project-context.md, Five-day workshop MVP and Application experience. |
| 3. Review assessment findings | Proposed: examine policy, cost, billing, and clinical-evidence findings and their supporting evidence. | Which rule or source supports this finding? What remains uncertain? | Reported strategy concern: manual bill assessment and clinical evidence investigation; no direct user account of difficulty. | Test the right level of evidence, rule, and explanation detail with assessors and specialists. | Assessment dimensions and evidence-linked reporting: Reported in project-context.md, Business process architecture and Application experience. Reviewer actions: Assumed. |
| 4. Resolve or route exceptions | Proposed: review the exception reason, then resolve within the assessor's authority or route it to a qualified reviewer. | Who owns the next decision? Is the evidence sufficient to proceed? | Reported strategy concern: specialist effort and operational rework; handoff problems have not been observed. | Clarify ownership and provide the evidence needed for a human review. Do not imply autonomous adverse or complex clinical decisions. | Human review boundaries and exception handling: Reported in project-context.md, Business process architecture and Governance and evidence boundaries. Interaction: Assumed. |
| 5. Confirm status and trace | Proposed: consult the assessment report and verify whether the result is simulated, unresolved, or ready for a human decision. | Can the result and its sources be understood later? | Traceability is a stated product requirement; actual audit or reporting pain is unknown. | Make the assessment status, supporting evidence, rule versions, and review history inspectable where required. | Report contents and simulated-authority boundary: Reported in project-context.md, Application experience and Governance and evidence boundaries. Reviewer action: Assumed. |

## Key Pain Points

### Reported problem areas, not validated user pain

* Manual hospital-bill assessment.
* Policy and benefit verification.
* Clinical evidence investigation.
* Administrative preparation, exception handling, and operational rework.

The project context positions these as operating-cost areas. It supplies no assessor testimony, baseline, measured frequency, or proof that a proposed experience resolves them.

### Assumptions to validate

* Assessors may spend effort moving between claim documents, rules, and findings.
* Exception handoffs may need clearer ownership and evidence context.
* Simulated approval may be mistaken for a real decision unless its status is unmistakable.

These are design hypotheses only. No emotional response, trust level, or current workaround is inferred as fact.

## Cross-Journey Findings

* The source-backed operating model moves from intake and assessment toward approval eligibility or human exception handling, but it does not establish the assessor's actual sequence.
* Human decision authority and the simulation boundary constrain every stage. Missing evidence or unresolved matters cannot be treated as autonomous approval authority.
* The earlier UX notes and canvases are not independent evidence of user behavior. Reconcile their earlier four-screen framing against the newer project context before treating surface coverage as settled.

## Validation Priorities

1. Use a synthetic cashless-discharge scenario in a contextual interview and task walkthrough to elicit the workflow, tools, handoffs, and completion criteria. Do not collect real claim data; treat simulated behavior as provisional rather than proof of production practice.
2. Identify where effort and rework occur, then compare those findings with the strategy-reported cost areas.
3. Walk assessors and specialists through synthetic examples of a routine claim, billing discrepancy, policy exception, and clinical evidence gap. Ask what evidence, explanation, and ownership they need.
4. Confirm authority and simulated-status language with the insurer's accountable decision owner before finalizing approval or exception states.
5. Ask participants about language, accessibility, and accommodations; no such needs are established by the current evidence.

## Proposed Microsoft 365 validation study

This is a research proposal only. No participants have been recruited, no study has been scheduled, and no integration or participant outcome is established.

### Participants to involve

* Claims assessors handling cashless inpatient discharge claims, as the primary intended users.
* Medical specialists or medical reviewers who receive clinical exceptions, to assess handoff context and decision boundaries.
* A claims operations lead or insurer decision-authority owner, to confirm workflow rules, escalation ownership, and what counts as a decision.
* An M365 administrator or product owner, plus privacy/security and records representatives, to verify tenant capabilities, data permissions, retention, audit, and approval requirements. These are feasibility and governance participants, not substitutes for end-user research.

Recruitment, participant count, insurer access, and research approval remain open. Ask participants about accessibility needs and accommodations without presuming a specific need or cohort.

### Questions to investigate

* In a synthetic case, how would assessors locate, verify, and act on the information? Which tools or communication channels would they use, if any?
* Do Outlook or Teams currently support any claims-related work or exception handoffs? What information is exchanged, by whom, and where is the decision recorded?
* Where do assessors spend effort reconstructing context, preparing routine correspondence, or clarifying a handoff? How often does this occur, and what rework follows?
* Which source evidence must be visible and checked before a recap, follow-up, or handoff is useful? What errors or omissions would make it unsafe?
* Which content must never be brought into Copilot or a communication app? What permission, retention, audit, or approval controls are required?
* Would each proposed concept fit the existing workflow? What should remain in the claims workbench, and how should users recognize that an output is a draft rather than an authorized decision?

### Methods

1. Run simulated contextual interviews with assessors and specialists using only synthetic claim documents and synthetic Outlook/Teams content. Ask participants to narrate their expected steps, tools, evidence checks, and handoffs; do not present the simulation as observation of their production workflow.
2. Test a neutral baseline task and separate low-fidelity concepts for the Outlook, Teams, and cross-app ideas. Compare task completion, verification steps, and handoff completeness. Use a storyboard or prototype rather than a live integration until technical and data approvals are confirmed; counterbalance concept order where practical.
3. Hold a feasibility review with the M365, privacy/security, records, and insurer authority owners. Verify actual licenses, supported features, data boundaries, access controls, auditability, retention, and permitted use before any live-data test.
4. Record observed behavior in the simulated task separately from what participants report about their current practice. Do not collect protected health information or real claim records in this artifact or prototype.

### Evidence of success

Before testing, agree measurable thresholds with the research and insurer owners; none is set by the current evidence. Look for evidence that:

* A concept reduces task time or participant-reported effort for a verified workflow need, without increasing critical evidence omissions, incorrect handoffs, or rework compared with the baseline task.
* Assessors can trace each material recap or draft to its approved source, identify missing context, and correct errors before acting.
* Users can consistently distinguish a draft or summary from the claims workbench's recorded human decision, and retain control of escalation and decision authority.
* Participants find the concept useful in a workflow they actually use; if they do not use that app or task, the relevant integration hypothesis is not supported.
* The insurer's technical and governance owners confirm that the proposed access and recordkeeping are feasible and permitted. A positive user test alone is not evidence of compliance or production readiness.

## Human Review

> [!CAUTION]
> **Disclaimer:** This agent is an assistive coaching tool only. It does not conduct user research, observe stakeholders, or speak for the people whose problems you are designing for, and it does not replace primary research, direct stakeholder contact, design review, or product and strategy decision authority. Personas, problem statements, journey maps, empathy maps, concept tests, and other Design Thinking artifacts produced with this tool are scaffolding for your own research and synthesis — not substitutes for real stakeholder voice or observed behavior. Validate all AI-generated assumptions, personas, themes, and insights against actual stakeholders before treating any Design Thinking artifact as a basis for product, design, or strategy commitments. Outputs from this tool do not constitute validated research findings or design approval.

- [ ] Reviewed and validated by a qualified human reviewer
