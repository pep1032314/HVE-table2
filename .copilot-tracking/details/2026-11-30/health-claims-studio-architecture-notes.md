<!-- markdownlint-disable-file -->

# Health Claims Studio Architecture Notes

| Field | Value |
|---|---|
| Session | health-claims-studio |
| Date | 2026-11-30 (Asia/Bangkok) |
| Status | Draft for human review. Conceptual only; no resources provisioned, no stack selected, no publication started |
| Author | System Architecture Reviewer (assistive agent, executed via OpenCode) |
| Confirmed review focus | Operating cost; assessment data integrity (user-confirmed) |

## For Human Review

* **Architecture design plan:** [health-claims-studio-architecture-design-plan.md](health-claims-studio-architecture-design-plan.md) (.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md)
* **Architecture diagram (Mermaid, conceptual, D3-B agent-led orchestration variant):** [health-claims-studio-architecture-diagram.md](health-claims-studio-architecture-diagram.md) (.copilot-tracking/details/2026-11-30/health-claims-studio-architecture-diagram.md)
* **Architecture Review Record (evidence, findings, dispositions):** .copilot-tracking/reviews/architecture/2026-11-30/health-claims-studio-architecture-review.md
* **Session context:** .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md

## Inputs and Substitutions

| Expected input | Found | Handling |
|---|---|---|
| Session context | Yes, unique | Use case, evidence boundary and output roots read from it |
| Requirements | PRD draft v0.1.0 and BRD Discover draft (both unapproved) | CFR, CNFR, CCON and AC IDs referenced as candidates |
| Implementation plan | **Missing** (.copilot-tracking/plans/ does not exist) | User confirmed: phases derived from the PRD first slice and the project context five-day sequence, labelled as proposals |
| Experience draft | **Missing** (no .copilot-tracking/dt/ or ux-artifacts/) | User confirmed: the PRD's six surfaces and proposed journeys used instead |

When a real implementation plan exists, realign the phase IDs in these notes to it. Treat any mismatch as a gap, not as a silent rewrite.

### Use case and evidence boundary (from session context)

* A representative, Azure-hosted demonstration of cashless inpatient discharge assessment using **synthetic** acute appendicitis/appendectomy claims (invoice, discharge summary, policy), covering scenarios A-D.
* **All approval is simulated.** No production approval, denial, medical decision or payment authority exists.
* Use synthetic or public material only. No insurer policies, tariffs, claims or clinical references have been validated.
* No external documentation lookups, Azure deployment or store submission had been performed. **Change in this session:** current Microsoft Learn pages were read on 2026-11-30 for Microsoft IQ, Foundry IQ, Fabric IQ, Work IQ, Copilot publishing, SaaS offers, Managed Applications and Document Intelligence language support. They are cited in the review record as E11-E18. No account, tenant or deployment was accessed.

## Solution Overview

The proposed backbone is workflow-first and deterministic at its core:

1. The **Studio web app** and any future agent call one **Claims Service Gateway API**, which enforces authorization.
2. A **durable assessment orchestrator** runs fixed steps: completeness, extraction, validation, normalization, assessment, decision, routing.
3. **AI services** (Document Intelligence, a model, and optionally a Foundry IQ knowledge base) return *proposals*. Their output crosses an untrusted boundary and is schema-validated before use.
4. A **deterministic claims engine** with versioned rule packs computes benefits and checks mandatory evidence and delegated authority. It is the only component that can record a *simulated approval*.
5. A **relational system of record** plus an **immutable, hash-addressed evidence store** keeps the full lineage, from source anchor to finding, calculation and decision.
6. **Per-claim unit-cost telemetry** feeds the Ops Dashboard as labelled estimates.

The component table, diagrams, state model, lineage entities and cost signals are in the [design plan](health-claims-studio-architecture-design-plan.md).

## Phase Notes

Each phase lists the solution approach, major trade-offs, cloud architecture and the relevant Well-Architected concerns. The confirmed focus areas (cost, data integrity) get full depth. The other pillars are summarized, and specialist areas are escalated.

### P01: Claims data model, synthetic data and service contracts

* **Approach:** Define the lineage schema (Claim, SourceDocument, ExtractionRun, ExtractedItem, Correction, Finding, RulePack/ReferenceVersion, Calculation, DecisionEvent, HumanDecision), the claim state machine and versioned OpenAPI contracts. Build synthetic fixtures for scenarios A-D with independently labelled expected outcomes.
* **Trade-offs:**
  * Relational compared with document store: relational favours transactional integrity and lineage joins, while a document store favours flexible extraction payloads. Leading option: relational with JSON columns for extraction payloads.
  * Designing contracts first slows Day 1 but prevents rework when the agent and Marketplace surfaces arrive.
