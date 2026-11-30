<!-- markdownlint-disable-file -->
# RPI Plan Critique: Claims Agent First MVP

## Metadata

* Task ID: RPI-2026-11-30-CLAIMS-AGENT-MVP
* Critique date: 2026-11-30
* Plan: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md
* Critique execution: Complete
* Critique depth: standard
* Depth provenance: default
* Critique type: initial
* Earlier critique: not applicable

## Inputs and Criterion Boundary

* Task context and caller requirements: First MVP for assessor review of Thai/English OCR and structured extraction from six P0 medical claim document types; grounded responses, source citations, permission-aware access, clear uncertainty, human escalation, and confirmation before external actions; plan internal and public distribution readiness without implementation or publication.
* Research and evidence considered: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; workshop/table2/project-context.md; docs/getting-started/partner-workshop-solution.md; current Microsoft Learn Agent Store, Marketplace certification, policy change-history, Agent 365 Partner Center submission, app submission checklist, and agent validation guidance cited by the plan.
* Decisions, dependencies, task Goals, and task Requirements considered: Confirmed D1-D3, four phase Goals and dependencies, all task Goals/Requirements/Details/References/Dependencies, FR-001–FR-004, and NFR-001–NFR-007.
* Assessment boundary: Complete supplied plan and cited evidence; no Partner Center account, tenant configuration, production application repository, schema, representative samples, or OCR execution evidence was supplied. Assess plan credibility and whether it assigns these gaps before implementation; do not claim those external states are verified or perform open-ended research.

## Lens Assessments

| Lens | Scope | Reasoning effort and source | Status | Candidates |
|---|---|---|---|---|
| Coverage | All phases, tasks, FRs, and NFRs | low (selected; standard default) | Complete | 2 adopted; 0 rejected |
| Evidence | Plan, user decisions, project context, and cited Microsoft guidance | medium (selected; standard default) | Complete | 0 adopted; 0 rejected |
| Executability | P01–P04, dependencies, evidence gates, and acceptance conditions | medium (selected; standard default) | Complete | 2 adopted; 0 rejected |
| Risk | Permission, medical-document handling, external actions, and publication readiness | medium (selected; standard default) | Complete | 2 adopted; 0 rejected |

## Coverage Assessment

| Requirement, research, phase, or task ID | Coverage | Evidence or concern |
|---|---|---|
| `FR-001`–`FR-004` | Covered | P01–P03 assign P0 extraction, authorization, citations, uncertainty/human review, and confirmation with checkable conditions. |
| `NFR-001`–`NFR-007` | Covered after corrections | Permission matrix, source provenance, SME-approved evaluation thresholds, provisional publication gates, sensitive-log controls, data lifecycle approval, and untrusted-document handling are assigned to P01/P03/P04. |
| D1–D3, P01–P04 and all tasks | Covered | User direction is recorded; phase dependencies sequence evidence before OCR, assessor validation before distribution checks, and external readiness remains unverified until authoritative checks. |
| Evidence and business sources | Covered with limitation | The cited project context supports the broad claims domain; no approved BRD/PRD/ADR or session artifact pack was found. The plan assigns missing schema/sample evidence and tenant/Partner Center state rather than asserting them as facts. |

## Verdict

* Verdict: Pass.
* Rationale: Four standard lenses covered the supplied plan and evidence. Six Medium findings were corrected directly; no Critical or High finding remains. The plan assigns unresolved schema, sample, repository, lifecycle, and publication-state dependencies to explicit gates without claiming they are already satisfied.

## Findings

<!-- rpi:critique id=PC-001 -->
### PC-001 [Medium]: Define permission test cases before claiming access coverage

* Related IDs: NFR-001, P01-T02, P03-T03.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; P03-T03 originally required all unauthorized-access tests to deny content without requiring a test matrix derived from the approved access rules.
* Concern: The test set could omit relevant permission cases while still appearing to pass the broad denial statement.
* Impact: Permission-aware retrieval is a core safety requirement for sensitive claim documents; unenumerated scenarios make coverage difficult to verify.
* Smallest useful change: Add an authorization test matrix derived from approved access rules and require P03-T03 to run every case.
* Action owner: Planning parent.
* Exact resolving evidence: P01-T02 now requires the authorization test matrix; P03-T03 requires every approved case and verifies denied content is absent from responses and citations.
* Decision route: Direct planner correction.

<!-- rpi:critique id=PC-002 -->
### PC-002 [Medium]: Verify sensitive-content protection in operational logs

* Related IDs: NFR-005, P03-T03.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; NFR-005 covers operational logs, while P03-T03 initially mentioned keeping content out of logs and test output without explicitly requiring log verification.
* Concern: Operational logging could violate the sensitive-content requirement without a specific check in the end-to-end acceptance task.
* Impact: Medical-document contents could be exposed through routine diagnostic output even when user-facing behavior is correct.
* Smallest useful change: Add a check of representative test and operational logs to P03-T03 requirements.
* Action owner: Planning parent.
* Exact resolving evidence: P03-T03 requires inspecting representative test and operational logs to confirm sensitive document contents are not recorded.
* Decision route: Direct planner correction.

