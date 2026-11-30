<!-- markdownlint-disable-file -->
# Architecture Review Record: Health Claims Studio Representative MVP

## Review Identity and Confirmed Scope

* Review slug: `health-claims-studio`
* Review date: `2026-11-30` (Asia/Bangkok)
* System or decision under review: proposed Azure-hosted architecture for the ThaiDoc AI Health Claims representative first slice (synthetic appendicitis/appendectomy cashless inpatient discharge claim, simulated approval, human exception handling), plus later Microsoft Marketplace and Microsoft 365 Copilot Agent Store publication readiness and Microsoft IQ applicability.
* Confirmed focus areas (user-confirmed 2026-11-30): (1) Operating cost, (2) Assessment data integrity. Approval/control boundaries and publication readiness were offered and not selected as focus areas. They are covered at summary depth in the architecture notes only.
* Phase source (user-confirmed): there is no implementation plan under .copilot-tracking/plans/. The phases are derived from the PRD proposed first slice and the project context's proposed five-day sequence, and are labelled as proposals.
* Experience source (user-confirmed): there is no experience draft under .copilot-tracking/dt/ or .copilot-tracking/ux-artifacts/. The six experience surfaces and proposed journeys in the PRD are used instead, and the experience draft is recorded as a missing input.
* Review participants and decision owners: System Architecture Reviewer (assistive agent, executed via OpenCode). Architecture decision owner, product owner, clinical owner and insurer authority owner are unassigned. The user's earlier choice to skip sponsor and approver identification is preserved.

## Evidence Sources and Research Artifacts

| Evidence ID | Source or artifact | Evidence state | Review use |
|---|---|---|---|
| E1 | .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md | Verified as the unique session context; human review unchecked | Use case, evidence boundary, output roots |
| E2 | .copilot-tracking/details/2026-11-30/health-claims-studio-workshop-preparation.md | Verified local; human review unchecked | Engineer role expectations, proposed focus areas, output paths |
| E3 | .copilot-tracking/prd-sessions/health-claims-studio-prd.md (PRD-HEALTH-CLAIMS-STUDIO-001 v0.1.0, Build-stage draft) | Verified local; unapproved | Requirements CFR-001..010, CNFR-001..007, CCON-001..003, AC-001..017, first slice, six surfaces |
| E4 | .copilot-tracking/brd-sessions/health-claims-studio-brd.md and its state file | Verified local; unapproved Discover draft | Upstream business goals referenced through E3 |
| E5 | workshop/table2/project-context.md | Verified local; strategic direction pending human review | Product hierarchy, AI/deterministic/human split, OP01-OP10, five-day sequence, Azure proposal, commercial channels |
| E6 | .copilot-tracking/research/2026-11-30/health-claims-studio-research.md | Verified local; human review pending | Findings F4-F13, gap register |
| E7 | workshop/table2/health-claims-studio-lean-canvas.md | Verified local; older hypotheses | Marketplace channel assumption only; does not override E5 |
| E8 | docs/getting-started/partner-workshop-publishing.md and docs/getting-started/partner-workshop-role-tracks.md | Verified local | Publication-readiness steps and technical-track expectations |
| E9 | .github/skills/ms-marketplace-publish/SKILL.md | Verified local | Offer-type, billing, management-fee boundary and certification checks |
| E10 | .github/skills/copilot-agent-store-publish/SKILL.md | Verified local | Agent type, backend identity, entitlement, packaging and governance checks |
| E11 | Microsoft Learn, "Microsoft IQ documentation", https://learn.microsoft.com/en-us/microsoft-iq/, retrieved 2026-11-30 | Verified current source | Microsoft IQ composition: Work IQ, Fabric IQ, Foundry IQ, Web IQ |
| E12 | Microsoft Learn, "What is Foundry IQ?", https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq, retrieved 2026-11-30 | Verified current source | Knowledge bases, citations, permission enforcement, preview/GA mix, separate network boundaries |
| E13 | Microsoft Learn, "What is Fabric IQ?", https://learn.microsoft.com/en-us/fabric/iq/overview, retrieved 2026-11-30 | Verified current source | Ontology (preview), semantic models, data and operations agents |
| E14 | Microsoft Learn, "Microsoft Work IQ CLI", https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli, retrieved 2026-11-30 | Verified current source | Microsoft 365 work-context access, admin consent, usage-based billing prerequisite |
| E15 | Microsoft Learn, "Choose how to publish and distribute your plugin", https://learn.microsoft.com/en-us/plugins/publish, retrieved 2026-11-30 | Verified current source | Test, organization and public routes; per-customer admin install; Tools Registry and Agent Registry are separate |
| E16 | Microsoft Learn, "Plan a SaaS offer for Microsoft Marketplace", https://learn.microsoft.com/en-us/partner-center/marketplace-offers/plan-saas-offer, retrieved 2026-11-30 | Verified current source | Listing options, Fulfillment APIs, landing page, webhook, Entra SSO, flat-rate with metered dimensions, linked Microsoft 365 add-ins, non-English listing rule, AI Apps and Agents category |
| E17 | Microsoft Learn, "Plan an Azure managed application for an Azure application offer", https://learn.microsoft.com/en-us/partner-center/marketplace-offers/plan-azure-app-managed-app, retrieved 2026-11-30 | Verified current source | Package contents, management-fee-only pricing boundary, publisher management and JIT access |
| E18 | Microsoft Learn, "Language and locale support for Read and Layout document analysis", https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/language-support/ocr, retrieved 2026-11-30 | Verified current source | Thai listed for printed text and, in v4.0, handwritten text in Read and Layout |

