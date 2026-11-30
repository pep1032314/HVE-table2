<!-- markdownlint-disable-file -->

# Journey Notes: Cashless inpatient discharge assessment

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Project folder | .copilot-tracking/dt/HVE-table2/ |
| Status | Draft for human review. Partial: the current (as-is) journey cannot be mapped from existing evidence. |
| Evidence type | Secondary only. Stages follow the stated operating model and surfaces. Reviewer actions and questions are design inferences. |
| Sources | workshop/table2/project-context.md (s7, s10, s13, s14, s15); .copilot-tracking/research/2026-11-30/health-claims-studio-research.md; .copilot-tracking/dt/HVE-table2/user-research.md (R1 to R12, T1 to T7, Q1 to Q16); .copilot-tracking/dt/HVE-table2/experience-draft.md; .copilot-tracking/ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md |
| Data boundary | Synthetic or public workshop material only. No customer, claims, clinical, or regulated data. |

Labels: Observed, Reported, Assumed, Open question. Item IDs (R, T, Q) refer to user-research.md. Stage names match the proposed user path in experience-draft.md.

## Observed

None. No user has been interviewed or observed.

## Reported

These statements come from strategy and planning documents, not from claims assessors or medical specialists.

* The operating model sequences intake, document processing, coverage verification, clinical and cost assessment, adjudication, decision and authorization, and exception management (R5, R12; project-context s7).
* The strategy lists six surfaces and what each displays (R8).
* Missing, conflicting, or insufficient evidence prevents autonomous approval and triggers escalation. A clinical evidence gap produces a specialist package and not a rejection (R6).
* Cost areas named for the objective are manual bill assessment, policy verification, clinical evidence investigation, administrative preparation, exception handling, and rework (R2). Their magnitude is unvalidated.
* Approval is simulated. No live authority or payment exists (R10).

## Assumed

* A claims assessor meets the product in the order of the six surfaces, with the operations lead joining at the dashboard and a medical specialist joining only on routed clinical exceptions. Plausible because it follows the stated surfaces and the human-responsibility split (R5, R8). Validate by walking real participants through a synthetic claim (Q2, Q4).
* Claims assessor is the primary user for this draft. The requester selected this. It is a scope choice and not evidence from an assessor.
* The assessor's core job is to decide, with evidence in front of them, whether a claim that needs a person can be accepted, corrected, or routed. Validate in interviews (Q4, Q5).
* A person must be able to tell a simulated result from a decision (T4).

## Unresolved

* Current journey: steps, tools, handoffs, wait points, and completion criteria for a cashless inpatient discharge claim today (Q2).
* Where effort and rework concentrate (Q3).
* What reviewers do when evidence is missing or conflicting, or when processing fails (Q6).
* Who owns each exception and what timing applies (Q12).
* Which of the six surfaces and four scenarios the demo includes (Q10).
* Emotions, motivations, and trust factors for each role. No source describes them, so none are recorded here.
* Whether claimants or hospital staff touch this journey (Q13).

## Scenario

* Users: claims assessor (selected primary user), medical specialist, claims operations manager. Roles only. No individual participants.
* Starting context: a hospital submits a cashless inpatient discharge claim. A synthetic acute appendicitis claim is the workshop scenario (R7).
* Intended outcome (Reported): lower net operating cost per assessed claim, with humans on exceptions and on adverse or complex decisions (R2, R5, R6).

## Current journey (as-is)

Not mapped. No source describes how reviewers handle these claims today. See Unresolved above and Q2, Q3, Q6, and Q9 in user-research.md. Do not infer pain points for today's process from the strategy's cost-area list.

## Target journey (to-be, draft)

| Stage | Surface and wireframe | Role | Proposed action (Assumed) | Question to test | Reported problem area | Opportunity (problem space) | Basis and source |
|---|---|---|---|---|---|---|---|
| 1. See work | Claims queue: wireframes/claims-queue-wireframe.svg | Assessor | Scan claims, see status and reason, open one | Can I tell why a claim needs a person before opening it? | Manual assessment, exception handling (R2) | Show status and reason together | Assumed. R8, R6, T2, Q9 |
| 2. Register claim | Claims intake: wireframes/claims-intake-wireframe.svg | Assessor | Check the three documents are present; check extracted values against the source page | Is anything missing or conflicting? Can I trust the extraction? | Policy verification, preparation, rework (R2) | Show completeness and link each value to its source | Assumed. R7, R6, T1, T7, Q6 |
| 3. Assess evidence | Assessment workbench: wireframes/assessment-workbench-wireframe.svg | Assessor | Read charges, coverage, clinical evidence, cost findings, and calculated benefits with their explanations | Is the evidence enough for me to rely on this finding? | Bill assessment, evidence investigation (R2) | Put the finding, rule version, and source passage side by side | Assumed. R5, R8, T1, T7, Q4 |
| 4. Resolve or route | Exception workbench: wireframes/exception-workbench-wireframe.svg | Assessor, specialist | Read the exception package; request clarification, record a human decision, or reassess | Who owns the next decision? Does the package carry what I need? | Specialist referral effort, rework (R2) | Deliver reason, decision needed, and evidence supplied and missing together | Assumed. R6, R12, T3, T5, Q12 |
| 5. Review outcome | Assessment report: wireframes/assessment-report-wireframe.svg | Assessor, reviewer | Check charges, eligible amounts, decision status, rule versions, and review history | Can I defend this outcome later? Is it clear nothing was paid? | Untraceable decisions, rework (R2) | State the simulated status; show calculation and history | Assumed. R8, R10, T4, Q5 |
| 6. Supervise service | Operations dashboard: wireframes/operations-dashboard-wireframe.svg | Operations manager | Review volume, exceptions, and estimated versus measured impact | Do I know which numbers are measured and what they cover? | Cost visibility (R2, R9) | Show population, period, cost basis, and source with every figure | Assumed. R9, T6, Q11, Q14 |

The dashboard is a supervisory view across claims. It is not necessarily the last step of one claim's path (R3).

A claim held for missing or conflicting evidence stays at stage 2. A processing failure shows as an error and never as a completed assessment. Both follow the intended behavior in R6 and the PRD candidate CFR-010. Neither is a built control. Whether a reviewer may continue with a recorded exception is open (Q6).

## Cross-journey findings

Each is a hypothesis. None has user evidence.

* Source traceability appears at stages 2, 3, and 5. If reviewers do not need links at one of them, the design can lighten it (T1).
* The status vocabulary (simulated approval, needs claims assessor, needs medical specialist, held, error) appears at stages 1, 4, and 5. The insurer decision owner and real users must agree it (Q5).
* The simulated-approval marker appears on every surface because it is the only guard against a demo result being read as a decision (T4, R10).
* The exception package at stage 4 repeats what the queue shows at stage 1 and what the report shows at stage 5. If reviewers see inconsistent wording between them, trust in all three drops. Keep one vocabulary.

## Validation priorities

1. Q2 and Q3: map the as-is journey and find where effort concentrates. The answer decides whether these six stages are the right ones.
2. Q4 and Q6: learn what evidence reviewers need and what they do when evidence is missing, conflicting, or a step fails. This reshapes stages 2 to 4.
3. Q5 and Q12: obtain who holds approval authority and who owns each exception. This reshapes stages 4 and 5.
4. T4: test whether the simulated-approval treatment prevents misreading.
5. Q10 and Q11: decide which surfaces the demo includes, so research effort matches the demo.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item. These notes are scaffolding for the team's own research and synthesis. They do not report observed user behavior and are not a validated research finding or design approval.
