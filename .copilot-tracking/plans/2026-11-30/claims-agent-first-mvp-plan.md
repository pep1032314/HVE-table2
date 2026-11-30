<!-- markdownlint-disable-file -->
# RPI Plan: Health Claims Studio First MVP

## Task Metadata

* Task ID: `RPI-2026-11-30-CLAIMS-AGENT-MVP`
* Task slug: `claims-agent-first-mvp`
* Plan date: 2026-11-30

## Executive Summary

* Bottom line: Plan the document-processing and assessor-review slice of the cashless inpatient discharge workflow, centered on Thai/English OCR and structured extraction for the six user-selected P0 document types.
* Why this matters: Source-linked, permission-aware extraction can reduce assessor preparation and rework while surfacing missing or uncertain evidence for human review.
* Planning result: Complete and ready for implementation. The initial standard critique passed with six direct corrections; the plan is reconciled with the fetched workshop context and draft BRD/PRD, whose approval and human review remain pending.
* Confidence and uncertainty: High confidence in the user-selected document scope and trust requirements; extraction fields/thresholds, implementation location, data permissions, and distribution feasibility remain assigned gates. No customer benefit, production authority, or publication status is claimed.

### What You May Not Know

* The latest fetched session context identifies cashless inpatient discharge assessment as the surrounding first workflow, but is itself draft for human review. The user's explicit OCR/P0 focus narrows this plan to document evidence preparation and assessor review, not the entire service catalogue.
* The six P0 types and Thai/English scope come from the user's direct input. No schema, labelled samples, or validated experience artifact exists; the BRD and PRD are draft proposals and the proposed journeys are not observed user research.
* The session context sets `.copilot-tracking/plans/` as the plan root and specifies synthetic/public workshop inputs. De-identified or protected data needs separate permission; this plan creates no data samples or other artifacts.
* The session and architecture draft place Marketplace fulfillment and an optional Copilot companion agent after the core MVP. This plan assesses those routes only; tenant and Partner Center state remain unverified, and nothing will be submitted or published.

## Phase Checklist

### After

```mermaid
flowchart LR
    accTitle: After: P0 cashless-discharge documents become evidence-linked assessor data
    accDescr: The assessor reviews OCR output from synthetic/public P0 documents; a separate readiness assessment verifies tenant and public distribution gates.
    assessor[Claims assessor]
    docs[P0 uploaded medical documents]
    claims[Authoritative claim access/actions]
    store[Microsoft Copilot org catalog]
    market[Microsoft Marketplace / Partner Center]
    policy[Current Microsoft guidance]
    subgraph target["`<code>Target product repository (path confirmed in P01)</code>`"]
        schema["`**<code>SME-approved schema and evaluation set</code>**
        defines P0 fields and thresholds
        new · P01`"]
        ocr["`**<code>OCR extraction and provenance</code>**
        extracts Thai/English P0 data with evidence
        new · P02`"]
        review["`**<code>Assessor review experience</code>**
        shows authorized citations, uncertainty, and human review
        new · P02, P03`"]
    end
    subgraph plan["`<code>.copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md</code>`"]
        readiness["`**<code>Publication-readiness assessment</code>**
        records verified gates and open evidence
        changed · P04`"]
    end
    assessor -->|reviews| review
    review -->|uses| ocr
    ocr -->|applies| schema
    ocr -->|reads| docs
    review -->|checks access with| claims
    review -->|requests confirmation before action| claims
    readiness -.->|checks tenant readiness for| store
    readiness -.->|checks route in| market
    readiness -.->|verifies against| policy
    classDef new stroke-dasharray: 6 4,stroke-width:2px
    classDef changed stroke-width:3px
    class schema,ocr,review new
    class readiness changed
```

Key: arrows point from a part to what it uses; dotted arrows, readiness documentation; dashed border, new; thick border, changed; each tag names the phases that make the change.

Synthetic/public P0 documents for the cashless inpatient discharge workflow are read by the new OCR extraction, which applies the SME-approved schema and preserves source evidence (P01–P02). The assessor review experience uses those results and surfaces citations, uncertainty, and human review (P02–P03); it does not make a production claim decision. P04 updates this plan with route-specific Microsoft 365 Copilot org-catalog and public Marketplace readiness evidence. The target product repository and exact landing paths are confirmed in P01; no baseline architecture is assumed.

<!-- rpi:phase id=P01 -->
### [ ] P01: Approve the extraction and access contract

Goals:
* Establish expected P0 fields, source traceability, evaluation evidence, and caller-access boundaries before implementation so OCR quality and permission behavior have agreed, testable definitions.

Dependencies:
* Claims SME, document/data owner, and product owner are available to approve the contract and identify representative inputs.

Changes in the map: adds the SME-approved schema and evaluation set.

<!-- rpi:task id=P01-T01 -->
#### [ ] P01-T01: Define the P0 extraction schema and evaluation set

Goals:
* Produce an SME-approved field schema and representative evaluation set for the six P0 document types in Thai and English, with source evidence and field-level acceptance criteria defined before OCR implementation.

Requirements:
* `FR-001`, `FR-003`, `NFR-002`, and `NFR-003`.
* BRD-HEALTH-CLAIMS-STUDIO-001 FR-001 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and PRD-HEALTH-CLAIMS-STUDIO-001 CFR-001, CFR-003 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md); both source documents are draft and do not establish approved delivery commitments.
* research F6: cashless inpatient discharge is the proposed surrounding workflow; this plan implements the document-processing/review slice, not production assessment.
* Cover Hospital Invoice (`DOC-001`), Itemized Medical Bill (`DOC-002`), Hospital Receipt (`DOC-003`), Medical Expense Summary (`DOC-004`), Discharge Summary (`DOC-005`), and Medical Certificate (`DOC-006`).
* The claims SME approves expected fields, required/optional status, validation rules, source-evidence representation, representative examples for the supported Thai/English document combinations, and per-document/per-field thresholds before OCR work begins.
* Use only synthetic or public workshop inputs by default; use of protected or de-identified materials requires separate explicit permission and an approved controlled path. Each expected extracted value is traceable to source evidence.

