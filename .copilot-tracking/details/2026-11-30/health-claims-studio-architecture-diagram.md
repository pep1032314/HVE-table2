<!-- markdownlint-disable-file -->

# Health Claims Studio Architecture Diagram

| Field | Value |
|---|---|
| Session | health-claims-studio |
| Date | 2026-11-30 (Asia/Bangkok) |
| Status | Draft for human review. **Conceptual** diagram: no infrastructure source exists and nothing is provisioned or deployed |
| Format | Mermaid (from .copilot-tracking/architecture-diagrams/state.json) |
| Orchestration variant | **D3-B agent-led orchestration**, selected by the user on 2026-11-30 for this diagram. It is not yet an accepted ADR |
| Linked from | .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-notes.md |

## Sources

| Source | Path | State |
|---|---|---|
| Session context | .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md | Human review pending |
| Architecture notes | .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-notes.md | Draft |
| Architecture design plan (components C1-C15, trust boundaries) | .copilot-tracking/details/2026-11-30/health-claims-studio-architecture-design-plan.md | Draft |
| Architecture Review Record (option D3-B) | .copilot-tracking/reviews/architecture/2026-11-30/health-claims-studio-architecture-review.md | Draft |
| Requirements | .copilot-tracking/prd-sessions/health-claims-studio-prd.md | Unapproved PRD draft |
| Implementation plan | Missing (.copilot-tracking/plans/ does not exist) | Substituted with the PRD first slice (user-confirmed) |
| Experience draft | Missing | Substituted with the PRD's six experience surfaces (user-confirmed) |

## Health Claims Studio Architecture

```mermaid
flowchart TB
    subgraph users["Users: workforce identities. Roles from PRD; permission matrix Open"]
        assessor["Claims Assessor"]
        specialist["Medical Specialist"]
        opsmgr["Claims Operations Manager"]
        govrev["Policy / Governance Reviewer"]
    end

    hospital["Hospital Billing Contributor<br/>ASSUMPTION: role and channel Open"]

    subgraph sources["Workshop data sources: synthetic or public only, not yet supplied"]
        fixtures["Synthetic claim packages<br/>invoice, discharge summary, policy<br/>scenarios A-D"]
        refs["Sample policy rules and rates<br/>SME-approved clinical pathway"]
    end

    entra["Microsoft Entra ID"]

    subgraph m365["Microsoft 365 customer tenant: post-MVP, optional, user need unvalidated"]
        agent["C15 Companion Copilot Agent<br/>declarative agent + API plugin, read-only"]
    end

    subgraph azure["Azure resource group: Health Claims Studio. Proposed; region and tenancy Open"]
        subgraph appTier["Application tier"]
            subgraph web["C1 Studio Web App"]
                queue["Claims Queue"]
                intake["Claims Intake"]
                workbench["Assessment Workbench"]
                exceptions["Exception Workbench"]
                report["Claims Assessment Report"]
                dashboard["Operations Dashboard<br/>estimates labelled"]
            end
            api["C2 Claims Service Gateway API<br/>authorization enforced here"]
            orch["C3 Agent-led Assessment Orchestrator<br/>D3-B; CANDIDATE: Foundry Agent Service<br/>strictly scoped tools, no decision authority"]
            engine["C7 Deterministic Claims Engine<br/>versioned rules; only writer of simulated approval"]
            router["C8 Exception Router<br/>scenarios B-D, missing authority"]
        end

        subgraph ai["AI services: untrusted output boundary"]
            docintel["C4 Document Intelligence<br/>Thai-English OCR and layout"]
            llm["C5 Model: Azure OpenAI<br/>model and region Open"]
            iq["C6 Foundry IQ knowledge base<br/>optional"]
        end

        subgraph data["Data: restricted"]
            sor[("C9 Claims System of Record<br/>CANDIDATE: PostgreSQL or Azure SQL")]
            blob[("C10 Immutable Evidence Store<br/>Blob, hash-addressed")]
            registry[("C11 Rule and Reference Registry<br/>effective-dated versions")]
        end

        kv["C13 Key Vault + Managed Identity"]
        mon[("C12 Azure Monitor / App Insights<br/>traces and aggregates only")]
        mkt["C14 Marketplace Fulfillment<br/>landing page + webhook, post-MVP"]
    end

    partner["Microsoft Marketplace / Partner Center<br/>post-MVP"]
    insurer["Insurer claims workflow<br/>representative handoff contract only"]

    assessor --> web
    specialist --> web
    opsmgr --> web
    govrev --> web
    hospital -.->|ASSUMPTION: submission channel Open| intake
    fixtures -->|submitted via Intake| intake

    web -->|HTTPS| api
    api -->|validate tokens and roles| entra
    api -->|store uploaded documents| blob
    api -->|read and write claims, human decisions| sor
    api -->|start assessment| orch

    orch -->|extract untrusted documents| docintel
    docintel -->|read source documents| blob
    orch -->|normalize, draft findings, plan steps| llm
    orch -.->|optional cited retrieval| iq
    iq -.->|indexes approved references| registry
    orch -->|invoke calculation and eligibility tool| engine
    orch -->|findings and state events, proposals only| sor

    refs -->|published as versioned rule packs| registry
    engine -->|read versioned rules and tariffs| registry
    engine -->|decision events| sor
    engine --> router
    router -.->|ASSUMPTION: review packages persisted| sor

    api --> kv
    orch --> kv
    api -->|traces, bounded metrics| mon
    orch -->|traces, bounded metrics| mon

    agent -.->|post-MVP API plugin, delegated auth| api
    partner -.->|post-MVP lifecycle webhook| mkt
    mkt -.->|entitlement and tenant mapping| sor
    api -.->|CFR-009 contract, no live integration| insurer

    classDef assumption stroke-dasharray: 5 5
    classDef postmvp stroke-dasharray: 3 3
    class hospital assumption
    class agent,mkt,partner,insurer,iq postmvp
```

