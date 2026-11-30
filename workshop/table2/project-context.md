# Project Context & Overview

ThaiDoc AI - Health Claims Studio is a Thai-first Claims Intelligence Pack built on the generic ThaiDoc AI platform for insurance companies. Its primary objective is to reduce net operating cost per assessed health claim, particularly claims assessor and medical specialist workload. Faster processing, fewer errors, and more consistent assessments are secondary benefits. The initial workflow is cashless inpatient discharge assessment; post-treatment reimbursement is also relevant, with delivery sequencing unconfirmed. The proposed delivery surface is an Azure-hosted claims workbench with future insurer-system integration.

## Key End-to-End Capabilities

Document Intake & OCR Digitization: Ingest hospital invoices, discharge summaries, and insurance policies. Classify documents, extract and normalize clinical and billing data, reconcile invoice totals, and identify missing evidence.

Evidence-Linked Claim Assessment: Assess individual charges against policy eligibility and benefits, contracted or approved reference costs, clinical evidence, billing integrity, and evidence completeness. Produce traceable findings for claims assessors and medical specialists; clinical screening does not independently determine final medical necessity.

Governed Autonomous Approval & Exception Routing: Target Level 4 autonomous operations, including approval of qualifying claims within insurer-approved rules and delegated authority. Route unresolved policy, billing, or clinical findings to appropriate human reviewers. Preserve source references, rule versions, authorization checks, decisions, and audit events. Actual production delegation and approval thresholds remain unconfirmed; payment execution is outside the confirmed scope.

## Proposed Workshop MVP

Demonstrate inpatient assessment and simulated approval over five development days using synthetic claims for acute appendicitis with appendectomy. Proposed screens are claims queue, claims intake, assessment workbench, and assessment report. Approval simulation uses explicit rules; a deterministic policy engine, fail-closed handling of missing or conflicting evidence, and human review of adverse decisions and complex clinical determinations are proposed safeguards. No live approval, denial, or payment authority is established.

Product direction, proposed scope, and validation gaps follow the [Health Claims Studio Lean Canvas](health-claims-studio-lean-canvas.md). Business benefits, performance targets, and commercial viability remain unvalidated hypotheses.