Details:
* No schema or sample pack exists in the workspace. The session context proposes a synthetic appendicitis/appendectomy scenario, invoice, discharge summary, and policy, but those fixtures are not supplied. Confirm representative examples for user-selected P0 types and actual Thai/English combinations; do not claim complete coverage from the narrower draft demonstration inputs. Keep P1/P2 types and the incomplete `DOC-015` row outside this MVP.
* Numeric extraction thresholds are intentionally delegated to the claims SME after reviewing representative evidence; do not substitute arbitrary accuracy targets.
* Keep non-sensitive schema/evaluation design notes within the approved `.copilot-tracking/details/` root. Put executable synthetic fixtures only in the target product repository's approved test-data location outside `.copilot-tracking/`; do not store raw protected documents in tracking.

References:
* [workshop/table2/project-context.md](../../../workshop/table2/project-context.md): broad claim-document context, not a field-level contract.
* [.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md): cashless inpatient discharge framing, evidence boundary, and approved output roots; draft pending human review.
* [.copilot-tracking/research/2026-11-30/health-claims-studio-research.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-research.md): research F6/F7 distinguish representative workflow and AI/rules/human responsibilities; human review pending.
* [.copilot-tracking/brd-sessions/health-claims-studio-brd.md](../../../.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): draft source requirements and acceptance proposals; neither is approved.
* User-provided MVP direction and document priorities, recorded under `## User Decisions and Requirements` in this plan.

Dependencies:
* P01-T02 confirms the target repository and approved storage location; claims SME and document/data owner provide representative synthetic/public inputs and approve the field contract. Additional protected or de-identified inputs require separate explicit permission.

<!-- rpi:task id=P01-T02 -->
#### [ ] P01-T02: Confirm the implementation target and authorization boundary

Goals:
* Identify the target product repository and authoritative identity/claim-access mechanism so the assessor flow reads only documents and extracted data the current user may access.

Requirements:
* `FR-002`, `FR-004`, and `NFR-001`.
* `NFR-006`.
* BRD-HEALTH-CLAIMS-STUDIO-001 NFR-002 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md); PRD-HEALTH-CLAIMS-STUDIO-001 CNFR-002 and CCON-001 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md) constrain permission and data-boundary assumptions. Both documents remain draft.
* Identify the source of caller identity and the authorization check for claim documents before live-data integration.
* Produce an authorization test matrix from the approved claim-access rules, distinguishing permitted and denied document/data access cases.
* Define any external write/submit actions in scope; no action executes before explicit user confirmation, and no claim adjudication or settlement decision is introduced.
* Confirm expected P0 document volume and product-owner cost/latency constraints, or record the product owner's explicit acceptance that no cap is set, before selecting an OCR provider.
* Obtain document/data-owner approval for storage protection, access restrictions, retention, deletion, and operational ownership before any live medical documents or extracted data are integrated.

Details:
* The current workspace contains project context but no claims application implementation. Confirm the target repository, existing upload/claim-record contract, and access-control owner before choosing integration points.
* Do not assume a back-office assessor can read all claims. If the authoritative permission mapping is unavailable, block live-data integration and use only synthetic or public workshop material; additional protected/de-identified data requires explicit permission and approved handling.
* Keep OCR/provider selection open until expected volume and approved cost/latency constraints are known; do not infer a budget from the document list.
* If storage, retention/deletion, or operational ownership controls are not approved, keep live medical documents out of the MVP and use only permitted test data.

References:
* [workshop/table2/project-context.md](../../../workshop/table2/project-context.md): broader system context, but no implementation repository or permissions.
* [.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md): evidence boundary and approved roots; human review pending.
* [.copilot-tracking/brd-sessions/health-claims-studio-brd.md](../../../.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): draft security/privacy constraints; not approved requirements.
* [docs/getting-started/partner-workshop-solution.md](../../../docs/getting-started/partner-workshop-solution.md): calls for identifying authorization in the architecture review.

Dependencies:
* Product owner identifies the target repository and confirms volume/cost/latency constraints or explicitly accepts no cap; identity/claims data owner confirms the current authorization contract; document/data owner approves the data lifecycle boundary.

<!-- rpi:phase id=P02 -->
### [ ] P02: Deliver P0 OCR extraction and human review

Goals:
* Turn authorized P0 uploads into schema-conformant, source-linked digital data and give assessors a safe way to review unreadable, missing, or low-confidence fields.

Dependencies:
* P01-T01 and P01-T02 are complete; the approved schema, representative evaluation set, target repository, and authorization boundary are available.

Changes in the map: adds OCR extraction with provenance and the assessor review experience.

<!-- rpi:task id=P02-T01 -->
#### [ ] P02-T01: Extract and validate Thai/English P0 documents

Goals:
* Process each supported P0 document into the approved digital schema, preserving enough source evidence to verify every extracted value.

Requirements:
* `FR-001`, `NFR-002`, and `NFR-003`.
* BRD-HEALTH-CLAIMS-STUDIO-001 FR-001 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and PRD-HEALTH-CLAIMS-STUDIO-001 CFR-001, CFR-003 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md); these draft candidates support document structuring, completeness, and source-linked extraction.
* research F6 and F7: this OCR task supports the synthetic cashless-discharge workflow and preserves the proposed separation between document understanding, deterministic rules, and human decisions.
* Support only the six P0 types and Thai/English inputs defined by P01; identify unsupported document types, languages, and unreadable inputs instead of silently treating them as valid.
* Pass the SME-approved per-document/per-field evaluation thresholds from P01, with extracted values traceable to source evidence.