Not consulted or unavailable: no rpi-research run was started for this review. No pricing pages, Azure region availability for Thailand, PDPA or OIC guidance, Web IQ documentation, or certification policy pages were fetched. No Azure tenant, Partner Center account or infrastructure source exists in the repository.

## Context, Constraints, and Assumptions

| ID | Type | Statement | Evidence IDs | Status or owner |
|---|---|---|---|---|
| CTX-1 | verified-context | The workshop uses synthetic or public material only. A proposal for de-identified data does not grant permission to use it. | E1, E3 (CCON-001) | Verified constraint |
| CTX-2 | verified-context | All approval is simulated. No production approval, denial, medical decision or payment authority exists. | E3 (CCON-002), E5 s17 | Verified constraint |
| CTX-3 | verified-context | AI extracts, retrieves, investigates and drafts. Deterministic logic owns calculations, rule execution, authority and approval eligibility. Humans own adverse and complex clinical decisions. | E3 guardrails, E5 s10, E6 F7 | Verified intent; not an implemented control |
| CTX-4 | verified-context | The primary metric is net operating cost per assessed claim, including ThaiDoc fees, incremental infrastructure, integration and governance. | E5 s13, E6 F4 | Verified intent; no baseline |
| CTX-5 | verified-context | Azure is the proposed hosting platform, not a validated architecture choice. | E3 MVP framing, E5 s11 | Proposal |
| CTX-6 | verified-context | Marketplace publication is out of scope for the first slice. | E3 MVP framing | Verified scope boundary |
| CTX-7 | constraint | Raw claims, clinical text, identifiers and document payloads are excluded from general telemetry. Decision evidence is kept apart from aggregate telemetry. | E3 CNFR-003, CNFR-004, AC-017 | Proposed NFR |
| CTX-8 | constraint | A changed policy or reference version must not erase the version linked to an earlier decision. | E3 CNFR-007, AC-011 | Proposed NFR |
| CTX-9 | assumption | Phases P01-P05 follow the source's five-day sequence. P06 (publication readiness) is a post-MVP phase added for this review. | E3, E5 s14 | Assumption; product owner to confirm |
| CTX-10 | assumption | The workbench is a single-tenant demonstration with a handful of users. No scale target exists. | E3 Scalability: Open | Assumption; technical owner |
| CTX-11 | assumption | The team can use managed Azure PaaS services. Team size, skills and budget are unknown. | none | Open; facilitator |
| CTX-12 | assumption | Azure AI Document Intelligence supports Thai text extraction (E18). Its accuracy on Thai-English hospital invoices and discharge summaries is unmeasured. | E18 | Open; evaluation owner |
| CTX-13 | assumption | Data residency, PDPA sensitive-data processing, OIC outsourcing classification and region availability are undetermined. | E5 s17, E6 gap register | Open; legal/compliance owner |

## Pillar Findings and Non-Findings

