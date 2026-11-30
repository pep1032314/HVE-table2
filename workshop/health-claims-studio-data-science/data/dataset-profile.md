---
title: Health Claims Studio proposed synthetic dataset profile
description: Proposed cost-measurement fields, quality checks, and generation scenarios for human review
---

## Status and objective

Design proposal dated 2026-11-30. No dataset, sample statistics, records, or
labels exist. Source is a future, independently generated synthetic fixture;
never copy, sample, or derive records or distributions from restricted sources.
All ranges, component labels, allocation rules, case mixes, and distributions
below are workshop assumptions, not insurer policy or empirical evidence.

Objective: compare total operating cost divided by assessed-claim count within
each arm and period, then compare arms as an illustration. PRD GOAL-003 and
CFR-008 require population, period, and cost basis to be visible; BRD BG-001
and research F4 frame the cost objective. A cost difference in invented data is
not measured savings, causal impact, staff cash savings, or a production target.
Claim payouts and leakage are excluded. Count distinct `(claim_id,
measurement_arm)` only after eligibility and quality review; a zero denominator
is undefined. Calculate a period total from complete component amounts without
double-counting labor and shared allocations. Compare aligned periods and
populations; case-mix adjustment and causal design remain open.

## Proposed entities and field contract

Each field is a proposed synthetic field, not an observed profile. Sensitivity
for every field is provisional internal synthetic operational metadata; actual
health or identifiable claim data requires separate privacy classification.
Semantic roles use the catalog contract. All fields are required unless stated
otherwise. Counts, missing percentages, distinct counts, examples, distributions,
and statistics are unknown because no sample exists.

### Assessed claim

Grain: one claim per measurement arm. Candidate key: `(claim_id,
measurement_arm)`; uniqueness is a proposed validation rule, not an observed
property. `period_start` is the proposed primary time field.

| Field | Type / role / unit | Proposed valid range or rule | Traceability |
|-------|--------------------|------------------------------|--------------|
| claim_id | string / id / none | Nonempty invented token; unique with arm; no real identifiers | GOAL-003, CFR-008 population |
| measurement_arm | category / category / none | `baseline` or `demonstration`; do not infer paired counterfactuals | GOAL-003, CFR-008 comparison |
| period_start | date / time / day | Valid ISO date, no later than period_end | CFR-008 period |
| period_end | date / time / day | Valid ISO date, no earlier than period_start | CFR-008 period |
| workflow | category / category / none | `cashless_inpatient` for this proposed slice | GOAL-003; first workflow in context |
| complexity_band | category / category / none | `low`, `medium`, `high`, or `unknown`; no established mapping | GOAL-003; research F4 case mix |
| assessment_status | category / category / none | `assessed` or `unresolved`; only assessed enters denominator | GOAL-003; denominator assumption |
| scenario | category / category / none | `routine`, `billing_exception`, `policy_exception`, `clinical_gap` | CFR-005, CFR-006; research F6 |
| quality_case | category / category / none | `normal`, `boundary`, or `invalid`; invalid cases excluded from metrics | CFR-008; proposed test provenance |

### Claim cost entry

Grain: one component per claim and arm. Candidate key: `(claim_id,
measurement_arm, component)`; proposed uniqueness, not observed. No primary
time column: the claim supplies its measurement period.

| Field | Type / role / unit | Proposed valid range or rule | Traceability |
|-------|--------------------|------------------------------|--------------|
| claim_id | string / id / none | Must resolve with arm to one claim | GOAL-003, CFR-008 population |
| measurement_arm | category / category / none | `baseline` or `demonstration`; must match claim | GOAL-003 comparison |
| component | category / category / none | `assessor`, `specialist`, `administration`, `exception`, `rework`, `service_fee`, `infrastructure`, `integration`, or `governance` | GOAL-003; research F4 cost inclusions |
| amount | decimal(12,2) / metric / THB | Nonnegative; maximum is ten billion minus one satang, a storage limit rather than a business limit | GOAL-003, CFR-008 cost basis |
| currency | category / category / ISO currency | `THB` only as a workshop assumption; no conversion implied | GOAL-003 comparable costs |
| amount_basis | category / category / none | `direct` or `allocated`; allocation methodology is unvalidated | CFR-008 cost basis; research F4 |
| amount_status | category / category / none | `estimated`, `measured`, or `unknown`; generated values are estimates | CFR-008 estimate disclosure |

No derived metric is stored as a source field. Group columns by role: IDs are
claim_id and measurement_arm where used as a join; dates are period_start and
period_end; amount is the sole additive metric; other fields are categories.
The semantic role of measurement_arm in each entity is `category`; its join
function is additionally documented in the catalog. Candidate target: cost per
assessed claim, an aggregate rather than a supervised model label.

## Completeness, labels, and validation

No cost entries is permitted structurally, but an assessed claim without a
complete agreed cost set is **unknown**, not zero. A complete set and whether
zero-valued components are mandatory need owner approval. Reject duplicate
candidate keys, orphan joins, invalid dates, reversed periods, negative amounts,
unsupported categories or currencies, and absent required fields. Do not
aggregate invalid records, unresolved claims, missing required costs, or
incompatible periods. Zero amounts are valid proposed boundary values. Amounts
must not count the same human work in more than one component; allocation and
shared-cost controls need human-defined methods. Preserve invalid test records
separately from the clean analytical population.

`scenario` and `quality_case` are generator-authored fixture tags, not ground
truth. Independent, qualified human-reviewed expected outcomes and supporting
synthetic evidence are required to evaluate simulated approvals, extraction,
clinical escalation, and financial correctness (candidate AC-003 through
AC-010). None is available. Do not treat a clinical-gap tag as a medical
diagnosis or approval authority; no automatic denial or real decision follows.
No ground truth is required for demonstrating the arithmetic itself, but the
formula, inclusion rules, and expected synthetic totals need independent review.

## Proposed generation plan, not authorization to generate

Propose configurable `n_claims = 20` claim-arm rows, not a production sample or
a minimum; count cost entries separately based on chosen components. The row
count and any scenario mix are unvalidated workshop assumptions, subject to
approval. Include ordinary routine and exception cases, zero-cost and maximum
storage-boundary cases, and deliberately invalid cases for every check above.
Small counts cannot guarantee all cases without explicit scenario allocation;
confirm allocation and a minimum feasible count before generation. Invalid
cases are labelled and isolated; never use them to calculate the outcome.
No prevalence, cost distribution, representativeness, comparative effect, or
clinical realism can be inferred from these invented cases. Seed, time window,
currency, allocation, valid-range choices, and output location remain to be
approved before generation.

## Cross-cutting review and gaps

Privacy: real health claims may contain sensitive personal information; none is
approved here. Data flow, retention, access, and impact assessment require
qualified review before real data use. Responsible AI: misleading simulated
approval labels and unrepresentative cases can obscure errors and unequal
effects. Require independent evaluation and human oversight; no AI or clinical
safety claim follows. Telemetry: no instrumentation is proposed; any later
signals must exclude raw claim content and be reviewed separately.

## Human review

* [ ] Reviewed and validated by a qualified human reviewer
