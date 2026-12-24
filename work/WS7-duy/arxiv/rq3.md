## RQ3: Passing Tests, Coverage, and Surviving Mutants

Conditioned on `passed = true`, RQ3 asks how often passing tests miss reference mutants, how well coverage predicts KC, and why mutants survive. E1/A+ summaries are *descriptive*; reachability and historical Gate 4 simulation are *post-hoc*.

### Passing Does Not Imply Fault Detection

We compute $P(\text{KC}\mid\text{pass})$ and ROC-AUC of Jaccard line coverage (`coverage_j`) and `api_f1` against reference tests across E1 (2 runs, 180 instances) and A+ (2 runs, 45 instances), omitting `recall` (trivially AUC = 1 since KC iff `recall = 1`).

*Table 3. Conditional KillComplete rate among passing tests and predictive AUC.*

| Dataset / Arm | Passing ($n$) | $P(\text{KC}\mid\text{pass})$ | AUC (`coverage_j`) | AUC (`api_f1`) |
|---|---:|---:|---:|---:|
| E1 run 1 / A | 158 | 86/158 (54.4%) | 0.87 | 0.85 |
| E1 run 1 / B | 173 | 94/173 (54.3%) | 0.88 | 0.84 |
| E1 run 2 / A | 159 | 90/159 (56.6%) | 0.87 | 0.86 |
| E1 run 2 / B | 171 | 99/171 (57.9%) | 0.91 | 0.87 |
| A+ run 1 | 37 | 23/37 (62.2%) | 0.81 | 0.79 |
| A+ run 2 | 34 | 19/34 (55.9%) | 0.83 | 0.75 |

In E1, only **54–58%** of passing tests kill all reference mutants across both arms: seeing code yields more passing tests (RQ2) with little net change in KC among instances passing in both arms. `coverage_j` predicts KC well (AUC 0.87–0.91 in E1; 0.81–0.83 in A+), ahead of `api_f1` (0.75–0.87), but requires a reference suite unavailable in practice—motivating sampled mutation (Gate 4).

### Why Mutants Survive and Gate 4 Validation

In passing, non-KC E1 tests (*post-hoc*), most surviving mutants are never reached: **3,394/3,636 (93.3%)** unreached vs. 242 (6.7%) on executed lines but not killed in `python-docx` (minimal synthetic docs instead of fixtures), and **887 (67.8%)** unreached vs. 422 (32.2%) executed but not killed in `algorand-sdk` (mostly return-value and conditional mutations). Weak fault detection thus stems mainly from missing input diversity and paths rather than solely weak assertions; line coverage cannot tell a weak assertion from a change that never reaches the checked result.

On historical passing runs (*post-hoc*), $k=10$ sampled mutants per test flag ~50% of non-KC tests at ~8% mutation cost. In the *protocol-specified* confirmatory run (38 held-out pairs), $P(\text{KC}_{\text{outside}}\mid\text{pass})$ rose from 15/33 (`control`) to 24/38 (`gates`), lifting `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions under the bundled Gate 2 + Gate 4 workflow.
