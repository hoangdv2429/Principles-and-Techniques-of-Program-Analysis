## RQ3: Passing Tests, Coverage, and Surviving Mutants

On the outcome ladder, RQ3 examines the final gap from *Pass* to *KillComplete*: conditioned on a test passing on clean code (`passed = true`), how often does it still fail to kill all reference mutants, how strongly do coverage and API overlap predict KillComplete, and why do mutants survive? All E1 and A+ analyses in this section are *descriptive* (no prespecified hypothesis test); the surviving-mutant region breakdown and historical Gate 4 simulation are *post-hoc*.

### Passing Does Not Imply Fault Detection

We compute $P(\text{KC} \mid \text{pass})$ and the area under the ROC curve (AUC) of Jaccard line coverage (`coverage_j`) and `api_f1` relative to developer reference tests across E1 (180 instances, 2 runs, arms A and B) and A+ (45 instances, 2 runs). We exclude `recall` from AUC because KC occurs iff `recall = 1` (trivially yielding AUC = 1).

*Table 7. Conditional KillComplete rate among passing tests and predictive AUC of `coverage_j` and `api_f1`.*

| Dataset / Arm | Passing ($n$) | $P(\text{KC} \mid \text{pass})$ | AUC (`coverage_j`) | AUC (`api_f1`) |
|---|---:|---:|---:|---:|
| E1 run 1 / A | 158 | 86/158 (54.4%) | 0.87 | 0.85 |
| E1 run 1 / B | 173 | 94/173 (54.3%) | 0.88 | 0.84 |
| E1 run 2 / A | 159 | 90/159 (56.6%) | 0.87 | 0.86 |
| E1 run 2 / B | 171 | 99/171 (57.9%) | 0.91 | 0.87 |
| A+ run 1 | 37 | 23/37 (62.2%) | 0.81 | 0.79 |
| A+ run 2 | 34 | 19/34 (55.9%) | 0.83 | 0.75 |

Across E1, only **54–58%** of passing tests achieve KillComplete; nearly half of all passing tests leave at least one developer-killed mutant alive. Crucially, this conditional rate is virtually identical between arm A and arm B in both runs: seeing the implementation increases the number of passing tests (RQ2), but does not make already-passing tests materially stronger at fault detection. A+ lies in the same range (55.9–62.2% on 45 instances), offering no indication of a shift beyond sample noise.

### Coverage Predicts KC, but Requires Reference Tests

Among passing tests, `coverage_j` predicts KillComplete with AUC **0.87–0.91** in E1 (0.81–0.83 in A+), slightly ahead of `api_f1` (0.75–0.87). Passing tests whose executed lines closely match the developer's reference tests are much more likely to kill the reference mutants. However, `coverage_j` is a Jaccard similarity against a reference test suite that does not exist during practical test generation. This motivates replacing reference-dependent coverage with sampled mutation testing (Gate 4).

### Surviving Mutants Are Primarily Unreached Code

To diagnose why passing tests miss mutants, we classify surviving mutants in passing, non-KC E1 tests by whether the generated test executes the mutated line (*post-hoc*):

*Table 8. Surviving mutants in passing, non-KC E1 tests by execution reachability (post-hoc).*

| Project | Not Executed (Unreached) | Executed but Not Killed (Unchecked) |
|---|---:|---:|
| `python-docx` | 3,394 / 3,636 (93.3%) | 242 (6.7%) |
| `algorand-sdk` | 887 (68.0%) | 422 (32.0%) |

In `python-docx`, 93.3% of surviving mutants reside on unexecuted lines—typically because generated tests construct minimal in-memory documents rather than loading fixture files that exercise formatting branches. In `algorand-sdk`, nearly one-third (32%) of surviving mutants are executed but unchecked, predominantly return-value and conditional mutations. Thus, on these two projects, weak fault detection in passing tests is driven primarily by **insufficient input diversity and execution paths**, rather than solely by weak assertions.

### Sampled Mutation Feedback on Held-Out Data

On historical passing E1/A+ runs (*post-hoc*), sampling $k = 10$ mutants per test flags roughly 50% of non-KC tests at ~8% of full mutation cost. In the *protocol-specified* held-out confirmatory study (BG-09, 38 pairs), $P(\text{KC}_{\text{outside}} \mid \text{pass})$ rose from 15/33 (control) to 24/38 (gates), and overall `KC_outside` increased from 15/38 to 24/38 (+9/38, $p = 0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions. As detailed in the Verification Gates section, this improvement reflects the complete G2/G4 gate-and-repair workflow rather than Gate 4 in isolation.
