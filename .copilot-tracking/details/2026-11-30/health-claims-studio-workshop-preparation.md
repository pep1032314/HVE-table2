<!-- markdownlint-disable-file -->

# Health Claims Studio Workshop Preparation for Codex

Date: 2026-11-30, Asia/Bangkok

Status: Preparation drafted. Role exercises have not started. Human review remains pending.

## Execution approach

Codex can read the repository's agent and skill instructions and produce comparable local workshop artifacts. This is an adaptation of the workshop's execution host, not a claim that Copilot agents or their permission configuration are running here. Preserve the current artifact contracts, evidence labels, state requirements, quality reviews, and human decision rights.

Preparation consists of this guide and the shared session context:

.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md

The current user request authorizes preparation. It does not start a full automatic RPI session, approve requirements, select an implementation stack, or authorize application development.

## Instruction loading before each role

1. Read the shared session context and recover any existing artifacts for the requested role. Search .copilot-tracking/ explicitly with ignored files included; do not select a session merely because it is the newest.
2. Read .github/copilot-instructions.md and applicable .github/instructions/ files. For Markdown, load hve-core/markdown.instructions.md and hve-core/writing-style.instructions.md; shared/hve-core-location.instructions.md applies throughout.
3. For tracking writes, load hve-core/copilot-tracking-location.instructions.md and any matching hve-core/copilot-tracking.instructions.md rules. Apply hve-core/licensing-posture.instructions.md to tracking content.
4. Read the selected .github/agents/ definition. Resolve its named skills from the repository, read the active skill section and required references/templates, and preserve its stop conditions. Frontmatter does not automatically load dependencies or grant tools in this host.
5. Check actual tool availability. When a contract requires an unavailable capability, stop only that dependent step and record the limit. Do not pretend a missing tool or reviewer ran.
6. Produce one requested stage, report its exact artifact paths, and identify unresolved material questions. Keep required human-review checkboxes unchecked.

This preparation locates dependencies; it does not pre-activate every agent or replace their full instructions. Reload phase instructions at execution and after context loss.

## Current capability assessment

| Workshop capability | Approach here | Current limit |
|---|---|---|
| Agent picker and slash commands | Read and apply the named agent and phase skill explicitly; ordinary user requests can name a role | Copilot UI and command registration are not present |
| Read and write project artifacts | Local file and shell tools | Respect workspace permissions and preserve existing work |
| BRD/PRD quality reviewer | Use the repository reviewer definition and required payload contract when its lifecycle reaches review | Review has not run; an agent review cannot supply human signoff |
| UX journeys and screen structure | Repository UX asset modes and local Markdown output | Generated design does not establish observed user research |
| Mermaid architecture | Repository architecture-diagrams skill and local source | Rendering and deployment are separate verification steps |
| GitHub/ADO/Jira planning | Workshop Markdown-only backlog fallback | No tracker read/write connector is exposed; authenticated CLI access has not been checked |
| Figma/FigJam or Mural | Keep local assets and any supplied design references | No corresponding connector is exposed; no destination write is prepared |
| Azure and Marketplace | Local readiness plans and explicit validation gaps | No tenant, subscription, Partner Center, deployment, or certification access has been verified |
| Current external facts | Cite verified source material when lookup becomes available | No web or Microsoft Docs connector is exposed; do not invent current service, pricing, clinical, regulatory, or publishing facts |

Functional Planner is specifically tracker-dependent: its named dependencies and read-only field/type discovery must resolve before claiming its formal workflow completed. Its terminal permission is limited to the Jira read surface. Do not use a general CLI as a workaround for that agent. The Markdown-only workshop backlog is a separate fallback allowed by the solution guide, not a validated tracker handoff.

## Role sequence and deliverables

### 1. SME: domain context and evidence

Use .github/agents/hve-core/rpi-agent.agent.md with .github/skills/rpi/rpi-research/SKILL.md when the research exercise starts. Load the research references and output template required by that skill.

Build one primary research artifact from the current canvas and project summary. Capture claims actors, cashless inpatient discharge workflow, evidence requirements, assessment dimensions, proposed safeguards, and missing business rules. Preserve the distinction between confirmed product intent and unvalidated business/clinical claims. Record accountable roles where known and names as unassigned when unknown.

Expected primary output: .copilot-tracking/research/2026-11-30/health-claims-studio-research.md if started on this date; otherwise use the phase contract's actual execution date. Use the aligned .copilot-tracking/research/workshop-input/leancanvas.md as a derived session input and keep it consistent with its workshop product-direction source.

First material inputs to resolve are representative policy rules, permissible document/reference sources, human decision owners, and baseline operating costs. Missing inputs do not prevent an explicitly limited context draft; they do prevent claims of validated rules or production readiness.

### 2. Product Manager: business and product definition

