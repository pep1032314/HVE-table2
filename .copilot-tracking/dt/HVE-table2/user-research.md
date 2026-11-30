<!-- markdownlint-disable-file -->

# User Research: Health Claims Studio, cashless inpatient discharge

| Field | Value |
|---|---|
| Date | 2026-11-30 |
| Project folder | .copilot-tracking/dt/HVE-table2/ |
| Status | Draft for human review. No primary user research has been conducted. |
| Evidence type | Secondary only: product-strategy statements. Primary research is planned, not started. |
| Source precedence | workshop/table2/project-context.md (dated 2026-11-30, six experience surfaces) leads. The earlier four-screen canvases and their numeric proposals are not carried forward (research decision D9). |
| Sources | workshop/table2/project-context.md; .copilot-tracking/research/2026-11-30/health-claims-studio-research.md; .copilot-tracking/prd-sessions/health-claims-studio-prd.md (draft, not approved); .copilot-tracking/ux-artifacts/health-claims-studio/cashless-inpatient-discharge/map-journey.md |
| Data boundary | Synthetic or public workshop material only. No customer, claims, clinical, or regulated data belongs in this folder. Protected material is referenced by approved location, never copied. |

## Evidence labels

| Label | Meaning in this folder |
|---|---|
| Observed | User behavior directly witnessed, or a measured result. None exists yet. |
| Reported | Stated in a named source. Here every source is a strategy or planning document, not a statement from a claims assessor or medical specialist. |
| Assumed | Hypothesis or design inference with a stated validation path. |
| Open question | Unresolved item that needs an owner or evidence. |

## Study goal

Label: Assumed. The design role proposes this goal. No research owner has agreed it.

Learn how claims assessors and medical specialists handle cashless inpatient discharge claims today, where effort and rework arise, and what evidence they need before they rely on a system finding, accept a simulated decision, or act on a routed exception. Also learn what an operations lead needs to supervise the service. The answers decide the content, states, and wording of the six experience surfaces.

## Participants

No participant has been recruited, interviewed, or observed. Roles come from project-context.md section 4 (R1) and are proposals for research, not commitments.

| Role | Why relevant | Status | Label |
|---|---|---|---|
| Claims assessor, cashless inpatient claims | Selected primary user for this design draft. The selection is a requester scope choice, not research evidence. | None recruited | Reported role; no participant evidence |
| Medical specialist or medical reviewer | Receives clinical exceptions; owns complex clinical determinations (R5, R6) | None recruited | Reported role; no participant evidence |
| Claims operations manager | Supervises queues, exceptions, and service performance (R1, R8) | None recruited | Reported role; no participant evidence |
| Policy or benefit-rule owner, delegated decision authority | Defines what may be decided and escalated (R5, R10) | None recruited | Reported role; no participant evidence |
| Risk, compliance, or audit reviewer | Reads decision history and evidence (R1, R8) | None recruited | Reported role; relevance to screen design unknown |
| Hospital billing contact | Listed as a stakeholder (R1). Whether they use this product at all is open (Q13). | None recruited | Reported role; user status unknown |
| Claimants or policyholders | Affected by decisions. No source describes their needs. | Not in scope | Unknown |

Recruitment, count per role, insurer access, consent, and approvals are open (Q1). Ask about accessibility and language needs without presuming any (Q7).

## Observations

None. No interviews, task observation, usability sessions, or analytics exist for this scenario. Do not cite this folder as observed user evidence.

## Reported inputs

Each row states what a source says and the source's own status. A proposal stays a proposal. Section numbers refer to workshop/table2/project-context.md.