| Focus area or pillar | Disposition | Evidence IDs | Finding, non-finding, or unassessed limit | Priority |
|---|---|---|---|---|
| Operating cost: cost model visibility | finding | E3, E5 s13, E6 F4/F13 | The primary business metric includes ThaiDoc infrastructure cost, but no per-claim cost attribution exists. Without per-claim unit costs (model tokens, document pages analysed, retrieval queries, compute minutes, human minutes), the architecture cannot show its share of net cost per assessed claim. | high |
| Operating cost: fixed versus variable services | finding | E12, E16, E17 | Some candidate services carry a fixed provisioned cost whatever the claim volume, for example search service tiers or always-on landing pages and webhooks for a transactable SaaS offer (E16 requires both to run around the clock). At demo volume, fixed cost dominates unit cost. Prefer free or scale-to-zero options for the MVP and record fixed costs separately. | medium |
| Operating cost: model selection per task | finding | E3 guardrails, E5 s10 | The deterministic engine owns calculations and eligibility, so model calls are limited to extraction normalisation, evidence retrieval and drafting findings. Tiering models by task and caching by document content hash reduce redundant inference. Not measured. | medium |
| Operating cost: human cost dominates | finding | E5 s13, E6 F4 | Assessor and specialist minutes are the largest cost categories in the source framework. Architecture choices that cut human handling time, such as source-linked evidence views and complete exception packages, likely matter more than cloud unit cost. This is an inference, not a measurement. | high |
| Operating cost: Marketplace fee and billing unit | unassessed | E9, E16 | The fee example in E16 is illustrative. Account-specific fees, the processed-claim billable unit (OQ-005) and the metered-dimension design remain for the Marketplace Coach and Product Manager. | not-applicable |
| Data integrity: evidence lineage | finding | E3 CFR-003/CFR-007, AC-003/AC-004/AC-011 | Every finding and calculated amount must trace back to an immutable source document (content hash, page and region), the extraction model and version, the rule-pack version, the reference version and the human decision. No lineage data model exists yet. This is the most important design decision for data integrity. | high |
| Data integrity: immutability and revisions | finding | E3 CNFR-007, AC-004 | Corrections and reassessments must add new revisions, never overwrite earlier ones. Decision records should be append-only. Storage needs versioned or immutable source documents and transactional integrity for assessment and decision records, which favours a relational store. | high |
| Data integrity: non-deterministic output validation | finding | E3 CFR-010, guardrails | Model outputs need schema validation, cross-document reconciliation (invoice totals against line items) and confidence handling before they reach the deterministic engine. A validation failure must leave the claim unresolved (fail closed), not drop the field silently. | high |
| Data integrity: untrusted document content | finding | E3 guardrails | Instructions embedded in uploaded documents or retrieved text must be treated as data. Model prompts must not have tool access that can change decision state. No prompt-injection test has been run. Escalate to Security Planner and RAI Planner. | high |
| Data integrity: reference and rule versioning | finding | E5 s5.1/s5.3, E6 F7/F12 | Policy rules, tariffs and clinical pathways must be versioned with effective dates and provenance. Contracted tariffs take precedence over public references. Retrieval through Foundry IQ (E12) can cite sources, but a citation does not prove the rule's applicability. Rule applicability stays deterministic. | medium |
| Reliability | finding (summary) | E3 CNFR-001, AC-014 | A dependency failure (OCR, model, retrieval, database) must leave the claim unresolved with a recovery path. Idempotent processing steps and retry with backoff are recommended. No availability or recovery objective exists (OQ-008). | medium |
| Security | unassessed (escalated) | E3 CNFR-002, AC-015 | Identity, the permission matrix, secrets, network isolation and cross-tenant agent access are escalated to Security Planner. This review records only that authorization must be enforced in the API, not in the UI or agent prompts. | high |
| Performance efficiency | unassessed | E3 Performance: Open | No latency, volume or file-size targets exist. Out of scope for the confirmed focus areas. | low |
| Operational excellence | finding (summary) | E3 Operational Readiness | OpenTelemetry-aligned instrumentation with bounded dimensions and model and rule version tagging is needed to support both the cost and integrity focus areas. No owner exists. | medium |
| Privacy, RAI, accessibility | unassessed (escalated) | E3 CNFR-003/CNFR-005, E10 | These are routed to their specialist planners. Nothing in this review constitutes specialist signoff. | high |

## Options, Drivers, Trade-Offs, and Research Recommendation

### Decision Drivers