* **Cloud architecture:** Azure Database for PostgreSQL Flexible Server or Azure SQL Database (Open), Blob Storage with versioning or immutability policy for source documents, Key Vault, Managed Identity, Entra ID app registration. Single resource group, single region (region Open, see AQ-01).
* **Well-Architected:**
  * *Data integrity (focus):* Hash-addressed documents, append-only events, and immutable, effective-dated rule and reference versions (CNFR-007).
  * *Cost (focus):* Use the smallest burstable or serverless database tier for the MVP. Storage cost is negligible at fixture volume.
  * *Security (summary):* Managed identity everywhere and no keys in code. Escalate to Security Planner.
* **Assumptions and open items:** The SME who approves fixtures is unassigned (AQ-08). Rule content needs insurer input (OQ-004). Do not invent rule values.

### P02: Document intelligence and structured invoice extraction

* **Approach:** Intake uploads to Blob and checks completeness against explicit sample requirements (CFR-001). Document Intelligence Layout/Read extracts text and tables with page and region anchors. A model step maps raw lines to structured items. Output is validated against JSON Schema and reconciled across documents (line items sum to the total, dates agree, Buddhist Era and Gregorian dates are normalized with the original preserved). Any failure moves the claim to `unresolved`.
* **Trade-offs:**
  * Prebuilt layout plus a model for normalization, compared with a trained custom extraction model: prebuilt is faster to start, while a custom model may be more accurate on hospital-specific formats but needs labelled data the team does not have.
  * Caching by document hash cuts repeat cost but needs invalidation when the model version changes.
* **Cloud architecture:** Azure AI Document Intelligence (Thai is listed for printed text, and for handwritten text in v4.0 Read/Layout, per Microsoft Learn retrieved 2026-11-30). Azure OpenAI in Foundry Models for normalization (model and regional availability Open). Durable Functions or a container-hosted workflow for orchestration. Static Web Apps or App Service for the Intake and Queue surfaces.
* **Well-Architected:**
  * *Data integrity (focus):* Every ExtractedItem keeps an anchor and a confidence. Low confidence or failed reconciliation is surfaced and never dropped silently (AC-003). Corrections create revisions (AC-004).
  * *Cost (focus):* Pages analysed and tokens are the main variable costs. Use a small model tier for normalization and cache by hash.
  * *Reliability:* Make steps idempotent, retry with backoff, and fail closed on timeout (CNFR-001).
  * *Security and RAI (escalate):* Document text is untrusted input. Prompts must not grant tools that change state.
* **Assumptions and open items:** Thai-English extraction accuracy on these document types is unmeasured. Make a measured fixture run an exit check. Supported formats and file limits are Open (OQ-008).

### P03: Policy, cost and clinical evidence assessment

* **Approach:** Coverage, limits, deductibles and cost reasonableness are computed by **versioned rule packs and tariff tables** inside the deterministic engine. Contracted tariffs take precedence over public references. Clinical-evidence screening compares discharge-summary content with the SME-approved pathway. Retrieval returns cited passages, and the model drafts findings that are labelled as proposals.
* **Trade-offs:**
  * Retrieval through a **Foundry IQ knowledge base** compared with direct, deterministic lookups. Foundry IQ gives citations, permission-aware retrieval and a knowledge base a later agent could reuse. It adds a search-service cost and LLM query-planning tokens, mixes GA and preview features, and has separate inbound and outbound network boundaries. Leading option: deterministic lookups for tariffs and rules, and Foundry IQ only if free-text clinical or policy retrieval proves necessary.
  * Rules as code compared with an external rules product: code is cheapest and testable, while an external product enables business-user authoring at a licensing cost. Deferred.
* **Cloud architecture:** Rule and reference registry in the system of record, source references in Blob, optional Foundry IQ knowledge base indexing the approved policy and pathway documents.
* **Well-Architected:**
  * *Data integrity (focus):* Each Calculation records its rule-pack version, input item IDs and a formula trace, so it can be reproduced (AC-005). Each Finding cites anchors and reference versions. A citation does not prove applicability, which stays deterministic.
  * *Cost (focus):* Keep model use to drafting text. Calculations must never need a model call.
  * *Operational excellence:* Every change to a rule or reference publishes a new version. Earlier decisions keep their links (AC-011).
