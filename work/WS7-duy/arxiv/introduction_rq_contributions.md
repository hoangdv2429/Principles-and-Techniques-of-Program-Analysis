## Research Questions and Contributions

We evaluate agent-based test generation along an eight-stage outcome ladder: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. We address four research questions spanning public benchmarks (RQ1–RQ3) and industrial applicability (RQ4):

- **RQ1 (Failure stages):** When an agent translates requirements into executable tests, where do failures occur on the generation → compilation → binding → execution → oracle ladder, and at what rate? *(Pass@1, stage failure rates; E1, A+, DevBench)*
- **RQ2 (Code visibility and prompting):** How do implementation visibility (on clean or buggy code) and a "scenario-is-truth" instruction affect Pass@1, KillComplete@1 (KC), seeded-fault detection (M1), and fault copying (M2)? *(E1 2 runs, E2, `y1-mo-rong`)*
- **RQ3 (Pass, coverage, and surviving mutants):** Among passing tests, how well do Pass and coverage predict KC, and do mutants survive because tests never reach them or reach them without checking? *(P(KC | pass), AUC, reachability; E1, A+, Gate 4, BG-09)*
- **RQ4 (UT specifications and verification gates):** Do UT specifications from a generative BA tool—before and after verification gates—improve fault detection, at what cost, and how does the department's tool developer assess applicability? *(KC of A, A+, gated A+; cost; Likert survey; Aplus2/r2, BG-09, BG-10)*

Every result carries one of three evidence tags from our experiment registry (`EXPERIMENTS.md`): *protocol-specified* (protocol committed before generation/scoring), *descriptive* (counts/coding without hypothesis testing), or *post-hoc* (chosen after inspecting outcomes).

### Contributions

| ID | Contribution | Primary Evidence (Evidence Type) |
|---|---|---|
| **C1** | Replicated evidence across two E1 runs that code visibility helps agents bind tests to APIs/frameworks via execution rather than strengthening oracles; disabling execution (`B-norun`, 45 `python-docx` instances, single preliminary run) drops Pass@1 back to target-hidden levels. | E1 Pass@1: 158→173 and 159→171 of 180 ($p < 0.001$); run-specific KC@1: 86→94 ($p=0.096$) and 90→99 ($p=0.064$) (*protocol-specified*); pooled KC +4.7 pp, 95% CI [0.6, 9.0] (*post-hoc*); `B-norun` Pass@1 84.4% vs. A 84.4% (*protocol-specified*, preliminary). |
| **C2** | Benchmark outcome labels mask the true failure stage (100% tagged `assertion_failure`, whereas 72/73 failures are API/framework binding errors), motivating a static check whose historical gain is a post-hoc ceiling. | 72/73 failures in E1 (2 runs) + A+ are binding/API errors (reviewer agreed 73/73; *descriptive*); `context.table` static repair ceiling (*post-hoc*). |
| **C3** | On buggy code, a "scenario-is-truth" prompt raises seeded-fault detection without increasing observed fault copying, with a trade-off in clean-code failures. | M1: 245/320→280/320 (+10.9 pp, 95% CI [5.4, 16.6], $p=0.0007$; *protocol-specified*); clean-code failures 20→25/320; fault copying 0/320 in both arms (one reviewer; *descriptive*). |
| **C4** | Evaluation of a generative BA tool's UT specifications using KC and run-to-run variability, plus a four-gate pipeline validated on held-out pairs. | A+ vs. A (45 instances, 2 runs): no difference beyond run-to-run variability detected (*post-hoc*); BG-09 (38 held-out pairs): `KC_outside` 15/38→24/38 (+9/38, $p=0.0156$; *protocol-specified*). |

Three caveats apply: C1 does not claim per-run KC significance in E1 (pooling is post-hoc); C3 always pairs M1 with clean-code failures and single-reviewer M2 labels; C4 measures the bundled G2/G4 workflow rather than isolated gates, and C1/C3 were tested on one model (`gpt-6.1-sol`).