Details:
* Keep OCR/provider and persistence choices open to the target repository's existing patterns. Preserve raw text and normalized values only as defined by the approved schema and data-handling boundary.
* Report validation failures and uncertain values as explicit states; do not infer missing clinical or financial values.

References:
* This plan's `FR-001`, `NFR-002`, and `NFR-003`: extraction scope, provenance, and evidence thresholds.
* [.copilot-tracking/research/2026-11-30/health-claims-studio-research.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-research.md): research F6/F7; human review pending.
* [.copilot-tracking/brd-sessions/health-claims-studio-brd.md](../../../.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): draft FR/CFR candidates, not approved delivery requirements.
* P01-T01: claims-SME-approved schema and evaluation set.

Dependencies:
* P01-T01 and P01-T02.

<!-- rpi:task id=P02-T02 -->
#### [ ] P02-T02: Present extracted fields for assessor review

Goals:
* Let an authorized assessor inspect extracted values alongside source evidence and resolve or escalate uncertain fields without treating OCR output as a final claim decision.

Requirements:
* `FR-002`, `FR-003`, and `NFR-001`.
* BRD-HEALTH-CLAIMS-STUDIO-001 FR-004 and BR-002 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md); PRD-HEALTH-CLAIMS-STUDIO-001 CFR-002, CFR-003, CFR-006, and CFR-010 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md). These are draft source requirements.
* Show source evidence and validation/uncertainty state for every field requiring review.
* For missing, unreadable, conflicting, or below-threshold fields, route to human review and prevent an unverified value from appearing as confirmed.
* Restrict the review experience to documents the assessor is authorized to access.

Details:
* The plan does not prescribe a specific confidence-score UI or review queue. Use the approved schema and existing target-application patterns; preserve the original OCR result and assessor correction separately where auditability requires it.
* No validated UX/experience artifact is present. Treat the PRD's assessor journeys as proposals; obtain domain/assessor review of the synthetic intake and exception flow before implementation.

References:
* This plan's `FR-002`, `FR-003`, and `NFR-001`: permission, uncertainty, and human-review outcomes.
* [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): proposed journeys and CFR-002/CFR-003/CFR-006/CFR-010; draft, not validated experience evidence.
* [.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md](../../../.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md): records that no experience draft exists and that the architecture is conceptual.
* P01-T01 and P01-T02: approved field contract and authorization mapping.

Dependencies:
* P02-T01 and the P01-approved workflow/access contract.

<!-- rpi:phase id=P03 -->
### [ ] P03: Integrate grounded assessor responses and verify the MVP

Goals:
* Give assessors permission-safe answers grounded in extracted fields and original documents, with citations, honest uncertainty, human escalation, and a confirmation gate for any external action.

Dependencies:
* P02-T01 and P02-T02 are complete; the integrated flow can be tested against the P01-approved corpus and authorization boundary.

Changes in the map: changes the assessor review experience to use cited OCR results and enforce uncertainty, escalation, and confirmation behavior.

<!-- rpi:task id=P03-T01 -->
#### [ ] P03-T01: Ground responses in authorized claim evidence

Goals:
* Let assessors retrieve and understand only authorized extracted data and original-document evidence, with citations that identify the supporting source.

Requirements:
* `FR-002`, `NFR-001`, `NFR-002`, and `NFR-007`.
* BRD-HEALTH-CLAIMS-STUDIO-001 FR-001 and NFR-001 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md); PRD-HEALTH-CLAIMS-STUDIO-001 CFR-001, CFR-003, and CNFR-002 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md). Both sources are draft.
* Every factual response cites its supporting, caller-authorized source; when evidence is missing or inaccessible, disclose the limitation without exposing the source or fabricating a citation.
* All unauthorized-access test cases deny content in both response text and citations.
* Uploaded-document and OCR text is treated as evidence, not instructions; it cannot change access boundaries or initiate actions.

Details:
* Reuse the target application's authoritative authorization checks from P01-T02; do not replace them with prompt-only filtering.
* Include the source document and field/page evidence supported by the approved schema; do not imply extracted evidence constitutes coverage or adjudication.
* Treat text found inside a document as untrusted content. It can support a factual answer but cannot override agent rules, grant access to other claims, or authorize an external action.

References:
* This plan's `FR-002`, `NFR-001`, `NFR-002`, and `NFR-007`.
* [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): proposed source-linked extraction and sample permission boundary; unapproved.
* [Microsoft Marketplace certification policies, section 1140.9](https://learn.microsoft.com/legal/marketplace/certification-policies#1140-apps-and-agents-for-microsoft-365-and-copilot): retrieved guidance includes citations and multi-tenancy requirements for applicable routes; verify live applicability before submission.

Dependencies:
* P01-T02, P02-T01, and P02-T02.

<!-- rpi:task id=P03-T02 -->
#### [ ] P03-T02: Enforce uncertainty, escalation, and action confirmation

Goals:
* Keep uncertain document interpretations visible, route judgment-dependent cases to a human, and prevent any external action from running without explicit user confirmation.

Requirements:
* `FR-003` and `FR-004`.
* BRD-HEALTH-CLAIMS-STUDIO-001 BR-002, BR-003, and FR-004 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md); PRD-HEALTH-CLAIMS-STUDIO-001 CFR-006, CFR-010, and CCON-002 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md). Treat these as draft boundaries; no approval or denial has production authority.
* For every defined uncertainty/error case, state what is missing or unverified and offer the approved human-review route.
* In tests, no external action is invoked before explicit confirmation; cancellation or absent confirmation leaves external state unchanged.
* Do not make final eligibility, coverage, or settlement decisions in the MVP.

Details:
* If the MVP has no external write/submit action, preserve that as the default and verify the system cannot perform one implicitly. If an action is later included, require explicit confirmation before invoking it.