* **Assumptions and open items:** Sample policies, rates, the clinical pathway and their licensing are not supplied (OQ-003, OQ-009). Public schedules are not private-insurance rates.

### P04: Governed approval simulation and exception management

* **Approach:** The engine evaluates mandatory evidence and delegated-authority rules. Only when every check passes does it write a `simulated-approval` DecisionEvent with an explicit simulation label (AC-006). Scenarios B-D and any missing authority go to `human-review` with a package that contains the reason, evidence and decision needed (AC-007-AC-010). The Exception Workbench captures human decisions as append-only records.
* **Trade-offs:**
  * Workflow-first orchestration compared with agent-led orchestration. A fixed workflow guarantees ordering and fail-closed behaviour cheaply. Agents add flexibility for investigating evidence gaps, but they raise model cost and make the guarantees harder to show. Leading option: workflow-first, with agents limited to bounded, read-only investigation sub-steps if they are used at all.
  * Strict fail-closed rules raise the human-review rate, which costs specialist time, but they prevent incorrect simulated approvals. This trade-off belongs to the business owner.
* **Cloud architecture:** Engine and router inside the API or orchestrator. Role-based authorization in the API (CNFR-002, AC-015). No external decision service.
* **Well-Architected:**
  * *Data integrity (focus):* DecisionEvents are append-only and can optionally be hash-chained per claim. Every decision records the engine, rule and reference versions. Retries are idempotent, so they cannot create a second decision.
  * *Cost (focus):* Exception-package completeness is the main lever on specialist minutes, the largest cost category in the source framework (inference, not measured).
  * *Reliability:* Any dependency failure means `unresolved` plus a recovery path (AC-014).
  * *Security and RAI (escalate):* No model can grant itself authority. Authority rules are data that only an authorized role can change.
* **Assumptions and open items:** Delegation rules, limits and reviewer ownership are Open (OQ-004, OQ-001). Do not invent thresholds.

### P05: Integrated workbench, service APIs, evaluation and demonstration

* **Approach:** Finish the Assessment Report (assessed items, calculations, decision status, rule versions, review history) and the Ops Dashboard. The dashboard shows estimated cost per assessed claim with its population, period and pricing assumptions (AC-012). Run an evaluation over the synthetic set and compare against independently labelled expected outcomes. Verify telemetry against AC-017.
* **Trade-offs:** Building all six surfaces compared with a thinner set. The PRD says not every surface must be production-complete (OQ-006). A thin Ops Dashboard is acceptable if cost labels stay honest.
* **Cloud architecture:** Application Insights and Azure Monitor with OpenTelemetry. The report is read from the system of record. A representative handoff contract for a modular output (CFR-009, AC-013), with no live insurer integration.
* **Well-Architected:**
  * *Cost (focus):* Per-claim unit-cost signals (pages, tokens by task, retrieval calls, step durations, human active time, rework events) use bounded attributes. Claim IDs and patient data never become metric dimensions.
  * *Data integrity (focus):* The report is rebuilt from lineage. Show "reconstructable" as a demo check (GOAL-002 traceability).
  * *Operational excellence:* Tag model, rule and engine versions on traces. Separate the audit store from telemetry (CNFR-004).
  * *Accessibility (escalate):* Keyboard and assistive-technology review (AC-016) goes to Accessibility Planner.
* **Assumptions and open items:** The metric names and the measurement protocol for human time are Open (OQ-011, AQ-06). Report estimates as estimates, never as savings.

### P06: Publication readiness (post-MVP, not part of the first slice)

* **Approach:** Choose the Marketplace offer model, add tenant isolation and fulfillment, and decide whether a companion Copilot agent serves a validated user need. Planning only. The Marketplace Coach and Copilot Agent Store Coach own the canonical plans.
* **Trade-offs and requirements:** See the next section.

## Microsoft Marketplace Publication Considerations

All facts were retrieved from Microsoft Learn on 2026-11-30 and are volatile. Partner Center is authoritative for account-specific items. PRD scope excludes Marketplace publication from the first slice, so this section only records what the architecture must leave room for.

### Offer model (Decision D7, Open)