* Lowest credible net cost per assessed claim, counting cloud, model and human effort.
* Complete, tamper-evident lineage from source evidence to the simulated decision.
* Fail-closed behaviour: an unresolved or failed step never becomes an approval.
* MVP feasibility within the proposed five-day window (unvalidated) and a small team.
* Optionality for later Marketplace (SaaS or Managed Application) and companion-agent routes without rework.

### Candidate Options

| Option | Benefits | Trade-offs | Evidence IDs | Current disposition |
|---|---|---|---|---|
| D1-A Relational store (for example Azure SQL Database or Azure Database for PostgreSQL) for claims, assessments, revisions and decisions, with Blob Storage for source documents | Transactional integrity, joins for lineage queries, mature constraint enforcement | Schema changes need migrations; less flexible for varied extraction payloads (JSON columns can mitigate) | E3 CNFR-007 | viable; leading for data integrity |
| D1-B Document database (for example Azure Cosmos DB) | Flexible extraction payloads, elastic scale | Weaker cross-entity transactional guarantees; lineage joins move into application code; may cost more at low steady volume | E3 | viable; not leading |
| D2-A Deterministic rules as versioned code or data inside the claims service | Simple, testable, cheap, auditable | Rule authoring needs engineers; no business-user rule editor | E5 s10 | viable; leading for MVP |
| D2-B External business rules engine or product | Business-user authoring, built-in versioning | Licensing cost, integration effort, more to learn within five days | E5 s5.6 | deferred |
| D3-A Workflow orchestration with durable workflows (for example Durable Functions or a container-hosted workflow) | Explicit state machine, retries, checkpoints, cheap at low volume | Agentic flexibility is limited to defined steps | E3 CFR-010 | viable; leading for MVP |
| D3-B Agent-led orchestration (for example Foundry Agent Service) | Flexible investigation of evidence gaps | Harder to guarantee deterministic sequencing and fail-closed behaviour; higher model cost per claim; needs strict tool scoping | E5 s10, E12 | viable for bounded investigation sub-steps only |
| D4-A Retrieval over policy and clinical references through Foundry IQ knowledge bases | Citations, permission-aware retrieval, shared knowledge base for a later agent | Service tier cost; some features in preview; LLM query planning adds tokens; separate network boundaries | E12 | viable; verify tier cost and GA status |
| D4-B Direct lookups against versioned reference tables, no semantic retrieval | Cheapest, fully deterministic | Weak at free-text clinical justification matching | E3 | viable for tariffs and rules; complements D4-A |

### Research Recommendation

* Recommendation: no rpi-research run was performed. The local-evidence direction is D1-A + D2-A + D3-A for the MVP backbone, with D4-B for tariffs and rules and D4-A optional for clinical and policy text retrieval.
* Evidence IDs: E3, E5, E12, E18
* Confidence: medium for the direction; low for cost and feasibility, because no prices, team capacity or benchmarks were gathered.
* Rejected-alternative rationale: D3-B as the primary orchestrator is not recommended because deterministic sequencing and fail-closed guarantees are harder to show. D2-B is deferred for licensing and time cost.
* Unresolved trade-offs: hosting compute (App Service compared with Container Apps), PostgreSQL compared with Azure SQL, Foundry IQ tier, model family and region. These need current pricing and region evidence through rpi-research before an ADR.

## Reviewer Disposition

| Recommendation or field | Disposition | Rationale | Decision owner |
|---|---|---|---|
| Relational system of record plus immutable document store (D1-A) | deferred | Proposed; needs the owner's decision and current pricing | Unassigned technical owner |
| Deterministic rules in-service (D2-A) | deferred | Proposed; aligns with E5 s10 | Unassigned technical owner and insurer rule owner |
| Workflow-first orchestration (D3-A) | deferred | Proposed; aligns with fail-closed requirement | Unassigned technical owner |
| Foundry IQ for reference retrieval (D4-A) | deferred | Needs tier cost, GA status and network design verification | Unassigned technical owner |
| Per-claim cost attribution telemetry | deferred | Proposed; metric names not yet approved (OQ-011) | Unassigned product and technical owner |

## Recommendations and Priorities