| ID | Statement | Source | Status in source | Label |
|---|---|---|---|---|
| R1 | Insurers offering private health insurance in Thailand are the paying customers. Operational stakeholders include claims assessors, medical specialists, claims operations managers, policy specialists, hospital billing teams, risk and compliance teams, auditors, and customer service. Initial segment and budget ownership need customer discovery. | s4 | Stakeholder list stated; segment unvalidated | Reported |
| R2 | Primary objective is lower net operating cost of claims processing. Cost areas named: claims assessors, medical specialists, manual hospital bill assessment, policy verification, medical evidence investigation, administrative preparation, exception handling, rework. No baseline is supplied. Claims leakage is a separate benefit. | s2 | Objective stated; magnitude unvalidated | Reported |
| R3 | The workbench is a service supervision and exception-management interface, not the entire product. | s3 | Stated positioning | Reported |
| R4 | The initial product focuses on cashless inpatient discharge assessment. Reimbursement claims are listed as a supported operation. | s5.5 | Initial focus stated; reimbursement sequencing open | Reported |
| R5 | AI understands documents, retrieves knowledge, finds inconsistencies, drafts findings, and recommends routing. A deterministic engine handles financial calculation, limits, rule execution, authority checks, mandatory evidence checks, and approval eligibility. Humans keep complex clinical determinations, adverse decisions, unresolved policy interpretation, exceptions outside authority, and appeals. | s10 | Intended model; not implemented | Reported |
| R6 | Missing, conflicting, or insufficient evidence prevents autonomous approval and triggers escalation. For a clinical evidence gap the system prepares a specialist review package and does not independently reject the claim. | s10, s14 scenario D | Intended behavior; no control is built | Reported |
| R7 | Five-day demo: synthetic acute appendicitis with appendectomy; synthetic invoice, discharge summary, and policy; four scenarios (A routine eligible, B billing discrepancy, C policy exception, D clinical evidence gap). It shows representative operations, not production completeness. | s14 | Proposed | Reported |
| R8 | Six surfaces and what each displays: Claims Queue (status, priority, stage, exceptions, assigned reviewers); Claims Intake (submission of invoices, discharge summaries, policies); Assessment Workbench (charges, coverage, clinical evidence, cost findings, calculated benefits, explanations); Exception Workbench (unresolved findings, evidence gaps, escalation reasons, specialist tasks); Claims Assessment Report (assessed charges, eligible amounts, decision status, source evidence, rule versions, review history); Operations Dashboard (volume, performance, straight-through processing, human involvement, exception rates, estimated cost impact). | s15 | Described; which subset the demo includes is open | Reported |
| R9 | Primary metric is net operating cost per assessed claim, with named cost components. Released capacity is not realized savings. The dashboard must separate estimated from measured results. No numeric target or baseline is given. | s13, s15 | Framework stated; no values | Reported |
| R10 | The workshop uses synthetic or approved materials. Approval is simulated. No production approval, denial, payment, or medical decision authority is established. Settlement is future scope; payment execution is outside confirmed scope. | s14, s17, s7 OP09 | Confirmed boundary | Reported |
| R11 | The product is Thai-first and handles Thai and English mixed documents, Thai medical terminology, and Buddhist Era and Gregorian dates. | s5.2 | Intended capability; not proven | Reported |
| R12 | The exception and specialist operation classifies exceptions, routes to reviewers, requests hospital clarification, prepares specialist packages, monitors exception turnaround, captures human decisions, and reassesses after clarification. | s7 OP08 | Intended operation | Reported |

## Key themes (design hypotheses)

These are inferences from R1 to R12. None is supported by user evidence.

| ID | Theme | Basis | Why plausible | How to validate | Label |
|---|---|---|---|---|---|
| T1 | Reviewers want each extracted value and finding traceable to a source passage before they rely on it. | R5, R8 | The report and workbench are defined around source evidence and explanations. | Walk participants through a synthetic finding with and without a source link; note what they check first. | Assumed |
| T2 | The queue helps most when it shows why a claim needs a person, not only that it does. | R6, R8, R12 | Exceptions and escalation reasons are part of the stated queue and exception model. | Queue walkthrough: which claim would you open first, and why? | Assumed |
| T3 | An exception handoff works best when the reason, the decision needed, and the evidence supplied and missing arrive together. | R6, R8, R12 | The exception workbench is described as showing gaps and escalation reasons. | Compare with what reviewers receive today (Q2, Q12). | Assumed |
| T4 | A reviewer must be able to tell a simulated result from a live decision on every surface. | R10 | Live authority is explicitly not established. | Show the wireframes. Ask what each status means to the participant. | Assumed |
| T5 | Specialists want clinical deviations surfaced, and expect the determination to stay with them. | R5, R6 | The strategy separates screening from final clinical determination. | Interview specialists (Q4, Q5). | Assumed |
| T6 | An operations lead can read an estimate correctly only when population, period, cost basis, and data source are visible. | R9 | The strategy requires estimates to be distinguished from measured results. | Dashboard comprehension test with synthetic data (Q14). | Assumed |
| T7 | Reviewers need to correct an extraction or calculation error while the source and the change history stay visible. | R5, R8; PRD candidate CFR-003 | Extraction and calculation can be wrong, and the report keeps review history. The correction interaction is a PRD proposal only. | Observe how participants handle a seeded extraction error on a synthetic claim. | Assumed |

