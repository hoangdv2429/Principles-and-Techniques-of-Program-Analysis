## Study Design

### Benchmarks, Arms, and Configuration

Our primary benchmark is **Req2Test-Bench** (v1.1.0, `c0d7138`): each instance is a Gherkin scenario scored on clean code (`Pass@1`) and developer-killed mutants (`KillComplete@1`, KC) across **python-docx** (Python, Behave) and **algorand-sdk** (Java, Cucumber); Kapua was excluded due to host limits. As a prose-requirement case study, we evaluate two **DevBench** Java repos (DevEval `bb593c1f`: `idcenter`, `java_heap`), reported separately under RQ4.

All test generation uses **Codex CLI 0.161.0** with `gpt-6.1-sol` (`high` reasoning, ChatGPT Plus); the **generative BA tool** (A+, confirmatory run, DevBench) uses the same model (`medium`) through BRD, SRS, basic design, and detailed design with UT specs without human answers. Scripts pause near 5-hour/weekly quotas and retry interrupted instances (one quota reset in E1; 6/45 retries in A+ run 2, all `algorand-sdk`). Both E1 runs used the primary host; the two A+ runs used a second host/account; all mutation scoring ran on the primary host.

*Table 1. Experiments, single-condition interventions, samples, primary tests, and evidence types.*

| Experiment | Comparison | Sample | Primary Test & 95% CI | Evidence Type |
|---|---|---|---|---|
| **E1 (2 runs)** | A (target-hidden) vs. B (sees code), 2 runs | 180 (123 `python-docx`, 57 `algorand-sdk`), 80 features, seed 20261118 | Exact two-sided McNemar/run for Pass & KC (4 unadjusted); stratified feature-cluster bootstrap (10k, seed 20261118) | *protocol-specified* (pooled: *post-hoc*) |
| **No-execution arm** | Sees code, no test run vs. A, B | 45 `python-docx`, 1 run | Paired comparison; cluster bootstrap | *protocol-specified* (prelim.) |
| **Two A+ runs** | A+ (A + UT specs) vs. A, 2 runs | 45 (24 `python-docx`, 21 `algorand-sdk`), 15 features, seed 20261120 | Discordance vs. same-arm noise; within-instance permutation (100k, seed 20261124) | Sampling *protocol-specified*; noise *post-hoc* |
| **Prompt exp. (buggy code)** | `E2p` ("scenario-is-truth") vs. `E2o` | 320 pairs, 3 waves (173 instances) | Two-sided feature-cluster sign-flip on M1; unstratified cluster bootstrap (10k, seed 20261128) | M1 *protocol-specified*; M2/clean-fail *descriptive* |
| **Confirmatory run** | `gates` (A+ with G2, G4, $\le 2$ repairs) vs. `control` | 38 held-out pairs (20 `python-docx`, 18 `algorand-sdk`), 13 features (40 sampled; 2 symmetrically excluded) | Exact two-sided feature-cluster sign-flip on `KC_outside` (7 nonzero clusters); stratified cluster bootstrap (10k, seed 20261207) | `KC_outside` *protocol-specified*; Pass/recall/warnings/cost *descriptive* |

### Metrics, Statistical Rules, and Run-to-Run Variability

The unit of analysis is the paired instance, clustered by **feature file**. Metrics are Pass@1, five-stage failure labels, KC@1, M1 (pass clean code and kill seeded mutant), M2 (fault copying), false alarms (clean-code failures on buggy code; benchmark FPR and contract FDR in the confirmatory run), $P(\text{KC}\mid\text{pass})$, AUC (`coverage_j`/`api_f1`), `KC_outside` (killing $G_i\setminus S_i$, excluding the 10-mutant Gate 4 sample $S_i$), and cost. When $p\ge 0.05$, we report *no difference detected* (with CIs), never equivalence.

Repeating E1 on all 180 instances (*descriptive*) showed Pass@1 agreement on 173/180 (96.1%, A) and 170/180 (94.4%, B), and KC@1 agreement on 168/180 (93.3%, A) and 161/180 (89.4%, B), highest variance in `algorand-sdk`. The A–B KC direction changed on 25 instances, always involving a tie (no strict reversal). We thus avoid single-instance claims and benchmark A+ against same-arm noise.

### Two-Tier Measurement and Reproducibility

Evaluation spans (i) the **benchmark tier** (public repos, offline scripts across RQ1–RQ4) and (ii) the **department tier** (preliminary Likert and open-ended opinion from the BA tool's primary developer on confirmatory-run artifacts; no proprietary pilot due to NDA). Every experimental statistic is regenerated offline from committed logs and scoring receipts in our replication package without calling an LLM.
