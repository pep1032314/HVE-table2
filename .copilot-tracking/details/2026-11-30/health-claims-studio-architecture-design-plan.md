<!-- markdownlint-disable-file -->

# Health Claims Studio Architecture Design Plan

| Field | Value |
|---|---|
| Session | health-claims-studio |
| Date | 2026-11-30 (Asia/Bangkok) |
| Status | Draft for human review. Conceptual design only; nothing is provisioned, selected or approved |
| Author | System Architecture Reviewer (assistive agent, executed via OpenCode) |
| Confirmed review focus | Operating cost; assessment data integrity |
| Companion notes | .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-notes.md |
| Review record | .copilot-tracking/reviews/architecture/2026-11-30/health-claims-studio-architecture-review.md |

## 1. Purpose and Inputs

This plan describes a proposed Azure architecture for the ThaiDoc AI Health Claims representative first slice and its path to publication. It is written to be reviewed, challenged and turned into ADRs. It is not an implementation plan, and it does not authorize resource provisioning.

| Input | Path | State |
|---|---|---|
| Session context (use case, evidence boundary, output roots) | .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md | Human review pending |
| Requirements (PRD draft) | .copilot-tracking/prd-sessions/health-claims-studio-prd.md | Build-stage draft, unapproved |
| Business requirements (BRD draft) | .copilot-tracking/brd-sessions/health-claims-studio-brd.md | Discover draft, unapproved |
| Strategy | workshop/table2/project-context.md | Pending human review |
| Research | .copilot-tracking/research/2026-11-30/health-claims-studio-research.md | Human review pending |
| Implementation plan | Missing. Expected under .copilot-tracking/plans/ | Substituted with PRD first slice and the project context five-day sequence (user-confirmed) |
| Experience draft | Missing. Expected under .copilot-tracking/dt/ or .copilot-tracking/ux-artifacts/ | Substituted with the PRD's six surfaces and proposed journeys (user-confirmed) |

Labels used: **Intent** (source-stated), **Proposal** (authored here), **Assumption** (unvalidated), **Open** (missing decision or evidence).

## 2. Architecture Principles (Proposal)

1. **Fail closed.** Only the deterministic decision engine can write `simulated-approval`. Every other path, including errors, ends in `unresolved`, `missing-evidence` or `human-review`. (CFR-005, CFR-010, CNFR-001)
2. **AI proposes, rules decide, humans own adverse outcomes.** Models never hold write access to decision state. (Project context s10)
3. **Evidence first.** Every value shown or calculated traces back to an immutable source anchor and a versioned rule or reference. (CFR-003, CFR-007, CNFR-007)
4. **Append-only history.** Corrections and reassessments create new revisions. Nothing is overwritten.
5. **Cost is a first-class signal.** Each claim carries attributable unit-cost telemetry so net cost per assessed claim can be estimated. (GOAL-003)
6. **Stable service contracts, swappable models.** Business operations expose versioned contracts that do not depend on a specific model. (Project context s11)
7. **Telemetry carries no sensitive payloads.** Audit evidence and operational telemetry are separate stores with separate access. (CNFR-003, CNFR-004)

## 3. Logical Components

Names follow the project-context product hierarchy where one exists. Azure services are **candidates** to verify, not selections.