## Open questions

| ID | Question | Why it matters | Who or what can resolve it | Priority |
|---|---|---|---|---|
| Q1 | Who from an insurer can take part, how many per role, and under what approval? | Gates all primary research | Research owner and insurer SME (unassigned) | High |
| Q2 | What are the current steps, tools, and handoffs when an assessor handles a cashless inpatient discharge claim? | The as-is journey cannot be mapped without it | Contextual interviews with assessors | High |
| Q3 | Where do time and rework concentrate: bill checking, policy lookup, clinical evidence, specialist referral, preparation? | R2 magnitude is unvalidated | Interviews plus insurer baseline data held in a controlled source | High |
| Q4 | What evidence and explanation do reviewers need before they accept a finding, a calculated amount, or a routed exception? | Sets the depth of the workbench, exception package, and report | Task walkthrough on a synthetic claim | High |
| Q5 | Who holds delegated authority, and which actions (approve, correct, override, sign off) may each role take? | Defines approval states, override controls, and report sign-off | Insurer authority owner (unassigned) | High |
| Q6 | What happens today when evidence is missing, conflicting, or a processing step fails, and who decides what next? | Shapes held and error states, and any recorded-exception path | Interviews with assessors and specialists | High |
| Q7 | What language, script, device, keyboard, screen-reader, contrast, or export needs do real users have? | Thai-first copy and accessibility cannot be set from assumptions | Participant input; accessibility specialists | Medium |
| Q8 | How do reviewers expect their work to change under exception-based operation, and what oversight do they need to keep? | Affects trust, review controls, and adoption | Interviews | Medium |
| Q9 | How is the queue prioritized today (age, value, urgency, service-level timing) and what counts as done? | Determines queue sort, filters, and status model | Interviews with assessors and operations managers | Medium |
| Q10 | Which of the six surfaces and four scenarios belong in the representative demo? | The wireframes cover all six; the demo scope is not decided | Product or workshop owner (unassigned) | High |
| Q11 | Who uses the operations dashboard, for what decisions, and is it in the demo? | R3 calls the workbench a supervision interface, but the audience is not named | Operations owner; product owner | Medium |
| Q12 | Who owns each exception type, how is it routed, and what timing applies? | The exception workbench has placeholders for assignee and due time | Claims operations, policy, and clinical owners | High |
| Q13 | Do hospital billing contacts use this product, or does the insurer relay requests for them? | Decides whether intake and clarification need an external-facing surface | Product owner; insurer operations | Medium |
| Q14 | Which dashboard measures matter, how are they defined, and what actions follow from them? | Tiles are placeholders. R9 gives no definitions or values. | Insurer operations and finance; service owner | Medium |
| Q15 | Does reimbursement need different intake or review surfaces? | Sequencing is unresolved (R4) | Product owner (unassigned) | Medium |
| Q16 | Do users rely on Outlook or Teams for claim work, and what Microsoft 365 capabilities and governance apply? | Needed before any Microsoft 365 concept is studied (see map-journey.md) | User discovery; tenant, privacy, and security review | Low |

## Proposed next research

Status: proposal, not scheduled.

1. Run contextual interviews with each named role. Use a synthetic appendectomy claim as the walkthrough task and the wireframes in this folder as prompts. Participants correct the sketches. The sketches are not the answer.
2. Keep questions neutral and task-based, for example "Walk me through the last cashless discharge claim you handled, without identifying details." Do not ask participants to approve a design.
3. Record results here without personal data: participant role, date, and what was observed or said. Move each theme to Observed or Reported, revise it, or drop it.
4. Plan a Microsoft AI Discovery Cards workshop (<https://aka.ms/AIDiscoveryCards>) after problem framing is validated with participants. The cards are an ideation aid. They are not evidence that any capability is feasible, accurate, or safe. Use the facilitation guide for card content. Do not reproduce card content from memory.
5. Do not copy real claims, policies, tariffs, or clinical records into the repository. Reference the approved source location instead.

## Human Review

* [ ] Reviewed and validated by a qualified human reviewer

Only a human may check this review item. This file is scaffolding for the team's own research and synthesis. It reports no observed user behavior and is not a validated research finding or design approval.