| | Transactable SaaS (publisher-hosted) | Azure Managed Application (customer-subscription) |
|---|---|---|
| Fit with BPaaS intent | Strong: ThaiDoc runs the service and the insurer consumes outcomes | Weaker: the customer hosts, but the publisher can manage it |
| Data control and residency | Publisher holds insurer and claims data, which needs a PDPA and outsourcing assessment | Data stays in the customer's subscription, which may ease residency and outsourcing concerns |
| Pricing | Flat-rate or per-user plans; flat-rate can add metered dimensions (a candidate fit for "processed claim") | Plan price covers the **management fee only**, not software/IP, infrastructure or add-ons. Software billing needs a separate route |
| Infrastructure cost | Paid by the publisher and bundled into price | Paid by the customer in their subscription |
| Operations | One multi-tenant estate | Many customer estates; publisher management and JIT access settings are fixed once live |

**Leading option (Proposal):** transactable SaaS, because it matches the outcome-oriented service model and per-claim metering. Managed Application is the alternative if insurers require customer-controlled infrastructure. Escalate to the product owner, finance, legal and the Marketplace Coach.

### Packaging and integration expectations (SaaS route)

* Support Microsoft Entra ID SSO and Microsoft Account sign-in for buyers. Build a landing page that resolves the purchase token through the **SaaS Fulfillment APIs** and activates the subscription.
* Run a connection **webhook** for lifecycle events (change, suspend, reinstate, unsubscribe). The landing page and webhook must run 24/7, so they carry a fixed cost.
* Map subscription, tenant and plan to insurer tenant isolation in the system of record. Check entitlement on protected API calls.
* If metered: emit only approved billable events, idempotently, with reconciliation. The billable-unit definition (processed, assessed or managed exception) is Open (OQ-005).
* Consider the community-supported Commercial Marketplace SaaS Accelerator to reduce fulfillment effort.
* For a Managed Application instead: `app.zip` with `mainTemplate.json` and `createUiDefinition.json` at the root, no binaries, validated with the ARM template test toolkit, and an optional notification webhook.

### Discoverability

* Listing: name, a summary of 100 characters or less, a description, at least one 1280x720 screenshot, logos, up to three search keywords, and categories. Microsoft Learn notes a new **AI Apps and Agents** category.
* A Thai-only listing is possible if the description starts with the documented "available only in [language]" phrase. Decide the listing language (Open).
* Linked Microsoft 365 add-ins appear as one end-to-end result, and admins can deploy them together, provided a valid Graph-integrated Entra App ID is supplied.
* Screenshots must show shipping behaviour. Never present simulated approvals as live capability.

### Supportability

* Supply a support contact and website, an engineering contact, a privacy policy, terms (Standard Contract or custom; the choice is hard to reverse) and getting-started instructions.
* An operational owner, incident response, SLA and support model are all unassigned (research gap register).
* Preview audience and a separate DEV offer for testing purchase and lifecycle flows.

## Microsoft 365 Copilot Agent Store Considerations

**User need is unvalidated.** The primary users work in the Studio workbench, so a companion agent is optional and must not be assumed (workshop preparation guidance).

* **Candidate shape (Proposal):** A declarative agent with an API plugin that calls the same Claims Service Gateway, read-only first. Candidate questions: claim status, missing evidence, why a claim was escalated. No decision actions. A custom engine agent would make the publisher own models, hosting, safety and cost, which this review does not recommend for a first agent.
* **Integration expectations:** Enforce authorization and entitlement in the API, never in agent instructions. Verify the authentication scheme for the exact plugin surface (delegated user access is preferred). Responses need citations to evidence anchors and must show uncertainty and human escalation.
* **Data boundary:** Claim and medical content would surface inside customer Microsoft 365 tenants. This is a privacy and residency question that needs specialist review before any design commitment.
* **Packaging and publishing:** App package, manifest, icons and agent definition (schema versions must be verified at build time). Microsoft Learn distinguishes three routes: share for testing, publish to an organization, and publish publicly through Microsoft Marketplace via Partner Center. Even after public publication, each customer admin must install it and set availability. Tools Registry and Agent Registry are separate admin inventories.
* **Discoverability and supportability:** Listing identity must match the manifest. Write conversation starters that reflect real, implemented capabilities. Provide privacy, terms and support links, admin setup instructions, and rollback and offboarding guidance.
* **Monetization:** Reconcile with the shared monetization plan so agent access does not double-charge SaaS usage. This belongs to the Copilot Agent Store Coach.

## Microsoft IQ Assessment

Microsoft Learn (retrieved 2026-11-30) describes Microsoft IQ as an enterprise intelligence layer made of **Work IQ**, **Fabric IQ**, **Foundry IQ** and **Web IQ**.