<!-- rpi:critique id=PC-003 -->
### PC-003 [Medium]: Order schema storage after target-location confirmation

* Related IDs: P01-T01, P01-T02.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; P01-T01 directs storage in a target-repository location that P01-T02 is responsible for confirming, but T01 initially had no dependency on T02.
* Concern: The schema/evaluation task could be considered complete before its approved storage location is known.
* Impact: This could lead to an unapproved or unusable data/output root and rework.
* Smallest useful change: Make P01-T01 depend on P01-T02 for the target repository and approved storage location.
* Action owner: Planning parent.
* Exact resolving evidence: P01-T01 Dependencies now require P01-T02 to confirm the repository and approved storage location before the schema/evaluation artifact is finalized.
* Decision route: Direct planner correction.

<!-- rpi:critique id=PC-004 -->
### PC-004 [Medium]: Establish OCR workload and cost constraints before provider selection

* Related IDs: P01-T02, P02-T01.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; the plan specifies six P0 types and two languages but initially supplied no expected volume, cost boundary, or OCR latency constraint.
* Concern: Provider feasibility and operating cost could be assessed without an agreed workload or product-owner boundary.
* Impact: A technically suitable OCR path could exceed the product's operating constraints or trigger scope rework.
* Smallest useful change: Require the product owner to confirm expected volume and cost/latency constraints, or explicitly accept no cap, before provider selection.
* Action owner: Planning parent.
* Exact resolving evidence: P01-T02 now requires volume/cost/latency confirmation or explicit no-cap acceptance; the risk table assigns that decision to the product owner before provider selection.
* Decision route: Direct planner correction.

<!-- rpi:critique id=PC-005 -->
### PC-005 [Medium]: Gate live medical data on an approved lifecycle boundary

* Related IDs: NFR-006, P01-T02, P03-T03.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; P01-T02 initially defined authorization and test-data limits, but not approval for storage protection, retention/deletion, or operational ownership of live medical documents and extracted data.
* Concern: Live records could enter the workflow without an owner-approved data lifecycle boundary.
* Impact: Sensitive medical data could be stored or retained without defined safeguards or accountability.
* Smallest useful change: Require document/data-owner approval of lifecycle controls before live-data integration and use only permitted test data until then.
* Action owner: Planning parent.
* Exact resolving evidence: P01-T02 now requires owner approval of storage/access/retention/deletion/ownership; P03-T03 verifies live-data use is gated on that approval.
* Decision route: Direct planner correction.

<!-- rpi:critique id=PC-006 -->
### PC-006 [Medium]: Keep document instructions outside the agent's authority boundary

* Related IDs: NFR-007, P03-T01, P03-T02, P03-T03.
* Evidence: .copilot-tracking/plans/2026-11-30/claims-agent-first-mvp-plan.md; tasks initially required citations and confirmation but did not say how instruction-like text embedded in uploaded documents or OCR output is handled.
* Concern: Document content could be misinterpreted as agent instructions and affect access decisions or external actions.
* Impact: This could undermine the permission and confirmation requirements in a workflow that processes arbitrary uploaded content.
* Smallest useful change: Treat document/OCR text as untrusted evidence and test that instruction-like content cannot alter access scope or initiate actions.
* Action owner: Planning parent.
* Exact resolving evidence: NFR-007, P03-T01, and P03-T03 now define the evidence-only boundary and a synthetic instruction-bearing document test.
* Decision route: Direct planner correction.

## Strengths and Residual Risk

The plan has clear, evidence-based user decisions, phased prerequisites, measurable trust checks, and separate internal/public distribution gates. Representative samples, the target product repository, and authoritative Partner Center/tenant state remain future dependencies; the plan does not assert them as verified.

## Questions or Blocking Evidence Gaps

No unresolved decision prevents plan handoff. Claims SME/data-owner approval and Partner Center/tenant evidence remain required before their dependent work or readiness claims.

## Limitations

No target product repository, claims authorization implementation, approved schema/sample corpus, Partner Center state, or target-tenant state was supplied. The critique assesses whether the plan assigns these gaps, not whether the future product or either distribution route is actually ready.

Post-critique note: After fetching `origin/main`, the plan was reconciled with the latest session context, research, draft BRD/PRD, and architecture proposal. No follow-up critique was run; under the one-critique-per-plan rule, this Pass verdict applies to the earlier plan version, and the added source references/statuses are not independently critiqued.

## Recommended Next Action

* Highest-impact finding: None open; PC-001–PC-006 are resolved by direct plan corrections.
* Action owner: Planning parent.
* Smallest next action: Finalize the plan and hand it to `/rpi-implement` with its changes-record path.
* User response required: No; the confirmed user decisions are recorded in the plan.
