<!-- markdownlint-disable-file -->

# ThaiDoc AI — Health Claims Studio Lean Canvas

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Session | health-claims-studio |
| Status | Draft for human review |
| Evidence boundary | Synthetic or public workshop material only; additional data requires appropriate approval |

> [!IMPORTANT]
> This canvas consolidates the agreed product direction and proposed workshop scope.
> No insurer business evidence, operational baselines, actual policies, hospital
> contracts, clinical references, claims records, or customer research have been
> reviewed for this canvas. Confirmed product decisions establish intent, not
> independent evidence of market demand, clinical validity, or commercial viability.
> All unvalidated business-model statements and performance targets remain hypotheses.

## Lean Canvas

| Canvas area | Draft workshop input | Evidence state |
|---|---|---|
| Problem | Reduce insurance operating costs, particularly the workload of claims assessors and medical specialists. Potential cost drivers include manual hospital bill assessment, policy verification, clinical evidence investigation, routine specialist referrals and operational rework. Faster claims processing, fewer errors and more consistent assessments are secondary benefits. Reduced claims leakage is a separate potential financial benefit, not the primary operating-cost objective. | Confirmed objective and target roles; cost drivers and magnitude unvalidated |
| Target customer segments | Insurance companies are the paying customers. The initial workflow is cashless inpatient discharge assessment; post-treatment reimbursement is also relevant. Proposed initial market: Thai insurers offering health insurance. Primary operational users are claims assessors and medical specialists; potential economic buyers include heads of claims and insurance operations executives. | Confirmed customer type, workflows and target roles; initial market segment and budget owner unvalidated |
| Value proposition | Reduce the net operating cost per health insurance claim through autonomous claims operations. Automate routine document processing, policy verification, medical evidence investigation, line-item assessment and exception routing. Autonomously approve qualifying claims within insurer-delegated authority, allowing claims assessors and medical specialists to concentrate on exceptions and complex cases. Secondary benefits include faster processing, fewer errors and more consistent assessments. | Confirmed cost objective, autonomy vision and target approval authority; benefits unvalidated |
| Core offering | Health Claims Studio is a Thai-first Claims Intelligence Pack built on the generic ThaiDoc AI platform. It ingests hospital bills and supporting medical and policy documents, assesses individual charges against policy coverage, reference costs, clinical evidence, billing integrity and evidence completeness, and produces traceable findings. The target operating model is Level 4 autonomous operations, including autonomous approval of qualifying claims under approved rules and delegated authority. Exceptions are routed to appropriate human reviewers. The proposed five-day MVP demonstrates an end-to-end inpatient assessment and simulated approval workflow using synthetic data. | Confirmed product vision and target approval capability; MVP design, approval criteria and production authorization unvalidated |
| Channels | Proposed acquisition channels include Microsoft Marketplace transactable SaaS and eligible private offers, direct enterprise pilots, Microsoft partners and insurance technology integrators. Delivery is proposed through an Azure-hosted claims workbench with future integration into insurer claims systems. | Assumption; channel fit and Marketplace eligibility unvalidated |
| Revenue model | Proposed enterprise subscription plus usage-based fees per assessed claim, with optional onboarding, integration and premium modules. Pricing should be linked to demonstrable net operating cost reduction and customer ROI. Insurance companies are the paying customers. | Confirmed paying customer; pricing, billable unit and willingness to pay unknown |
| Cost structure | Expected costs include product engineering, Azure AI consumption, document extraction, knowledge retrieval, storage, clinical and insurance SME validation, licensed reference data, security and privacy controls, evaluation, integration, monitoring, support and customer onboarding. | Assumption; actual costs, unit economics and gross margin unknown |
| Success metrics | Proposed primary metric: net operating cost per assessed claim, including human labor, specialist review, rework and incremental solution costs. Supporting metrics include straight-through approval rate, claims assessor and medical specialist minutes per claim, specialist referral rate, processing time, error and rework rates, incorrect autonomous approvals, evidence traceability and financial reconciliation accuracy. | Confirmed cost-reduction objective; metric definitions, baselines and targets unvalidated |
| Unique advantage | Potential differentiation includes Thai/English medical document intelligence, configurable insurer-specific rules, clinical and cost reference retrieval, evidence-linked assessments, SME-validated evaluation datasets and reusable governed autonomous operations on Azure. | Assumption; durable advantage, data rights and competitive differentiation unvalidated |

## Product scope

| Dimension | Scope | State |
|---|---|---|
| Product | ThaiDoc AI — Health Claims Studio | Confirmed direction |
| Primary workflow | Cashless inpatient discharge assessment | Confirmed |
| Additional workflow | Post-treatment reimbursement claims using the same assessment engine with workflow-specific controls | Confirmed relevance; delivery sequencing unconfirmed |
| Business objective | Reduce insurance operating costs associated with claims assessors and medical specialists | Confirmed |
| Target operating model | Level 4 autonomous operations with human supervision, exception handling and governance | Confirmed vision |
| Target decision authority | Autonomous approval of qualifying claims within insurer-approved delegated authority | Confirmed product intent; actual authorization not established |
| Initial medical condition | Acute appendicitis with appendectomy | Proposed MVP scope |
| Document types | Hospital invoice, discharge summary and insurance policy | Proposed MVP scope |
| Assessment dimensions | Policy eligibility, cost reasonableness, clinical evidence, billing integrity and evidence completeness | Proposed MVP scope |
| Application screens | Claims queue, claims intake, assessment workbench and assessment report | Proposed MVP scope |
| Workshop delivery | Six-person claims squad, five development days, shared platform and UI/UX squads, Azure-hosted demonstration | Proposed implementation plan |
| Evaluation | Twenty synthetic or appropriately approved de-identified claims, two sample policies and one SME-approved clinical reference pathway | Proposed evaluation scope; data availability unconfirmed |