| Capability | What it provides (per Microsoft Learn) | Relevance to Health Claims Studio | Recommendation |
|---|---|---|---|
| Foundry IQ (formerly branded Azure AI Search) | Knowledge bases over multiple sources, agentic retrieval, citations, ACL and Purview label enforcement, Entra caller identity; mix of GA and preview features | **Potentially relevant** for retrieving policy clauses and clinical pathway passages with citations (P03). It could also be shared later by a companion agent | Optional for the MVP. Evaluate cost, GA status of the needed features and network design before adopting it (Decision D4). Rule applicability stays deterministic |
| Fabric IQ | Ontology (preview), semantic models, graph, data and operations agents over OneLake | **Possibly relevant later** for OP10 post-claims analytics, cost-per-claim reporting and a shared claims ontology across insurers | Not for the MVP. Revisit after the MVP, when real volume and analytics needs exist. Ontology is in preview |
| Work IQ | Microsoft 365 work context (mail, meetings, documents, chats); needs admin consent and a usage-based billing plan | **Low relevance.** Claims evidence does not live in Microsoft 365 collaboration data, and grounding claims decisions on collaboration signals would weaken the evidence boundary | Not recommended. Revisit only if a companion agent needs assessor workload or calendar context, and only after privacy review |
| Web IQ | Fresh web context for agents | **Not appropriate** for assessment. Decisions must rest on approved, versioned references, not live web content | Exclude from the assessment path. Documentation was not reviewed in depth |

**Assumptions:** No insurer requirement for Microsoft IQ exists. Nothing here makes IQ a requirement. Product availability in the target region was not checked.

## Cross-Cutting Assumptions

* A1: Phases P01-P05 mirror the source's five-day proposal. P06 is added. The five-day estimate itself is unvalidated.
* A2: Single region, single tenant, a handful of demo users for the MVP. No scale targets exist.
* A3: Managed Azure PaaS is acceptable to the team. Budget and skills are unknown.
* A4: Synthetic fixtures for A-D will be produced and approved. None exist today.
* A5: Microsoft Learn facts cited here were current on 2026-11-30 and need rechecking before implementation.

## Open Questions and Publication Gaps (with owner roles)

| ID | Question or gap | Owner (role, unassigned) |
|---|---|---|
| AQ-01 | Region and in-country processing requirement for claims and clinical data | Legal, compliance, privacy |
| AQ-02 | Approved model families and their regional availability | Technical owner |
| AQ-03 | MVP and evaluation budget envelope | Product owner, finance |
| AQ-04 | Team size and skills | Facilitator |
| AQ-05 | Multi-tenant compared with single-tenant per insurer for the first pilot | Product owner |
| AQ-06 | Non-intrusive measurement of human active handling time | Product owner, privacy |
| AQ-07 | Retention and deletion rules | Privacy, legal |
| AQ-08 | SME approver for fixtures and expected outcomes | SME lead |
| PG-01 | SaaS compared with Managed Application offer model (D7) | Product owner, finance, Marketplace Coach |
| PG-02 | Billable unit and metered-dimension design (OQ-005) | Product owner, finance |
| PG-03 | Partner Center publisher account, legal entity, tax and payout status | Business owner |
| PG-04 | Listing language and Thai market availability | Product owner, Marketplace Coach |
| PG-05 | Support model, SLA and incident ownership | Service owner |
| PG-06 | Whether a companion Copilot agent meets a validated user need (D8) | Product owner, Designer |
| PG-07 | Agent data boundary in customer Microsoft 365 tenants | Privacy owner |
| PG-08 | Standard Contract compared with custom terms | Legal |

PRD questions OQ-001 to OQ-011 also remain open.

## Escalations and Next Steps

1. **Human review** of this file, the [design plan](health-claims-studio-architecture-design-plan.md) and the review record. Leave the checkboxes for humans.
2. **Security Planner:** identity, the permission matrix, prompt injection, cross-tenant agent access and secrets, for each phase.
3. **Privacy Planner, RAI Planner and Accessibility Planner:** for CNFR-003, the AI guardrails and CNFR-005.
4. **ADR Creator:** draft D1-D8, starting from .copilot-tracking/reviews/architecture/2026-11-30/health-claims-studio-architecture-review.md.
5. **RPI planning:** create the actual implementation plan under .copilot-tracking/plans/, then realign the phase IDs here.
6. **Arch Diagram Builder:** refine the conceptual Mermaid diagrams in the design plan once the decisions are confirmed.
7. **Marketplace Coach and Copilot Agent Store Coach:** start from PG-01 to PG-08 during the publishing session.

This document is assistive analysis. It is not architecture approval, feasibility validation, a compliance determination or specialist signoff.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