Use .github/agents/project-planning/brd-builder.agent.md and .github/agents/project-planning/prd-builder.agent.md. Both depend on .github/skills/project-planning/requirements-author/SKILL.md and their applicable phase references, templates, shared safety skills, and quality reviewers.

Prepare the business objective, stakeholders, scope, user requirements, acceptance criteria, measurement hypotheses, exceptions, and traceability. Do not turn proposed metric targets into achieved results or insurer-approved release criteria. Named stakeholders and signoff authorities must be resolved before the corresponding lifecycle gate exits.

The current builder contracts place documents in docs/project-planning/ and state in .copilot-tracking/brd-sessions/ or .copilot-tracking/prd-sessions/. Follow those specific contracts rather than the workshop overview's simplified folder examples. Create each builder's document/state pair together. A governed BRD-to-PRD handoff is produced only after its required quality and human approval evidence exists.

If upstream governance is incomplete, record the dependency and retain drafts; do not claim a formal BRD handoff was consumed or a final PRD was approved.

### 3. Designer: evidence-labelled experience

Use .github/agents/project-planning/ux-ui-designer.agent.md and .github/skills/design-thinking/ux-artifacts/SKILL.md. Start with one explicit asset route, proposed as map-journey for project health-claims-studio and subject cashless-inpatient-discharge, consuming the SME artifact and available requirements as explicit sources.

Expected first asset: .copilot-tracking/ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md

Later explicitly requested routes can describe the claims queue, intake, workbench, and report, or prepare engineering handoff. Preserve Observed, Reported, Assumed, and Unresolved labels. User interviews and usability testing have not occurred. Accessibility and responsible AI checks use their owning capabilities; do not claim specialist signoff from generated screen descriptions.

### 4. Product Manager: delivery plan and backlog

After the initial experience and requirements are available, use the RPI planning skill for a narrow delivery plan. Distinguish simulated approval from live authority and retain the five-day schedule as a proposal until feasibility and capacity are assessed.

Expected plan root: .copilot-tracking/plans/

With current tools, prepare the workshop's system-neutral Markdown backlog under .copilot-tracking/github-issues/ with requirement references, acceptance criteria, owner, priority, dependencies, target system, state, and external ID. Keep external IDs empty and platform-specific fields unverified. Do not report duplicate checks or tracker validation as completed.

For a later formal tracker handoff, load .github/agents/project-planning/functional-planner.agent.md and its named dependencies, resolve the target repository/platform, and satisfy read-only discovery before finalizing the platform plan.

### 5. Engineer: architecture and feasibility

Use .github/agents/project-planning/system-architecture-reviewer.agent.md. Confirm its two or three review focus areas before evaluation; proposed areas for discussion are approval/control boundaries, assessment data integrity, and operating cost.

Load .github/skills/project-planning/architecture-review/SKILL.md for the canonical review record and .github/skills/hve-core/architecture-diagrams/SKILL.md before diagram authoring. Use the security, privacy, responsible AI, and accessibility agent definitions when their specialist scopes are invoked.

Expected outputs are architecture notes and Mermaid source under .copilot-tracking/details/, plus the canonical review record under .copilot-tracking/reviews/architecture/. Map components to requirements and show uncertainty, exception routing, authorization, evidence lineage, and failure handling. Keep unverified services, integrations, costs, and capacity as open decisions. Do not provision resources during the role exercise.

### 6. Team: integrate and prepare follow-up

Follow docs/getting-started/partner-workshop-solution.md to reconcile terminology and trace context to requirements, experience, architecture, backlog, tests, and publication gates. Record gaps and owners under .copilot-tracking/details/ without manufacturing approval.

Follow docs/getting-started/partner-workshop-publishing.md for commercial/publication readiness only when that stage is requested. Microsoft Marketplace Coach and Copilot Agent Store Coach require current-source and account-specific verification. Assess whether a companion Copilot experience serves this product's users before assuming one is part of the solution.

Follow docs/getting-started/partner-workshop-implementation.md when implementation is requested. The approved first task, applicable human review, implementation repository, technology choices, and validation commands must be established first. Keep executable product work outside .copilot-tracking/; preserve design and review evidence there.

## Completion checks for each requested stage

* Source paths and required instruction/template dependencies resolve.
* Artifact format, state, and output paths match the active workflow contract.
* Claims retain evidence or explicit assumption/proposal labels.
* Traceability gaps, unavailable tools, and unresolved decisions remain visible.
* Required reviewers actually run before their quality gates are reported as passed.
* Only humans supply human approval or check human-review items.
* Verify only the files and outputs changed; do not claim unrun tests, deployment, usability research, or publication.

## Starting request

Ask Codex: "Run the SME track for Health Claims Studio using the prepared session context. Produce the context/research draft and identify the domain evidence gaps. Do not advance to implementation."

This request would start the SME exercise only. No role exercise, final approval, or automatic phase progression is implied by saving this preparation.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