## Autonomous operating model

| Activity | Target behavior |
|---|---|
| Intake and document understanding | Classify documents, extract and normalize data, reconcile invoice totals and identify missing information. |
| Policy and benefit assessment | Retrieve applicable policy terms, verify eligibility and calculate benefits and limits using approved rules. |
| Medical cost assessment | Compare individual charges with applicable contracted rates or approved reference costs and flag discrepancies. |
| Clinical evidence screening | Retrieve approved clinical references and identify missing justification or unexplained deviations; do not independently determine final medical necessity. |
| Billing integrity | Identify potential duplicates, overlapping services, inconsistent quantities and arithmetic errors. |
| Approval | Automatically approve qualifying claims only when all applicable insurer-approved criteria and delegated authority requirements are met. |
| Exception management | Route unresolved policy, billing or clinical findings to the appropriate claims assessor or qualified medical specialist with supporting evidence. |
| Governance | Record source references, rule versions, decisions, authorization checks and audit events; preserve human accountability and oversight. |

The target production model includes autonomous approval. The proposed workshop
MVP simulates this capability using synthetic claims and explicit approval rules.
Live approval authority, qualifying criteria, financial thresholds and permitted
medical conditions have not been established. A deterministic approval policy
engine, fail-closed handling of missing or conflicting evidence, and human review
of adverse decisions and complex clinical determinations are proposed safeguards.
Payment execution is outside the confirmed scope. No production approval, denial
or payment authority is established by this canvas.

## Proposed MVP success metrics

| Metric | Proposed target |
|---|---|
| Net operating cost per assessed claim | Reduction against a comparable baseline; target not yet established |
| Manual assessment preparation time | At least 50% reduction |
| Key-field and line-item extraction accuracy | At least 95% |
| Agreement with SME-reviewed assessments | At least 90% |
| Material findings with evidence references | 100% |
| Financial reconciliation accuracy | 100% |
| Unauthorized decisions or payments | Zero |
| Straight-through approval rate | Target not yet established |
| Incorrect autonomous approval rate | Acceptance threshold not yet established; must be evaluated before production delegation |

These are proposed workshop measures, not achieved results or production safety
thresholds. Released staff capacity is not necessarily realized cash savings.
Claims payout reductions must be measured separately from operating cost savings.

## Evidence-backed facts and confirmed product direction

* The workshop conversation establishes Health Claims Studio as the selected
  industry-specific use case on the generic ThaiDoc AI platform.
* The selected business workflows are cashless inpatient discharge assessment and
  post-treatment reimbursement claims, with cashless discharge selected first.
* Insurance companies are the intended paying customers.
* The primary business objective is insurance operating cost reduction, targeting
  claims assessor and medical specialist workload. Faster processing and fewer
  errors are intended secondary benefits.
* Level 4 autonomous operations and autonomous approval of qualifying claims are
  the selected target product direction.
* The intended solution includes item-level hospital charge assessment against
  policy and clinical references to investigate potentially unnecessary or
  ineligible charges.
* These statements reflect confirmed workshop decisions, not independently
  validated business, clinical or commercial evidence.

## Outstanding validation and dependencies

* Initial insurer segment, economic buyer, budget ownership and purchasing process.
* Current claim volumes, operating cost per claim, assessor and specialist time,
  referral rates, rework and realistically achievable cost reductions.
* Reimbursement workflow delivery sequencing and final five-day MVP boundaries.
* Access to representative Thai medical documents, insurer policy rules, contracted
  hospital rates, approved clinical references and qualified medical reviewers.
* Autonomous approval eligibility criteria, financial limits, permitted conditions,
  exception rules, escalation requirements and explicit insurer delegation.
* Applicable insurance regulation, privacy and security requirements, clinical
  governance, audit controls and production validation.
* Customer willingness to pay, pricing, billable unit, acquisition and delivery
  channels, Marketplace eligibility and unit economics.
* Evaluation dataset, baseline measurements, safety thresholds and defensible
  differentiation against existing claims systems and non-AI alternatives.

## Tracking update provenance

* Updated on 2026-11-30 at the user's request to align the tracking canvas with the current Health Claims Studio direction.
* Product-direction source: workshop/table2/health-claims-studio-lean-canvas.md
* Aligned project summary: workshop/table2/project-context.md
* Shared session context: .copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md
* This working canvas replaces the earlier mobile/web and broad OPD/IPD draft. Its former findings and citations described the superseded brief and are not current evidence.
* This update synchronizes supplied product intent; it does not perform new external research, establish business or clinical validation, approve the MVP, or advance a workflow phase.
* Keep the workshop source and this tracking copy aligned. If they disagree, resolve the discrepancy before downstream use rather than treating the copies as independent evidence.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item.
