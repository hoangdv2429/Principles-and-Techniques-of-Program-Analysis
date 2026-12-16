## RQ3: Passing Tests, Coverage, and Surviving Mutants

On the outcome ladder, RQ3 examines the gap from *Pass* to *KillComplete*: conditioned on `passed = true`, how often do passing tests miss reference mutants, how well do coverage and API overlap predict KC, and why do mutants survive? E1 and A+ summaries are *descriptive*; surviving-mutant reachability and historical Gate 4 simulation are *post-hoc*.

### Passing Does Not Imply Fault Detection

We compute $P(\text{KC} \mid \text{pass})$ and ROC-AUC of Jaccard line coverage (`coverage_j`) and `api_f1` relative to reference tests across E1 (2 runs, 180 instances) and A+ (2 runs, 45 instances). We omit `recall` because KC occurs iff `recall = 1` (trivially AUC = 1).

*Table 2. Conditional KillComplete rate among passing tests and predictive AUC.*

| Dataset / Arm | Passing ($n$) | $P(\text{KC} \mid \text{pass})$ | AUC (`coverage_j`) | AUC (`api_f1`) |
|---|---:|---:|---:|---:|
| E1 run 1 / A | 158 | 86/158 (54.4%) | 0.87 | 0.85 |
| E1 run 1 / B | 173 | 94/173 (54.3%) | 0.88 | 0.84 |
| E1 run 2 / A | 159 | 90/159 (56.6%) | 0.87 | 0.86 |
| E1 run 2 / B | 171 | 99/171 (57.9%) | 0.91 | 0.87 |
| A+ run 1 | 37 | 23/37 (62.2%) | 0.81 | 0.79 |
| A+ run 2 | 34 | 19/34 (55.9%) | 0.83 | 0.75 |

In E1, only **54–58%** of passing tests kill all reference mutants, nearly identical across arms A and B: seeing code yields more passing tests (RQ2), but does not strengthen already-passing tests. `coverage_j` predicts KC well (AUC 0.87–0.91 in E1; 0.81–0.83 in A+), ahead of `api_f1` (0.75–0.87). However, `coverage_j` requires a reference test suite unavailable in practice, motivating sampled mutation (Gate 4).

### Why Mutants Survive and Gate 4 Validation

Classifying surviving mutants in passing, non-KC E1 tests (*post-hoc*) shows that most survive because tests never reach the mutated lines: **3,394/3,636 (93.3%)** unreached vs. 242 (6.7%) executed-but-unchecked in `python-docx` (tests often build minimal documents instead of loading fixtures), and **887 (68.0%)** unreached vs. 422 (32.0%) unchecked in `algorand-sdk` (mostly return-value and conditional mutations). Thus, weak fault detection stems mainly from missing input diversity and execution paths rather than solely weak assertions.

On historical passing runs (*post-hoc*), sampling $k=10$ mutants per test flags ~50% of non-KC tests at ~8% mutation cost. In the *protocol-specified* held-out study (BG-09, 38 pairs), $P(\text{KC}_{\text{outside}} \mid \text{pass})$ rose from 15/33 (`control`) to 24/38 (`gates`), lifting `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions—reflecting the combined G2/G4 gate-and-repair workflow.