| ID | Component | Responsibility | Candidate Azure service(s) | Requirements |
|---|---|---|---|---|
| C1 | Health Claims Studio web app | The six surfaces: Queue, Intake, Assessment Workbench, Exception Workbench, Report, Ops Dashboard | Azure Static Web Apps or App Service | CFR-002, CFR-006, CFR-007, CFR-008, CNFR-005 |
| C2 | Claims Service Gateway (API) | Authenticated REST API, authorization enforcement, versioned contracts, idempotency keys | Azure Container Apps or App Service; Azure API Management optional later | CFR-009, CNFR-002, CNFR-006 |
| C3 | Assessment orchestrator | Durable, stepwise claim workflow with checkpoints, retries and fail-closed state transitions | Durable Functions or a container-hosted workflow | CFR-010, CNFR-001 |
| C4 | Document intelligence adapter | OCR and layout extraction for Thai-English invoices and discharge summaries; page and region anchors | Azure AI Document Intelligence (Thai is listed for Read/Layout; accuracy on these documents is unmeasured) | CFR-001, CFR-003 |
| C5 | Normalization and reasoning adapter | Map extracted items to categories and terminology; draft findings with citations; schema-validated output | Azure OpenAI in Foundry Models (model and region Open) | CFR-003, CFR-004, CFR-006 |
| C6 | Reference retrieval | Retrieve policy clauses and clinical pathway passages with citations | Foundry IQ knowledge base (optional for MVP); versioned tables for tariffs | CFR-004, CFR-006 |
| C7 | Autonomous Claims Engine (deterministic) | Benefit calculation, limits, deductibles, mandatory-evidence checks, delegated-authority checks, simulated decision | Code inside C2/C3 using versioned rule packs | CFR-004, CFR-005, AC-005, AC-006, AC-010 |
| C8 | Exception router | Classify scenarios B-D, build review packages, assign queues | Part of C3/C7 | CFR-006, AC-007-AC-009 |
| C9 | Claims system of record | Claims, documents metadata, extraction runs, findings, revisions, decisions, rule and reference versions | Azure Database for PostgreSQL Flexible Server or Azure SQL Database (Open) | CFR-003, CFR-007, CNFR-007 |
| C10 | Evidence store | Immutable source documents addressed by content hash; versioning or immutability policy | Azure Blob Storage | CFR-001, AC-011 |
| C11 | Knowledge and rule registry | Versioned policy rule packs, tariff tables, clinical pathway references with effective dates and provenance | Tables in C9 plus Blob for source references | CNFR-007, AC-011 |
| C12 | Observability | Traces, metrics, logs; per-claim cost signals with bounded attributes | Azure Monitor / Application Insights (OpenTelemetry) | CNFR-004, AC-017 |
| C13 | Identity and secrets | Workforce sign-in, roles, managed identities, secrets | Microsoft Entra ID, Managed Identity, Azure Key Vault | CNFR-002, AC-015 |
| C14 | Marketplace fulfillment (post-MVP) | Landing page, SaaS Fulfillment API, webhook, entitlement and tenant mapping | Container Apps or App Service; consider the SaaS Accelerator | P06 only |
| C15 | Companion Copilot agent (post-MVP, optional) | Read-only claim status and evidence questions in Microsoft 365 | Declarative agent with API plugin to C2 (route Open) | P06 only; user need unvalidated |

Out of scope for every phase: payment and settlement execution (OP09), live insurer and hospital integrations, and production authority.

## 4. Conceptual Architecture Diagram

Conceptual only. No infrastructure source exists, so nothing here was parsed from IaC. Dashed links are optional or post-MVP.

```mermaid
flowchart TB
    subgraph users["Users (workforce identities)"]
        assessor["Claims Assessor"]
        specialist["Medical Specialist"]
        opsmgr["Operations Manager"]
    end

    subgraph m365["Microsoft 365 tenant (post-MVP, optional)"]
        agent["Companion Copilot Agent"]
    end

    subgraph rg["Azure resource group: Health Claims Studio (proposed)"]
        web["C1 Studio Web App"]
        api["C2 Claims Service Gateway API"]
        orch["C3 Assessment Orchestrator"]
        engine["C7 Deterministic Claims Engine"]
        router["C8 Exception Router"]
        subgraph ai["AI services (untrusted output boundary)"]
            docintel["C4 Document Intelligence"]
            llm["C5 Model: normalize and draft"]
            iq["C6 Foundry IQ knowledge base"]
        end
        subgraph data["Data (restricted)"]
            sor[("C9 Claims System of Record")]
            blob[("C10 Immutable Evidence Store")]
            registry[("C11 Rule and Reference Registry")]
        end
        kv["C13 Key Vault and Managed Identity"]
        mon[("C12 Monitor and App Insights")]
        mkt["C14 Marketplace Fulfillment"]
    end

    entra["Microsoft Entra ID"]
    partner["Microsoft Marketplace / Partner Center"]

    assessor --> web
    specialist --> web
    opsmgr --> web
    web --> api
    api --> entra
    api --> orch
    orch --> docintel
    orch --> llm
    orch -. optional .-> iq
    orch --> engine
    engine --> router
    engine --> registry
    orch --> sor
    api --> sor
    api --> blob
    docintel --> blob
    iq -. indexes .-> registry
    api --> kv
    orch --> kv
    api --> mon
    orch --> mon
    agent -. post-MVP API plugin .-> api
    partner -. post-MVP webhook .-> mkt
    mkt -. entitlement .-> sor
```

### Legend