| Priority | Recommendation | Evidence IDs | Owner | Next action |
|---|---|---|---|---|
| high | Define a lineage data model (source document hash, page/region anchors, extraction run, model version, rule-pack version, reference version, revision chain, human decision identity) before P02 begins | E3 CFR-003/CFR-007 | Technical owner (unassigned) | Draft entity list in the P01 service contract |
| high | Make every processing step idempotent and fail closed. Any unresolved validation or dependency failure sets the claim to an unresolved state, and only the deterministic engine can set simulated approval | E3 CFR-005/CFR-010 | Technical owner | Encode as P04 acceptance tests AC-010, AC-014 |
| high | Instrument per-claim unit-cost signals (document pages, model tokens by task, retrieval calls, compute duration, human active minutes) using bounded, non-sensitive attributes | E3 Success Metrics, AC-017 | Product and technical owners | Agree metric contract (OQ-011) |
| high | Escalate identity, cross-tenant access, prompt injection and data residency to Security Planner, Privacy Planner and RAI Planner | E3, E10 | Facilitator | Run the specialist planners with this record |
| medium | Treat model output as untrusted: validate it against a schema, reconcile it across documents, and keep model tools read-only | E3 guardrails | Technical owner | P02/P03 design |
| medium | Use free, consumption or scale-to-zero tiers for the MVP and record fixed costs separately from per-claim variable cost | E12, E16 | Technical owner | Confirm with current pricing |
| medium | Run a Thai-English extraction accuracy evaluation on synthetic fixtures before relying on extracted values | E18, E3 AC-003 | Evaluation owner | P02 exit check |
| low | Defer Fabric IQ, Work IQ and Web IQ for the MVP. Revisit Fabric IQ for OP10 analytics after the MVP | E11, E13, E14 | Product owner | Revisit at P06 |

## Escalations and Human Decision Owners

| Escalation | Why human judgment is required | Decision owner | Required evidence or action |
|---|---|---|---|
| Delegated authority rules and limits for Scenario A | Simulated approval logic needs insurer-defined rules; must not be invented | Insurer claims or policy authority (unassigned) | Approved sample rules and limits (OQ-004) |
| Data residency, PDPA sensitive-data processing, OIC outsourcing | Regulatory interpretation; affects region, the SaaS versus Managed Application choice and tenancy | Legal, compliance and privacy (unassigned) | Qualified applicability assessment |
| SaaS versus Managed Application offer model | Commercial, operational-liability and data-control trade-off | Product owner, finance, Marketplace Coach | Shared monetization plan; current Partner Center guidance |
| Companion Microsoft 365 Copilot agent | Unvalidated user need; medical data would enter Microsoft 365 surfaces | Product owner, privacy owner | User evidence; privacy review |
| Cloud budget and model choice | Cost sensitivity unknown | Product owner and finance | Budget envelope; current pricing |

## ADR Links

| Significant decision | ADR path | Status | Authority note |
|---|---|---|---|
| System of record and evidence store (D1) | docs/decisions/2026-11-30-claims-system-of-record.md (not created) | planned | The ADR and its human decision owner remain authoritative. |
| Deterministic rules placement (D2) | docs/decisions/2026-11-30-deterministic-rules-engine.md (not created) | planned | The ADR and its human decision owner remain authoritative. |
| Orchestration model (D3) | docs/decisions/2026-11-30-assessment-orchestration.md (not created) | planned | The ADR and its human decision owner remain authoritative. |
| Reference retrieval approach (D4) | docs/decisions/2026-11-30-reference-retrieval.md (not created) | planned | The ADR and its human decision owner remain authoritative. |
| Marketplace offer model | docs/decisions/2026-11-30-marketplace-offer-model.md (not created) | planned | The ADR and its human decision owner remain authoritative. |

No ADRs were created because no decision has been accepted by an owner. docs/decisions/ does not exist yet. Use ADR Creator with this record as the starting evidence.

## Limits and Unassessed Areas

* No implementation plan or experience draft exists. Phase alignment rests on the PRD first slice and the project context's five-day proposal (user-confirmed substitution).
* There is no infrastructure source, so diagrams are conceptual, not parsed from IaC.
* No current Azure pricing, Thailand region availability, model availability by region or Web IQ documentation was retrieved. Cost statements are qualitative.
* Security, privacy, responsible AI and accessibility are unassessed here and escalated.
* Performance efficiency is unassessed because no targets exist.
* All Microsoft Learn facts were retrieved 2026-11-30 and are volatile. Partner Center remains authoritative for account-specific facts.
* This record is assistive analysis. It is not architecture approval, feasibility validation or specialist signoff.

Related artifacts:

* Architecture notes: .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-notes.md
* Architecture design plan: .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md