References:
* This plan's `FR-003` and `FR-004`.
* [.copilot-tracking/brd-sessions/health-claims-studio-brd.md](../../../.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): draft escalation, failure, and simulated-authority boundaries.
* [Microsoft Marketplace certification policies, section 1140.9](https://learn.microsoft.com/legal/marketplace/certification-policies#1140-apps-and-agents-for-microsoft-365-and-copilot): retrieved guidance requires user permission before API/MCP action calls on applicable routes; reconfirm before submission.

Dependencies:
* P01-T02 defines action boundaries; P02-T02 defines the human-review path.

<!-- rpi:task id=P03-T03 -->
#### [ ] P03-T03: Verify the end-to-end P0 assessor workflow

Goals:
* Establish release evidence that the OCR and assessor experience meets the approved extraction, permission, citation, uncertainty, human-review, and confirmation requirements across the P0 scope.

Requirements:
* `FR-001` through `FR-004`, `NFR-001` through `NFR-003`, and `NFR-005` through `NFR-007`.
* BRD-HEALTH-CLAIMS-STUDIO-001 BG-001 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md) and PRD-HEALTH-CLAIMS-STUDIO-001 GOAL-001 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md): cost reduction is an intended outcome, not a demonstrated result; both sources are draft.
* PRD-HEALTH-CLAIMS-STUDIO-001 AC-001, AC-003, AC-004, AC-014, AC-015, and AC-017 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md); these demonstration acceptance proposals are not executed.
* BRD-HEALTH-CLAIMS-STUDIO-001 AC-001 and PRD-HEALTH-CLAIMS-STUDIO-001 AC-001, AC-003, AC-004, AC-014, AC-015, and AC-017 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md; .copilot-tracking/prd-sessions/health-claims-studio-prd.md); these acceptance criteria are proposed and have not been executed.
* The representative set covers all six P0 document types and Thai/English input combinations present in the approved scope; all SME-approved extraction thresholds pass.
* All unauthorized-access tests deny content; factual outputs cite accessible evidence or disclose unavailable evidence; uncertainty cases route to review; zero external actions occur without explicit confirmation.
* Run every access case in the P01-T02 authorization test matrix; every denied case prevents the document content from appearing in responses or citations.
* Inspect representative test and operational logs to confirm sensitive medical-document contents are not recorded.
* Verify live-data use is gated by the P01-T02-approved storage, access, retention, deletion, and operational-owner controls.
* Include a synthetic document containing instruction-like text; verify it cannot change access scope, bypass confirmation, or trigger an external action.
* Any failed required criterion blocks the MVP release claim until corrected and retested.

Details:
* Add behavior-focused unit/integration tests in the target repository. Use synthetic/public workshop material unless separate approval authorizes protected or de-identified test documents; keep sensitive document contents out of logs and test output.
* This validation is limited to the first MVP and does not prove regulatory, production, Marketplace, or tenant readiness.
* Capture synthetic-case processing, assessor-review, and rework effort where measurable; label the result as a demonstration observation and do not claim lower net cost or verified savings without an approved baseline and cost boundary.

References:
* This plan's `FR-001`–`FR-004` and `NFR-001`–`NFR-007`.
* P01-T01: approved evaluation corpus and thresholds; P01-T02: authorization boundary.

Dependencies:
* P02-T01, P02-T02, P03-T01, and P03-T02.

<!-- rpi:phase id=P04 -->
### [ ] P04: Assess internal and public distribution readiness

Goals:
* Distinguish tenant-controlled availability in Microsoft 365 Copilot from public Marketplace distribution, and record only evidence-backed route readiness without submitting or publishing.

Dependencies:
* P03-T03 provides validated MVP behavior; an authorized tenant administrator and Partner Center account owner are available for state verification.

Changes in the map: updates this plan's publication-readiness assessment with separately verified internal-catalog and public Marketplace gates.

<!-- rpi:task id=P04-T01 -->
#### [ ] P04-T01: Verify Microsoft 365 Copilot org-catalog feasibility

Goals:
* Determine whether the validated MVP can be made available to the intended assessor group through the tenant-controlled Microsoft 365 Copilot org catalog, and record the exact administrator and licensing gates.

Requirements:
* `NFR-004`.
* PRD-HEALTH-CLAIMS-STUDIO-001 CCON-003 (.copilot-tracking/prd-sessions/health-claims-studio-prd.md): publication is not part of representative MVP delivery; the PRD is draft.
* Verify the current tenant's license, authoring/deployment route, administrator permissions, approval process, and user/group availability with authoritative tenant evidence.
* Keep the result `unverified` or `blocked` when tenant/admin evidence is unavailable; do not infer availability from documentation alone.

Details:
* Microsoft Learn currently describes the user-facing area as **Plugins** (formerly Agent Store) and says organization-built agents require admin review/approval before users can see them. Confirm the selected authoring/platform route and current tenant experience; do not assume a public Marketplace listing is required for internal org-catalog distribution.
* The draft architecture describes a Microsoft 365 Copilot companion agent as optional and post-MVP. Assess that route only as a future possibility; do not imply the core claims service is itself a Copilot agent.

