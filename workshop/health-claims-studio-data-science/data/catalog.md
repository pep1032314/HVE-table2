---
catalog_version: DS_CATALOG_V1
engagement: health-claims-studio
generated_at: "2026-11-30T07:11:54Z"
last_enriched: "2026-11-30T07:11:54Z"
entities:
  - id: assessed-claim
    name: Assessed claim
    description: Proposed unit in a synthetic cost measurement population
    source:
      system: proposed synthetic workshop generator
      location: workshop/table2/data
      format: other
      access_confirmed: false
    tier: sandbox
    grain: One row per assessed claim per measurement arm
    volume:
      row_estimate: null
      period_covered: null
      update_frequency: unknown
    profile_ref: dataset-profile.md
    classification:
      sensitivity: internal
      contains_personal_data: false
      data_categories: [synthetic-operational-metadata]
      gdpr_article: null
      ccpa_section: null
      nist_pf_category: null
      nistir8062_objective: null
      owasp_privacy_id: null
      dpia_ref: null
    lineage:
      derived_from: []
      transform_ref: null
    open_questions:
      - Confirm assessed-claim definition and baseline comparability.
      - Proposed synthetic data does not exist yet.
  - id: claim-cost-entry
    name: Claim cost entry
    description: Proposed claim-level cost contribution to a measurement arm
    source:
      system: proposed synthetic workshop generator
      location: workshop/table2/data
      format: other
      access_confirmed: false
    tier: sandbox
    grain: One row per claim, measurement arm, and cost component
    volume:
      row_estimate: null
      period_covered: null
      update_frequency: unknown
    profile_ref: dataset-profile.md
    classification:
      sensitivity: internal
      contains_personal_data: false
      data_categories: [synthetic-operational-cost]
      gdpr_article: null
      ccpa_section: null
      nist_pf_category: null
      nistir8062_objective: null
      owasp_privacy_id: null
      dpia_ref: null
    lineage:
      derived_from: []
      transform_ref: null
    open_questions:
      - Confirm cost allocation, currency, exclusions, and measurement ownership.
      - Proposed synthetic data does not exist yet.
relationships:
  - id: rel-claim-cost-entry
    from: assessed-claim
    to: claim-cost-entry
    cardinality: one-to-many
    from_minimum: one
    to_minimum: zero
    join_keys:
      from_field: [claim_id, measurement_arm]
      to_field: [claim_id, measurement_arm]
    confidence: assumed
    basis: User-confirmed proposed synthetic model; not validated against operational systems.
coverage:
  entities_catalogued: 2
  entities_access_confirmed: 0
  entities_classified: 2
  relationships_confirmed: 0
  relationships_inferred: 0
---

# Health Claims Studio data catalog

## Overview and engagement context

Status: draft for human review. The user selected the Health Claims Studio
workshop and confirmed this output location and the proposed relationship.
The primary outcome is net operating cost per assessed claim, not claim payout
or leakage. Both entities describe a proposed synthetic dataset, not observed
insurer data. No data has been generated.

Sources: [session context](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-session-context.md),
[current project context](../project-context.md),
[lean canvas](../health-claims-studio-lean-canvas.md),
[research](../../../.copilot-tracking/research/2026-11-30/health-claims-studio-research.md),
and [candidate PRD](../../../.copilot-tracking/prd-sessions/health-claims-studio-prd.md).
The project context and research supersede older canvas hypotheses where they
diverge. The BRD and PRD are unapproved drafts; product intent is not empirical
evidence. Synthetic or public material only; no restricted source records.

## Entity summary

| Entity | Grain | Tier | Sensitivity | Access |
|--------|-------|------|-------------|--------|
| Assessed claim | Claim per measurement arm | sandbox | internal, synthetic proposal | unconfirmed |
| Claim cost entry | Claim, arm, and cost component | sandbox | internal, synthetic proposal | unconfirmed |

## Entity relationship diagram

Diagram not requested; the complete declared relationship is expressed below.
Minimums refer to each endpoint's own side. Composite keys are paired in order.

| Relationship | Endpoints | Cardinality | Minimums | Join keys | Confidence |
|--------------|-----------|-------------|----------|-----------|------------|
| rel-claim-cost-entry | assessed-claim to claim-cost-entry | one-to-many | from one, to zero | claim_id, measurement_arm to claim_id, measurement_arm | assumed |

## Entity details

The [dataset profile](dataset-profile.md) contains field definitions, units,
quality checks, traceability, proposed scenarios, and label limitations. Both
entities have unknown volumes and refresh cadence, no physical source, and no
derived lineage. The internal classification is provisional for artificial
metadata only; real claim or health information must not be substituted.

## Coverage summary

Two entities are catalogued and provisionally classified. No physical source
access is confirmed. The single relationship is assumed; none are confirmed or
inferred. No production model or legal classification is asserted.

## Open questions and access gaps

* Define the assessed-claim population, period, comparator, and case-mix adjustment.
* Agree cost allocation, currency, rate sources, completeness, and denominator.
* Obtain independent qualified reviewers and approved synthetic reference labels.
* Confirm how privacy, retention, access, and AI decision risks will be reviewed
  before any real-data use. Synthetic data cannot establish fairness or safety.
* Confirm a dataset generation request, output location, and assumptions separately.

## Human review

* [ ] Reviewed and validated by a qualified human reviewer

## Disclaimer

> [!CAUTION]
> **Disclaimer:** This agent is an assistive data-science and data-engineering coaching tool only. It does not validate customer data, execute production pipelines, establish model fitness, or replace data owners, privacy and Responsible AI reviewers, engineering review, or business decision authority. Catalogs, feasibility findings, analyses, experiments, tests, and operational recommendations generated with this tool may be incomplete or inaccurate and must be independently reviewed against approved data sources, stakeholder evidence, and organizational controls before use. Outputs from this tool do not constitute data approval, feasibility sign-off, model approval, privacy or Responsible AI approval, or production readiness.