### Legend

* `-->` data flow or dependency.
* `-.->` an optional, post-MVP or assumed link. The edge label says which.
* `[( ... )]` a data store.
* `subgraph` a documented deployment or trust boundary:
  * **Users: workforce identities.** Sign-in through Microsoft Entra ID.
  * **Azure resource group.** The proposed single deployment boundary.
  * **AI services: untrusted output boundary.** Outputs are proposals that must be validated before they reach C7 or C9.
  * **Data: restricted.** Claims, evidence and decision records.
  * **Microsoft 365 customer tenant.** The boundary for a post-MVP companion agent.
* Dashed node borders mark assumptions (`ASSUMPTION`) and post-MVP or optional components.
* `CANDIDATE` marks an Azure service that has not been selected.

### Key Relationships

* **Single entry point.** The web app and any future Copilot agent reach the system only through C2, which enforces authorization. Authorization is never enforced in the UI or in agent prompts.
* **D3-B agent-led orchestration.** C3 plans and runs the assessment steps by calling scoped tools: C4 extraction, C5 model, the optional C6 retrieval, and C7. It writes findings and state events to C9 as proposals only.
* **Decision authority stays deterministic.** Only C7 writes the simulated-approval decision event. Every other path ends in unresolved, missing-evidence or human-review (project context s10; PRD CFR-005, CFR-010).
* **Evidence lineage.** Source documents in C10 are hash-addressed and immutable. C9 stores anchors, extraction runs, rule and reference versions, decisions and human decisions (PRD CFR-003, CFR-007, CNFR-007).
* **Telemetry and audit are separate.** C12 receives traces and bounded aggregate metrics only. Decision evidence stays in C9 and C10 (PRD CNFR-003, CNFR-004, AC-017).
* **Post-MVP integrations.** The Marketplace webhook feeds C14. The companion agent uses the same API. The insurer handoff is a representative contract with no live integration.

## Assumptions and Unresolved Details

| ID | Item | Basis |
|---|---|---|
| DA-01 | **D3-B is used for this diagram only.** The review record listed D3-B as viable only for bounded investigation sub-steps, with D3-A (workflow-first) leading. Choosing D3-B means the D3 ADR must show how fail-closed behaviour, step ordering, tool scoping, model cost and prompt-injection resistance are guaranteed under agent orchestration | User selection 2026-11-30; review record |
| DA-02 | Foundry Agent Service is a candidate runtime for C3, named in the review record as an example. It is not selected | Review record D3-B |
| DA-03 | The hospital billing contributor's role and submission channel are Open. No hospital account or portal access is assumed | PRD personas |
| DA-04 | Where review packages are persisted (C9) is assumed. The design plan defines C8 as part of C3/C7 without a storage entity | Design plan C8 |
| DA-05 | Every Azure service shown is a candidate. Region, tenancy, subscription, networking (private endpoints, VNet) and hosting compute (D5) are Open, so no network topology is drawn | Design plan s9; AQ-01 |
| DA-06 | The synthetic fixtures, sample rules, rates and clinical pathway have not been supplied | Session context; PRD OQ-003 |
| DA-07 | C6, C14, C15, the Marketplace link and the insurer contract are optional or post-MVP and are outside the first slice | PRD MVP framing; architecture notes P06 |
| DA-08 | The security planning trust analysis is still at Phase 1 (unconfirmed). No security-derived components or boundaries were added | .copilot-tracking/security-plans/health-claims-studio/health-claims-studio-security-plan.md |

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