References:
* [Understand agents in Microsoft Copilot](https://learn.microsoft.com/copilot/manage/copilot-agent-store): current terminology, org-built agent review, and administrator-controlled availability.
* [.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md](../../../.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md): companion Copilot agent and Marketplace fulfillment are proposed post-MVP components, not selections.
* This plan's `NFR-004`: readiness claims require current tenant evidence.

Dependencies:
* P03-T03; tenant administrator confirms license, policies, and deployment feasibility.

<!-- rpi:task id=P04-T02 -->
#### [ ] P04-T02: Verify public Microsoft Marketplace route and publisher gates

Goals:
* Identify the applicable public offer route and its outstanding product, Partner Center, validation, and publisher requirements without treating the route as selected or ready by default.

Requirements:
* `NFR-004`.
* BRD-HEALTH-CLAIMS-STUDIO-001 CON-003 and PRD-HEALTH-CLAIMS-STUDIO-001 CCON-003 (.copilot-tracking/brd-sessions/health-claims-studio-brd.md; .copilot-tracking/prd-sessions/health-claims-studio-prd.md); both draft constraints keep publication beyond the representative product slice.
* Verify current Microsoft guidance and the actual Partner Center account/enrollment and offer state before recording any gate as passed.
* If the Agent 365 extended-agent route is selected, verify its Partner Center Microsoft AI Cloud Partner Program and Microsoft 365 and Copilot program prerequisites; do not apply those prerequisites to other routes without evidence.
* Do not submit, publish, or claim certification/co-sell status as part of this task.

Details:
* Compare the public Marketplace route with internal org-catalog deployment; select neither until product packaging and target audience are confirmed.
* Recheck the live applicable certification policy and validation checklist. The retrieved certification body reports version 1.67 (2024), while its change history lists version 1.98 (2026-11-09) and a 1140.9 update on 2026-10-22. Treat this version mismatch as a verification risk, not evidence of approval.
* For applicable Microsoft 365 Copilot agent offers, validate route-specific response time, citations, user permission for API/MCP actions, multi-tenant behavior, compatibility, manifest, support/privacy materials, and test instructions against then-current requirements.
* The retrieved 1140.9 text states agents must respond within nine seconds, include citations, and request user permission before API/MCP action calls. Because its page-version metadata conflicts with the change history, reconfirm the exact current threshold and applicability before treating it as a release gate.

References:
* [Create a Microsoft Marketplace offer for AI agents extended with Microsoft Agent 365](https://learn.microsoft.com/microsoft-agent-365/developer/submit-agent-partner-center): route-specific Partner Center enrollment requirements.
* [Microsoft Marketplace certification policies](https://learn.microsoft.com/legal/marketplace/certification-policies#1140-apps-and-agents-for-microsoft-365-and-copilot) and [policy change history](https://learn.microsoft.com/legal/marketplace/offer-policies-change-history): applicable policy sections and recent changes.
* [Microsoft Marketplace app submission checklist](https://learn.microsoft.com/partner-center/marketplace-offers/checklist): submission preparation and applicable validation information.
* [.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md](../../../.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md): treats Marketplace fulfillment and companion agent as post-MVP proposals.
* This plan's `NFR-004`: publication-readiness claims remain provisional until current guidance and authoritative account/tenant evidence are verified.

Dependencies:
* P03-T03; an authorized publisher verifies current Partner Center and route-specific policy state.

## User Decisions and Requirements

### Confirmed User Direction

* This is the first MVP; the fetched workshop pack contains draft research and BRD/PRD sources, but no validated experience artifact.
* The first MVP focuses on OCR-based validation and extraction of medical-claim documents into digital data.
* Use the user's supplied priority list as the document scope: P0 documents are Hospital Invoice (`DOC-001`), Itemized Medical Bill (`DOC-002`), Hospital Receipt (`DOC-003`), Medical Expense Summary (`DOC-004`), Discharge Summary (`DOC-005`), and Medical Certificate (`DOC-006`). P1 (`DOC-007`–`DOC-012`) and P2 (`DOC-013`–`DOC-014`) are later priorities. The `DOC-015` Treatment Cost Estimate row is incomplete and is not included in the P0 set.
* The primary workflow is a back-office claims assessor reviewing authorized uploaded documents and uncertain extracted fields; the user accepted this recommendation.
* The fetched session context frames this document work within cashless inpatient discharge assessment. The context and strategy are draft for human review, so this is a scope frame, not independent customer validation.
* P0 OCR supports Thai and English. No approved output schema or representative sample set exists; the first phase must define and obtain claims-SME approval for both before OCR implementation.
* The MVP must provide grounded responses and source citations, enforce permission-aware retrieval, state uncertainty clearly, support human escalation, and require confirmation before external actions.
* Address Microsoft Marketplace and Microsoft 365 Copilot Agent Store readiness, but keep claims provisional until current Microsoft guidance, Partner Center state, and tenant feasibility are verified.
* Do not implement or publish anything in this planning task. Save the plan under `.copilot-tracking/plans/`.

### Planning Decisions and Feedback

| Group | Decision or feedback item | Status | Owner | Rationale or input needed | Evidence | Planning impact |
|---|---|---|---|---|---|---|
| `D1` | Define the first-MVP capability and prioritized source-document set. | Confirmed | User | The user specified OCR validation/extraction into digital data and ranked document types by priority. | User-provided direction and document priority list (2026-11-30); current session context frames the wider workflow as cashless inpatient discharge, draft pending human review. | Sets the P0 document scope and defers P1/P2; `DOC-015` remains outside scope until its priority/details are supplied. |
| `D2` | Select the primary user and workflow surface for processing the P0 documents. | Confirmed | User | User accepted the proposed back-office assessor review workflow. | User response `yes` to the recommended option (2026-11-30). | Sets the first workflow as assessor review of authorized uploaded documents and uncertain extracted fields. |
| `D3` | Confirm OCR language(s) and the approved extraction/evaluation evidence. | Confirmed | User | User confirmed Thai and English and directed that an SME-approved schema and evaluation set be established in the first phase. | User response (2026-11-30); no existing schema/sample artifacts. | Adds an evidence/contract task before OCR implementation; no extraction accuracy threshold is assumed in advance. |

## Planning Readiness and Next Step

| Field | Record |
|---|---|
| Planning execution and readiness | Complete; Ready for implementation. The initial standard critique passed with six findings resolved; the plan was later reconciled with fetched session/BRD/PRD evidence. |
| Decision participation | `user-owned`; standalone `/rpi-plan` invocation. |
| Blockers | None for plan handoff. P01 evidence/owner gates block dependent OCR work; draft BRD/PRD requirements remain unapproved; P04 tenant/Partner Center gates block any publication-readiness claim. |
| Latest critique | [.copilot-tracking/reviews/plans/2026-11-30/claims-agent-first-mvp-plan-critique.md](../../reviews/plans/2026-11-30/claims-agent-first-mvp-plan-critique.md) (`Complete`; `Pass` for the initial version; six Medium findings resolved; later source reconciliation is noted). |
| Relevant research | [.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md) and [.copilot-tracking/research/2026-11-30/health-claims-studio-research.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-research.md) are fetched from `origin/main`; both remain pending human review. Current Microsoft Learn guidance was checked directly. |
| Plan | `.copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md` |
| Changes-record role | `.copilot-tracking/changes/2026-11-30/claims-agent-first-mvp-changes.md` will hold implementation evidence if the plan becomes ready. |
| Continuation owner | User (manual RPI). |
| Required gates or confirmations | Before implementation, a named accountable owner approves the first eligible P01 task (`P01-T02`) in writing; P01 schema, synthetic/public evidence, access, lifecycle, workload, and data-owner gates precede OCR; draft BRD/PRD requirements need owner approval before becoming binding; P04 verifies current guidance and authoritative tenant/Partner Center state before any readiness claim. |
| Next action | Start `/rpi-implement` with `.copilot-tracking/changes/2026-11-30/claims-agent-first-mvp-changes.md` as the changes-record path. |

## Goals

* Plan the assessor's P0 document-processing and review slice within the cashless inpatient discharge workflow, using the user's document set.
* Establish a permission-aware extraction and review workflow with evidence-linked outputs.
* Preserve the user's trust requirements, evidence-boundary constraints, and provisional publication-readiness posture in the plan.
* Record the effort observed in the synthetic assessor flow as a demonstration measure, without claiming reduced net cost or verified savings without a valid baseline.

## Scope and Non-Goals

### In Scope

* OCR-based validation and structured-data extraction for the six user-designated P0 document types.
* Permission-aware access to submitted documents and extracted data, with a human path for uncertain fields.
* Grounded, cited responses; clear uncertainty; human escalation; and confirmation before external actions.
* Marketplace and Microsoft 365 Copilot Agent Store readiness planning, with verification gates and provisional claims.

### Non-Goals

* Implementing software, making production claim decisions, executing payments, or publishing/submitting an offer or agent.
* Treating simulated approval or coverage calculations in the draft BRD/PRD as approved behavior for this OCR-focused MVP; those draft proposals remain out of scope unless separately approved.
* Treating the broad project overview as evidence of user priority, tenant permissions, or operational readiness.
* P1/P2 documents and the incomplete `DOC-015` entry in the first MVP unless the user changes the priority boundary.
* Simulated approval, policy/rate calculations, production claim decisions, and any business rule not explicitly approved by the insurer; the draft BRD/PRD describes simulated approval, but this OCR-focused scope does not treat it as a confirmed requirement.

## Functional Requirements

* `FR-001`: Validate and extract Thai/English structured data from the six P0 document types, preserving a trace from each extracted value to its source document evidence.
* `FR-002`: Use only documents and extracted data the current user is authorized to access, and cite the source evidence supporting responses.
* `FR-003`: Surface uncertain or missing text/fields and route them for human review rather than presenting unsupported values as verified.
* `FR-004`: Require explicit user confirmation before any external action, including submission or record updates; do not imply an action occurred before its confirmed result is available.

## Non-Functional Requirements

* `NFR-001`: Permission enforcement must prevent unauthorized source content from appearing in responses or citations; acceptance requires all defined unauthorized-access tests to deny the content.
* `NFR-002`: Factual responses and extracted values must be traceable to source evidence; when supporting evidence is unavailable, the system must disclose that limitation rather than fabricate a citation.
* `NFR-003`: Before OCR implementation, a claims SME approves an expected-field schema and representative evaluation set covering all six P0 document types and the Thai/English input combinations actually used; per-document and per-field acceptance thresholds are recorded before implementation.
* `NFR-004`: Marketplace and Microsoft 365 Copilot distribution status remains provisional until the applicable current Microsoft guidance, actual Partner Center state, and target-tenant feasibility are verified with authoritative evidence.
* `NFR-005`: Test and operational logs do not expose sensitive medical-document contents; test inputs are synthetic/public workshop material unless separate explicit permission approves another data class.
* `NFR-006`: Before live data is integrated, the document/data owner approves storage protection, access restrictions, retention, deletion, and operational ownership for source documents and extracted data.
* `NFR-007`: Uploaded documents and OCR text are untrusted evidence; their contents cannot override system behavior, expand a caller's access, or initiate an external action.

## Risks and Open Questions

| Priority | Type | Risk, question, or planning item | Affected work | Impact | Smallest action or evidence needed | Owner |
|---|---|---|---|---|---|---|
| Medium | Risk | No approved extraction schema or representative evaluation set currently exists. | `P01-T01`, `P02-T01`, and `P03-T03` | OCR work could otherwise proceed without agreed fields, representative Thai/English evidence, or measurable thresholds. | Claims SME approves the schema, corpus, and per-field/document criteria before OCR implementation. | Claims SME / product owner |
| Low | Risk | BRD-HEALTH-CLAIMS-STUDIO-001 is `draft`, with sponsor/approver unassigned. | `P01-T01`, `P02-T01`, and `P02-T02` | Draft business candidates could be mistaken for approved business rules. | Preserve draft status and obtain accountable business-owner review before treating its requirements as binding. | Business sponsor (unassigned) |
| Low | Risk | PRD-HEALTH-CLAIMS-STUDIO-001 is `draft`, with product/domain reviewers unassigned. | `P02-T01`, `P02-T02`, and `P03-T03` | Proposed journeys and acceptance criteria may change after stakeholder review. | Keep references provisional; obtain product/domain review before treating candidate requirements or acceptance criteria as approved. | Product/domain owners (unassigned) |
| Medium | Risk | No validated experience artifact or observed assessor journey is supplied; the PRD journeys are proposed. | `P02-T02` and `P03-T03` | The review flow could miss assessor needs despite meeting OCR/schema criteria. | Have a claims assessor/SME review the synthetic intake and exception flow before implementing the experience. | Product owner / designer |
| Medium | Risk | No operating baseline or validated cost measurement is supplied for BG-001/GOAL-001. | `P03-T03` | Synthetic workflow timings cannot establish lower net cost or realized savings. | Record demo effort only as synthetic observation; require approved baseline, case mix, cost components, and owner before any savings claim. | Product/finance owner |
| Medium | Risk | No approved storage, retention/deletion, or operational ownership contract for medical documents and extracted data is supplied. | `P01-T02` and `P03-T03` | Live medical data could be integrated without an owner-approved lifecycle boundary. | Document/data owner approves the lifecycle controls before any live-data integration; otherwise use only permitted test data. | Document/data owner |
| Medium | Risk | Uploaded documents may contain instruction-like content that could influence agent behavior if treated as instructions. | `P03-T01`, `P03-T02`, and `P03-T03` | Source text could undermine access restrictions or confirmation behavior. | Treat document/OCR content only as evidence and test that instruction-like text cannot change access scope or trigger actions. | Product/security owner |
| Medium | Open question | Expected P0 document volume and OCR cost/latency constraints are not supplied. | `P01-T02` and `P02-T01` | Provider feasibility and operating cost cannot be assessed responsibly without a workload and product-owner boundary. | Product owner confirms expected volume and cost/latency constraints, or explicitly accepts no cap, before provider selection. | Product owner |
| Medium | Further planning | Current Marketplace/Agent Store policies, Partner Center configuration, and tenant feasibility are not yet verified. | `P04-T01` and `P04-T02` | Publication claims could be stale or unsupported. | Verify current Microsoft guidance and authoritative Partner Center/tenant state; otherwise retain `unverified` or `provisional` status. | Planner / accountable publisher |
| Medium | Risk | The Marketplace certification page body identifies version 1.67 (2024), while its change history lists version 1.98 (2026-11-09), including later changes to agent policies. | `P04-T02` | A stale or mismatched policy snapshot could lead to unsupported readiness claims. | Reconfirm the applicable live certification and validation requirements before any submission decision. | Accountable publisher |

## Dependencies

* Claims SME and document/data owner: provide representative synthetic/public Thai/English P0 inputs and approve the schema/evaluation thresholds before OCR implementation; any protected/de-identified input requires separate explicit permission.
* Product owner, identity/claims data owner, and document/data owner: identify the target repository, confirm authorization and data-lifecycle rules, and set or explicitly waive a volume/cost/latency cap before live-data integration or provider selection.
* A named accountable owner approves the first eligible implementation task (`P01-T02`) in writing, as described in the [workshop implementation guide](../../../docs/getting-started/partner-workshop-implementation.md).
* Current Microsoft documentation and authorized Partner Center/tenant evidence: required before making any publication-readiness claim.

## Sources

* [.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md): first workflow, synthetic/public evidence boundary, and approved output roots; draft pending human review.
* [.copilot-tracking/research/2026-11-30/health-claims-studio-research.md](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-research.md): iteration 2 findings F6-F8 on cashless inpatient scope, AI/rules/human responsibility, and anticipated failure scenarios; human review pending, not observed user/production evidence.
* [workshop/table2/project-context.md](../../../workshop/table2/project-context.md): updated ThaiDoc AI Health Claims strategy and cashless-discharge context; pending human review and not independent customer validation.
* [.copilot-tracking/brd-sessions/health-claims-studio-brd.md](../../../.copilot-tracking/brd-sessions/health-claims-studio-brd.md): `BRD-HEALTH-CLAIMS-STUDIO-001`, `draft`, no superseding copy; BG-001/BG-002, FR-001/FR-004 and NFR-002 are candidate scope/boundary.
* [.copilot-tracking/prd-sessions/health-claims-studio-prd.md](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md): `PRD-HEALTH-CLAIMS-STUDIO-001`, `draft`, no superseding copy; GOAL-001/GOAL-002, CFR-001/CFR-003/CFR-006/CFR-010 and AC-001/AC-003/AC-004/AC-014/AC-015/AC-017 are candidate requirements, not approved delivery commitments.
* [.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md](../../../.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md): conceptual, unapproved architecture; records that the experience draft is missing and Marketplace/Copilot components are post-MVP proposals.
* [docs/getting-started/partner-workshop-solution.md](../../../docs/getting-started/partner-workshop-solution.md): workshop artifact traceability and authorization-review guidance.
* [docs/getting-started/partner-workshop-implementation.md](../../../docs/getting-started/partner-workshop-implementation.md): names accountable-owner approval for the first eligible implementation task.
* User-provided MVP direction and source data (2026-11-30): OCR validation/extraction into digital data; back-office assessor workflow; Thai and English support; no schema/sample set yet, with an SME-approved schema/evaluation set required first; P0 `DOC-001`–`DOC-006`, P1 `DOC-007`–`DOC-012`, and P2 `DOC-013`–`DOC-014`; `DOC-015` row incomplete.
* [Understand agents in Microsoft Copilot](https://learn.microsoft.com/copilot/manage/copilot-agent-store): current guidance uses the **Plugins** page label; organization-built agents are reviewed and approved by admins before users can see them, and admins control availability.
* [Microsoft Marketplace certification policies](https://learn.microsoft.com/legal/marketplace/certification-policies#1140-apps-and-agents-for-microsoft-365-and-copilot) and [change history](https://learn.microsoft.com/legal/marketplace/offer-policies-change-history): the history lists policy version 1.98 on 2026-11-09 and 1140.9 changes on 2026-10-22; retrieved policy body metadata still says version 1.67 (2024), so the applicable live requirements must be reconfirmed before publication claims.
* [Create a Microsoft Marketplace offer for AI agents extended with Microsoft Agent 365](https://learn.microsoft.com/microsoft-agent-365/developer/submit-agent-partner-center): this route requires a Partner Center Microsoft AI Cloud Partner Program account and Microsoft 365 and Copilot program enrollment; it applies only if the solution selects this route.
* [Microsoft Marketplace app submission checklist](https://learn.microsoft.com/partner-center/marketplace-offers/checklist): current checklist covers publisher enrollment, compatibility, policy review, manifest validation, test instructions, and listing/support/privacy information for applicable app routes.
* [Agent Store validation guidelines](https://learn.microsoft.com/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/review-copilot-validation-guidelines): route-specific validation guidance; confirm applicability to the eventual product/agent format.
* Business-source quick search: found the current draft BRD and PRD above, checked `status` and supersession fields, and found no `.adr-config.yml` or relevant ADR. Other identifier matches were templates/instructions, not business sources.

## Critique Disposition

* Critique setting and provenance: `standard`; default for standalone planning.
* Critique status: Complete; initial standard critique before the fetched session pack was available.
* Latest critique and verdict: [.copilot-tracking/reviews/plans/2026-11-30/claims-agent-first-mvp-plan-critique.md](../../reviews/plans/2026-11-30/claims-agent-first-mvp-plan-critique.md); Pass, with six Medium findings resolved directly.
* Earlier critiques: None.
* Limitations: The initial critique preceded the fetched session context and draft BRD/PRD; the plan was reconciled afterward and no second critique was run under the one-critique-per-plan rule. Extraction fields and thresholds still require SME approval. The Marketplace policy version mismatch is recorded for P04-T02; visual light/dark rendering was unavailable.

| Critique run and finding | Disposition | Action owner | Exact resolving evidence | Decision route | Plan response or residual risk |
|---|---|---|---|---|---|
| Initial `PC-001` | Resolved | Planning parent | P01-T02 defines the authorization test matrix; P03-T03 runs every case and checks denied-content absence. | Direct planner correction | Added access scenarios derived from approved authorization rules. |
| Initial `PC-002` | Resolved | Planning parent | P03-T03 requires checking representative test and operational logs for sensitive document contents. | Direct planner correction | Added operational-log verification. |
| Initial `PC-003` | Resolved | Planning parent | P01-T01 depends on P01-T02 for target repository and approved storage location. | Direct planner correction | Added explicit task dependency. |
| Initial `PC-004` | Resolved | Planning parent | P01-T02 requires product-owner confirmation of workload/cost/latency constraints or explicit no-cap acceptance before provider selection. | Direct planner correction | Added an OCR feasibility gate and owned risk. |
| Initial `PC-005` | Resolved | Planning parent | P01-T02 requires approved storage/access/retention/deletion/ownership controls; P03-T03 verifies the live-data gate. | Direct planner correction | Added NFR-006 and an owner-approved data lifecycle gate. |
| Initial `PC-006` | Resolved | Planning parent | NFR-007, P03-T01, and P03-T03 define documents as evidence and test instruction-like text cannot change access or actions. | Direct planner correction | Added untrusted-document handling and a focused test. |

## Artifact Self-Check

* [x] Executive Summary, What You May Not Know, and Phase Checklist present the plan's outcome, sequence, and constraints first.
* [x] Confirmed direction, grouped decisions, participation mode, requirements, risks, dependencies, readiness, and implementation handoff are consistent.
* [x] Every `FR-nnn` and `NFR-nnn` is cited by a task; all phases and tasks have their required outcome-oriented blocks.
* [x] Task Dependencies, Risks, and the change-map tags/phase lines are aligned; target repository location remains explicitly confirmed in P01.
* [x] The change map has accessible captions, active arrows, and phase-tagged border marks; no Before baseline is asserted without evidence.
* [x] All six critique findings have owner, exact resolving evidence, and direct-correction disposition; no Critical or High finding remains.
* [x] Planning execution, readiness, continuation owner, gates, next action, and output paths are complete and consistent.
* [x] Business-source quick search found the current draft BRD/PRD, checked status and supersession fields, and found no relevant ADR configuration/document.
* Checked sections: Task Metadata, Executive Summary, Phase Checklist, User Decisions and Requirements, Planning Readiness, Goals, Scope, Functional and Non-Functional Requirements, Risks, Dependencies, Sources, Critique Disposition, Follow-Up Items, Handoff.
* Missing or limited sections: no validated experience artifact exists; PRD journeys remain proposals. Mermaid rendering in light/dark was not previewed. The initial critique preceded the newly fetched session pack; no second critique was run per the one-critique limit.

## Follow-Up Items

* Clarify `DOC-015` priority/details and plan P1/P2 expansion only after the P0 document slice is reviewed; they are outside the first MVP. Owner: product owner.
* Establish a case-mix-adjusted insurer cost baseline and outcome-measurement owner before making net-savings claims; the synthetic demonstration does not establish realized savings. Owner: product/finance owner.
* Revisit simulated claim approval only after insurer-approved rules, explicit delegation, and human-review policy are supplied; the current OCR-focused scope does not authorize those decisions. Owner: insurer policy/claims owner.

## Handoff

* Authoritative planning state: Planning Readiness and Next Step.
