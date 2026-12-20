## Research Questions and Contributions

We evaluate agent-based test generation along an eight-stage outcome ladder: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. Four research questions span public benchmarks (RQ1–RQ3) and industrial applicability (RQ4):

- **RQ1 (Failure stages):** Where on generation → compilation → binding → execution → oracle do agent-generated tests fail, and at what rate? *(E1, A+, DevBench)*
- **RQ2 (Code visibility and prompting):** How do code visibility (clean or buggy) and a "scenario-is-truth" instruction change Pass@1, KillComplete@1 (KC), seeded-fault detection (M1), and fault copying (M2)? *(E1 2 runs, E2, prompt experiment on buggy code)*
- **RQ3 (Pass, coverage, surviving mutants):** Among passing tests, how well do Pass and coverage predict KC, and why do mutants survive (unreached vs. unchecked)? *(E1, A+, Gate 4, confirmatory run)*
- **RQ4 (UT specs and gates):** Do generative BA tool UT specifications—before and after verification gates—improve fault detection, at what cost, and how does the tool developer assess applicability? *(two A+ runs, confirmatory run, department assessment)*

Every result carries one of three evidence tags: *protocol-specified* (locked before generation/scoring), *descriptive* (counts/coding without testing), or *post-hoc* (chosen after inspecting outcomes).

### Contributions

| ID | Contribution | Primary Evidence (Evidence Type) |
|---|---|---|
| **C1** | Replicated evidence (two E1 runs) that seeing code and running tests, together, raise Pass@1, mainly at API/framework binding; the two factors are not separated (a preliminary no-execution arm, 45 `python-docx` instances, returns Pass@1 to target-hidden levels). | E1 Pass@1: 158→173, 159→171 of 180 ($p<0.001$); per-run KC@1: 86→94 ($p=0.096$), 90→99 ($p=0.064$) (*protocol-specified*); pooled KC +4.7 pp [0.6, 9.0] (*post-hoc*); no-execution arm Pass@1 84.4% vs. A 84.4% (*protocol-specified*, prelim.). |
| **C2** | Benchmark labels mask the true failure stage (100% `assertion_failure`, yet 72/73 are API/framework binding errors), motivating a static check whose historical gain is a post-hoc ceiling. | 72/73 failures in E1 (2 runs) + A+ are binding/API errors (73/73 reviewer agreement; *descriptive*); `context.table` static repair ceiling (*post-hoc*). |
| **C3** | On buggy code, a "scenario-is-truth" prompt raises seeded-fault detection without raising observed fault copying, trading off more clean-code failures. | M1: 245→280/320 (+10.9 pp, 95% CI [5.4, 16.6], $p=0.0007$; *protocol-specified*); clean-code failures 20→25/320; fault copying 0/320 in both arms (1 reviewer; *descriptive*). |
| **C4** | Evaluation of a generative BA tool's UT specifications using KC and run-to-run variability, plus a four-gate verification design, of which Gates 2 and 4 were tested together on held-out pairs. | A+ vs. A (45 instances, 2 runs): no gain beyond run-to-run variability (*post-hoc*); confirmatory run (38 held-out pairs): `KC_outside` 15→24/38 (+9/38, $p=0.0156$; *protocol-specified*). |

Three caveats apply: C1 does not claim per-run KC significance (pooling is post-hoc); C3 pairs M1 with clean-code failures and single-reviewer M2 labels; C4 evaluates bundled Gates 2+4 rather than isolated gates, and C1/C3 used one model (`gpt-6.1-sol`).
