<!-- markdownlint-disable-file -->

# Health Claims Studio Workshop Session Context

| Field | Value |
|---|---|
| Session | health-claims-studio |
| Date | 2026-11-30 |
| Time zone | Asia/Bangkok |
| Status | Draft for human review; preparation only |
| Execution host | Codex, using readable repository instructions and agent definitions |
| Current request | Prepare comparable workshop outputs and align the tracking lean canvas with the current Health Claims Studio direction |
| Current boundary | Preparation and tracking canvas alignment only; role exercises and product implementation have not started |

## Current sources and authority

1. Live user instructions establish the requested work and authorization.
2. Repository instructions and the active agent/skill contracts govern how artifacts are produced. Read applicable instructions explicitly; Copilot instruction loading and tool grants are not assumed in this host.
3. workshop/table2/health-claims-studio-lean-canvas.md establishes current product direction and identifies proposed scope and validation gaps.
4. workshop/table2/project-context.md is the aligned product summary.
5. docs/getting-started/partner-workshop.md and its setup, role-tracks, solution, publishing, and implementation guides define the workshop sequence.

The canvas and project summary are product-intent sources, not independent insurer, clinical, commercial, or user-research evidence. A disagreement between them should be recorded and resolved rather than silently blended.

## Tracking canvas

.copilot-tracking/research/workshop-input/leancanvas.md has been aligned with workshop/table2/health-claims-studio-lean-canvas.md at the user's request. It replaces the earlier mobile/web, OPD/IPD working draft and retains an unchecked human-review gate. Use it as the tracking input for this session, with the workshop canvas as its product-direction source. The two copies are not independent evidence; resolve any future discrepancy before downstream use. This synchronization does not establish human approval or new business validation.

## Product direction

* Product: ThaiDoc AI - Health Claims Studio, a Thai-first Claims Intelligence Pack on the generic ThaiDoc AI platform.
* Paying customers: insurance companies. Primary operational users: claims assessors and medical specialists.
* Primary objective: reduce net operating cost per assessed claim, including human effort, specialist review, rework, and incremental solution cost. Faster processing and fewer errors are secondary benefits.
* First workflow: cashless inpatient discharge assessment. Post-treatment reimbursement is relevant; delivery sequencing is unresolved.
* Target operating model: Level 4 autonomous operations, including qualifying approvals within insurer-approved delegated authority, with human supervision and exception handling.
* Production approval criteria, financial thresholds, permitted conditions, and actual insurer delegation remain unresolved. Payment execution is outside confirmed scope.

## Proposed workshop scope

The canvas proposes a five-development-day, Azure-hosted demonstration using synthetic acute appendicitis/appendectomy claims. Inputs are hospital invoices, discharge summaries, and insurance policies. Assessment covers policy eligibility, cost reasonableness, clinical evidence, billing integrity, and evidence completeness.

The four proposed screens are claims queue, claims intake, assessment workbench, and assessment report. The MVP simulates approval using explicit rules. The deterministic approval policy engine, fail-closed behavior, and human review of adverse or complex clinical decisions are proposed safeguards, not implemented controls.

The proposed evaluation includes twenty synthetic or appropriately approved de-identified claims, two sample policies, and one SME-approved clinical reference pathway. None is supplied by this preparation. The six-person squad and five-day delivery estimate remain proposals, not validated capacity commitments. Workshop preparation covers the four requested roles: SME, Product Manager, Designer, and Engineer.

## Evidence boundary

* Current business inputs are the two current product-intent documents above. No insurer policies, hospital contracts, claims records, clinical references, interviews, or operational baselines have been validated.
* Use synthetic or public workshop material. Do not infer permission to use de-identified or production records from the canvas's proposed evaluation scope.
* Keep protected evidence in approved controlled systems and reference it only when its use is authorized.
* Label facts about product intent separately from assumptions, proposals, missing evidence, and achieved results. Proposed performance targets are not results or production release thresholds.
* External documentation lookups, authenticated service access, Figma publication, tracker mutation, Azure deployment, and store submission have not been performed.

## Output roots

All paths are relative to the repository root. More specific agent contracts govern filenames, templates, state schemas, and required reviews.

| Artifact | Root or contract |
|---|---|
| Session context and primary research | .copilot-tracking/research/ |
| BRD and PRD documents | docs/project-planning/, as required by the current builder agents |
| BRD session state and governed handoff | .copilot-tracking/brd-sessions/ |
| PRD session state | .copilot-tracking/prd-sessions/ |
| UX assets | .copilot-tracking/ux-artifacts/health-claims-studio/ |
| Design Thinking evidence, if that workflow is requested | .copilot-tracking/dt/health-claims-studio/ |
| RPI plans | .copilot-tracking/plans/ |
| Architecture notes, traceability, publishing preparation | .copilot-tracking/details/ |
| Architecture review record | .copilot-tracking/reviews/architecture/ |
| Markdown workshop backlog and eventual GitHub handoff | .copilot-tracking/github-issues/ |
| RPI session state, when a phase is actually started | .copilot-tracking/rpi-sessions/ |
| Implementation evidence and reviews, when authorized | .copilot-tracking/changes/ and .copilot-tracking/reviews/ |

Executable application code, tests, datasets, and deployment assets belong in the approved implementation repository locations outside .copilot-tracking/.

## Next action

Start the SME research/context exercise when requested, using this exact session context. Keep unresolved rules and accountable human owners visible. Do not infer authorization to begin product implementation or external actions from this preparation.

Execution guidance: .copilot-tracking/details/2026-11-30/health-claims-studio-workshop-preparation.md

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