`-->` data flow or dependency; `-. label .->` optional or post-MVP link; `[(...)]` data store; `subgraph` marks a deployment or trust boundary. The "AI services" boundary marks outputs that must be validated before they reach C7.

### Key Relationships

* Only C7 writes simulated decisions. C4, C5 and C6 return proposals that C3 validates and persists as findings.
* All user and agent traffic enters through C2, where authorization is enforced. The agent and the web app share the same API and permission checks.
* Source documents in C10 are immutable and hash-addressed. C9 stores anchors (hash, page, region) rather than copies.
* C12 receives traces and aggregate metrics only. Decision evidence stays in C9 and C10.

## 5. Claim State Model (Proposal)

```mermaid
stateDiagram-v2
    [*] --> received
    received --> missing_evidence: completeness check fails
    received --> extracting: completeness check passes
    missing_evidence --> received: evidence added (new revision)
    extracting --> unresolved: extraction or validation failure
    extracting --> assessing
    assessing --> unresolved: dependency or reference failure
    assessing --> human_review: scenario B, C or D or authority absent
    assessing --> simulated_approval: C7 rules and authority satisfied
    human_review --> assessing: reassess after clarification
    human_review --> human_decided
    unresolved --> received: retry or recovery
    simulated_approval --> [*]
    human_decided --> [*]
```

Rule: only the `assessing -> simulated_approval` transition can produce an approval, and only C7 can make it. Every transition writes an append-only state event with actor, reason and versions.

## 6. Data Integrity Design: Lineage Model (Proposal)

Minimum entities for the system of record (C9). Field lists are indicative and need owner review.

| Entity | Key contents | Integrity rule |
|---|---|---|
| Claim | claim id (synthetic), scenario label, current state, tenant id | State changes only via state events |
| SourceDocument | content hash (SHA-256), type, page count, blob URI, upload actor, received at | Immutable; the hash is verified on read |
| ExtractionRun | document hash, service and model version, run id, started/ended, status | One run per attempt; never edited |
| ExtractedItem | run id, field or line item, value, confidence, anchor (page, bounding region) | Read-only after creation |
| Correction | item id, prior value, new value, reason, actor, timestamp | Creates a new revision; the original remains |
| Finding | claim revision, category (coverage, cost, clinical, billing, completeness), text, cited anchors, cited reference versions, producer (model or rule) | Model-produced findings are flagged as proposals |
| RulePack / ReferenceVersion | id, semantic version, effective from/to, source provenance, approver (Open) | Immutable once published; new version for every change |
| Calculation | claim revision, rule-pack version, inputs (item ids), outputs, formula trace | Reproducible from its inputs |
| DecisionEvent | claim revision, outcome (simulated-approval, human-review, unresolved), engine version, authority check results, actor | Append-only; carries an explicit simulation label |
| HumanDecision | reviewer identity, role, decision, rationale, evidence viewed | Append-only |

Integrity controls (Proposal):

* Validate model output against JSON Schema before persisting it. A schema failure moves the claim to `unresolved`.
* Reconcile across documents: invoice line items must sum to the invoice total, admission and discharge dates must be consistent across documents, and Buddhist Era and Gregorian dates must be normalized explicitly with the original preserved.
* Store and compare content hashes to detect duplicate submissions (OP01).
* Make each orchestrator step idempotent with an idempotency key, so a retry cannot create a duplicate decision.
* Optional: hash-chain DecisionEvents per claim for tamper evidence. Ledger or immutable features vary by database. Verify them before relying on any.

## 7. Operating Cost Design (Proposal)

### Per-claim cost attribution signals

Emit these as metrics with bounded attributes (scenario, step, model tier, outcome). Never use claim IDs or patient data as dimensions (PRD AC-017). Store the per-claim totals in C9 with the claim for reporting.

| Signal | Unit | Source |
|---|---|---|
| Document pages analysed | 1 | C4 |
| Model input and output tokens by task | 1 | C5, C6 query planning |
| Retrieval queries | 1 | C6 |
| Orchestrator step duration | s | C3 |
| Human active handling time (assessor, specialist) | s | C1 interaction events (measurement protocol Open) |
| Rework events (corrections, reassessments) | 1 | C9 |

The Ops Dashboard (CFR-008) labels any derived cost as **estimated** with its population, period and pricing assumptions.

### Cost levers

