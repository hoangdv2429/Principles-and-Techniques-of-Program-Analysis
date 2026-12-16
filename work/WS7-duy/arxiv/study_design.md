## Study Design

### Benchmarks, Arms, and Configuration

Our primary benchmark is **Req2Test-Bench** (v1.1.0, commit `c0d7138`), where each instance is a Gherkin scenario and generated tests are scored on clean code (`Pass@1`) and against developer-killed mutants (`KillComplete@1`, KC). We evaluate **python-docx** (Python, Behave) and **algorand-sdk** (Java, Cucumber); Kapua was excluded due to host limits. As a prose-requirement case study, we evaluate two Java repositories from **DevBench** (DevEval `bb593c1f`: `idcenter`, `java_heap`), reported separately under RQ4.

All test-generation runs use **Codex CLI 0.161.0** with `gpt-6.1-sol` (`high` reasoning) under ChatGPT Plus accounts; the **generative BA tool** (A+, BG-09, DevBench) uses the same model (`medium` reasoning) across four stages (BRD, SRS, basic design, detailed design with UT specifications) without human answers to open questions. Scripts pause automatically near 5-hour/weekly quota limits and regenerate interrupted instances (one full quota reset in E1; 6/45 quota-interrupted retries in A+ run 2, all in `algorand-sdk`). E1/E1r2 ran on the primary host; Aplus2/Aplus2r2 ran on a second host/account; all mutation scoring ran on the primary host.

*Table 1. Experiments, single-variable interventions, samples, primary statistical tests, and evidence types.*

| Experiment | Comparison (Arms) | Sample | Primary Test & 95% CI | Evidence Type |
|---|---|---|---|---|
| **E1, E1r2** | A (target-hidden) vs. B (sees code), 2 runs | 180 instances (123 `python-docx`, 57 `algorand-sdk`), 80 features, seed 20261118 | Exact two-sided McNemar per run for Pass & KC (4 unadjusted tests); project-stratified feature-cluster bootstrap (10k, seed 20261118) | *protocol-specified* (pooled 2-run: *post-hoc*) |
| **`y-kien-1-2`** | `B-norun` (sees code, no test run) vs. A, B | 45 `python-docx` instances, 1 run (`91d5a36`) | Paired comparison; cluster bootstrap | *protocol-specified* (preliminary) |
| **Aplus2, Aplus2r2** | A+ (A + UT specs) vs. A, 2 runs | 45 instances (24 `python-docx`, 21 `algorand-sdk`), 15 features, seed 20261120 | Instance discordance vs. same-arm noise; within-instance permutation (100k, seed 20261124) | Sampling *protocol-specified*; noise comparison *post-hoc* |
| **`y1-mo-rong`** | `E2p` ("scenario-is-truth") vs. `E2o` (buggy code) | 320 pairs across 3 waves (173 instances, `86d2e2d`) | Two-sided feature-cluster sign-flip on M1; unstratified cluster bootstrap (10k, seed 20261128) | M1: *protocol-specified*; M2 & clean-code failures: *descriptive* |
| **BG-09** | `gates` (A+ with G2, G4, $\le 2$ repairs) vs. `control` (one-shot A+) | 38 held-out pairs (20 `python-docx`, 18 `algorand-sdk`), 13 features (40 sampled; 2 symmetrically excluded), protocol `2e0602f` | Exact two-sided feature-cluster sign-flip on `KC_outside` (7 nonzero clusters); project-stratified cluster bootstrap (10k, seed 20261207) | `KC_outside`: *protocol-specified*; Pass, recall, warnings, cost: *descriptive* |

### Metrics, Statistical Rules, and Run-to-Run Variability

The unit of analysis is the paired instance, with **feature files as clusters** to account for within-feature correlation. Key metrics are Pass@1, five-stage failure classification, KC@1, M1 (pass on clean code and kill the seeded mutant), M2 (fault copying), false alarms (clean-code failures in `y1-mo-rong`; benchmark FPR and contract FDR in BG-09), $P(\text{KC} \mid \text{pass})$, AUC of `coverage_j`/`api_f1`, `KC_outside` (killing all mutants in $G_i \setminus S_i$, excluding the 10-mutant Gate 4 feedback sample $S_i$), and operational cost. When $p \ge 0.05$, we report *no difference detected* (with CIs) rather than equivalence.

To calibrate LLM non-determinism, we repeated E1 on all 180 instances (*descriptive*). Pass@1 agreed across runs on 173/180 (96.1%, arm A) and 170/180 (94.4%, arm B); KC@1 agreed on 168/180 (93.3%, A) and 161/180 (89.4%, B), with highest variance in `algorand-sdk`. The A–B KC comparison changed direction on 25 instances, though none flipped strictly from A-better to B-better (every flip involved a tie). We therefore avoid single-instance arm claims and compare A+ against same-arm variability.

### Two-Tier Measurement and Reproducibility

Evaluation spans two tiers: (i) the **benchmark tier** (public repos, reproducible offline scripts across RQ1–RQ4) and (ii) the **department tier** (BG-10: structured Likert and open-ended feedback from the generative BA tool's primary developer on public-benchmark BG-09 artifacts; no proprietary module pilot due to NDA). Every reported number is regenerated offline from committed logs and receipts via `make_tables.sh` without calling any LLM.
