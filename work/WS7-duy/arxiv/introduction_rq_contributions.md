## Research Questions and Contributions

We frame our empirical study along an eight-stage outcome ladder for agent-generated tests: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. Using this ladder, we address four research questions (RQs), spanning benchmark evaluation (RQ1–RQ3) and industrial deployment readiness (RQ4):

*Table 1. Research questions, target segments on the outcome ladder, metrics, and data sources.*

| RQ | Research Question | Ladder Segment | Metrics | Data Sources |
|---|---|---|---|---|
| **RQ1** | When an agent translates requirements into executable tests, at which stage of the generation → compilation → binding → execution → oracle ladder do tests fail, and at what rate? | generation → pass | Stage failure rates, Pass@1 | E1 (2 runs), A+, DevBench |
| **RQ2** | How do code visibility (on clean or buggy code) and a "scenario-is-truth" instruction affect Pass@1, KillComplete@1, seeded-fault detection, and fault copying? | full ladder (single-variable interventions) | Pass@1, KC@1, M1, fault copying (M2), false alarms | E1 (2 runs), E2, extended E2 (`y1-mo-rong`) |
| **RQ3** | Among passing tests, how well do Pass and coverage predict KillComplete, and do mutants survive because tests fail to execute them or execute them without checking? | pass → fault detection | P(KC \| pass), AUC, surviving mutants by region | E1 (2 runs), A+, Gate 4 analysis, BG-09 |
| **RQ4** | Do unit-test (UT) specifications from a generative BA tool—before and after verification gates—improve fault detection, at what cost, and how does the department's tool developer assess applicability? | specification → fault detection + department tier | KC of A, A+, gated A+; tokens, runtime; Likert survey | Aplus2, Aplus2r2, BG-09, BG-10 |

Each claim is tagged with one of three evidence levels tracked in our experiment registry: *protocol-specified* (protocol committed before test generation or scoring), *descriptive* (counts, coding, or observational summaries without hypothesis testing), or *post-hoc* (analyses or subgroup definitions chosen after inspecting outcomes).

### Contributions

*Table 2. Main contributions (C1–C4), linked RQs, primary evidence, and evidence types.*

| ID | Contribution | RQ | Primary Evidence | Evidence Type |
|---|---|---|---|---|
| **C1** | Replicated evidence that showing implementation code primarily helps agents bind tests to the framework and API—mediated by test execution—rather than strengthening test oracles. Without execution (`B-norun`), Pass@1 drops to the target-hidden level. | RQ1, RQ2 | E1 Pass@1 increases in both runs (158→173 and 159→171 of 180, p < 0.001); run-specific KC@1 does not reach p < 0.05 (p = 0.096, 0.064), pooled +4.7 pp (95% CI [0.6, 9.0]); `B-norun` Pass@1 matches A (84.4% vs. 84.4%). | *protocol-specified* (per-run); pooled *post-hoc*; `B-norun` preliminary (1 run) |
| **C2** | Evidence that benchmark error labels obscure the true failure stage—100% of failures are labeled `assertion_failure`, whereas 72/73 failures are actually API/framework binding errors—paired with a static check whose historical gain is a post-hoc upper bound. | RQ1, RQ3 | 72/73 failures across E1 (2 runs) and A+ classified as binding/API errors (independent reviewer agreed 73/73); static rule for `context.table` yields a post-hoc ceiling. | failure coding: *descriptive*; static rule on historical data: *post-hoc* |
| **C3** | Evidence that on buggy workspaces, a "scenario-is-truth" prompt increases seeded-fault detection without increasing observed fault copying, accompanied by a modest rise in failures on clean code. | RQ2 | M1 increases from 245/320 to 280/320 (+10.9 pp, 95% CI [5.4, 16.6], p = 0.0007); clean-code failures rise from 20/320 to 25/320; fault copying is 0/320 in both arms (single human reviewer). | M1: *protocol-specified*; clean-code failures and fault copying: *descriptive* |
| **C4** | An evaluation of UT specifications from an industrial generative BA tool using KillComplete and run-to-run variability, plus a four-gate verification pipeline validated on held-out instances. | RQ4 | A+ vs. A (45 instances, 2 runs): no difference exceeding run-to-run variability detected; BG-09 (38 held-out pairs): outside-sample KC increases from 15/38 to 24/38 (+9/38, p = 0.0156). | A+ vs. noise: *post-hoc*; BG-09: *protocol-specified* |

Three caveats accompany these contributions: (i) C1 does not claim a statistically significant KC increase in individual E1 runs, as the pooled estimate is post-hoc; (ii) C3 reports the clean-code failure trade-off alongside M1, and fault-copy labels were reviewed by one human; (iii) C4 does not claim that UT specifications are useless or harmful, and the BG-09 gain measures the combined G2/G4 gate-and-repair workflow rather than isolated gate effects. C1 and C3 have been tested on a single model (`gpt-6.1-sol`).