| Lever | Expected effect | Trade-off |
|---|---|---|
| Deterministic rules for all calculations | Removes model cost from the highest-volume logic | Rule authoring effort |
| Model tiering (small model for normalization, larger only for clinical drafting) | Lower token cost per claim | Quality must be evaluated per task |
| Cache results by document hash and model version | Avoids re-extraction on retries and reassessment | Cache invalidation on model upgrade |
| Scale-to-zero or consumption hosting for MVP | Near-zero idle cost | Cold-start latency |
| Defer Foundry IQ until free-text retrieval is proven necessary | Avoids a fixed search tier | Weaker clinical evidence matching |
| Better exception packages | Fewer specialist minutes per referral, the largest cost category | Design and UX effort |

No prices are stated. Get current Azure pricing for the selected region before any estimate, and record its source and date.

## 8. Phased Delivery Alignment

The phases are **proposals** derived from the project context five-day sequence and the PRD first slice. P06 is post-MVP. The detail for each phase is in the architecture notes.

| Phase | Proposed scope | Components introduced | Exit evidence (proposed) |
|---|---|---|---|
| P01 Data model, synthetic data, contracts | Lineage schema, state model, API contracts, synthetic fixtures A-D | C2 (skeleton), C9, C10, C11, C13 | Contract review; fixtures approved by SME (Open) |
| P02 Document intelligence and extraction | Intake, completeness, OCR/layout, anchors, validation | C1 Intake/Queue, C3, C4, C5 | AC-001, AC-002, AC-003; Thai-English accuracy measured on fixtures |
| P03 Policy, cost, clinical assessment | Normalization, rule packs, tariff lookups, clinical reference retrieval, findings | C5, C6 (optional), C7 calculations, C11 | AC-005, AC-004; citations present |
| P04 Governed simulation and exceptions | Authority checks, simulated approval, exception routing, fail-closed paths | C7 decision, C8, C1 Exception Workbench | AC-006-AC-010, AC-014, AC-015 |
| P05 Integrated workbench, APIs, evaluation, demo | Report, Ops Dashboard, telemetry, evaluation run | C1 Report/Dashboard, C12 | AC-011, AC-012, AC-013, AC-016, AC-017 |
| P06 Publication readiness (post-MVP) | Offer model decision, multi-tenancy, fulfillment, optional agent | C14, C15, tenancy hardening | Marketplace and Agent Store plans under .copilot-tracking/details/ |

## 9. Decisions Needed (ADR Candidates)

| ID | Decision | Leading option (Proposal) | Blocking evidence |
|---|---|---|---|
| D1 | System of record | Relational store plus immutable Blob evidence | Owner choice between PostgreSQL and Azure SQL; pricing |
| D2 | Rules placement | Versioned rule packs in-service | Insurer rule owner; sample rules |
| D3 | Orchestration | Durable workflow; agents only for bounded sub-steps | Team skills |
| D4 | Reference retrieval | Deterministic tables for tariffs; Foundry IQ optional for clinical and policy text | Tier cost; GA status of needed features; network design |
| D5 | Hosting compute | Container Apps or App Service | Pricing, team familiarity |
| D6 | Region and residency | Open | Legal, PDPA and region availability for each service |
| D7 | Marketplace offer model | SaaS (publisher-hosted) leading; Managed Application as alternative | Data control, residency, operations liability, monetization plan |
| D8 | Companion Copilot agent | Deferred | Validated user need; privacy review |

Use ADR Creator with the review record as its source to draft each of these.

## 10. Open Questions

| ID | Question | Owner (role, unassigned) |
|---|---|---|
| AQ-01 | Which Azure region(s), and is in-country processing required for claims and clinical data? | Legal, compliance, privacy |
| AQ-02 | Which model families are approved and available in that region? | Technical owner |
| AQ-03 | What is the cloud budget envelope for the MVP and for the evaluation run? | Product owner, finance |
| AQ-04 | What team size and skills are available (affects D3 and D5)? | Facilitator |
| AQ-05 | Is multi-tenancy needed before the first insurer pilot, or is single-tenant per insurer acceptable? | Product owner |
| AQ-06 | How is human active handling time measured without intrusive tracking? | Product owner, privacy |
| AQ-07 | What retention and deletion rules apply to synthetic and, later, real evidence? | Privacy, legal |
| AQ-08 | Which SME approves the synthetic fixtures and the expected outcomes? | SME lead |

PRD open questions OQ-001 to OQ-011 also apply. This plan does not resolve them.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
