# Do Agent-Generated Tests Catch Faults? Requirement-to-Test Generation with UT Specifications and Verification Gates

Đỗ Việt Hoàng, Lê Hoàng Duy, Trần Tuấn Việt, Ngô Văn Tấn Lưu, Đoàn Chính Hào, Đinh Thuỳ Anh, Nguyễn Thị Thu Hiền  
Hanoi University of Science and Technology

## Abstract

Tests written by LLM agents often pass without catching faults. On 180 scenarios from two Req2Test-Bench projects, 158 agent-written tests passed on correct code, but only 86 caught every seeded fault that the developers' own tests catch. Apart from Req2Test-Bench, the work we surveyed mostly scores requirement-derived tests by syntax, similarity or user perception; none scores unit-test (UT) specifications by the faults the resulting tests detect, together with the cost of checking those tests. We study this for a company department that develops a generative BA tool writing such specifications. Our approach runs each test on correct code and on ten seeded faults, then lets the agent repair it. In a confirmatory run on 38 held-out scenarios, with the protocol committed before generation, this raised the number of tests catching all remaining reference faults from 15 to 24 (exact p = 0.0156; 95% CI [+11.1, +36.8] percentage points), at about 63% more generation tokens. Generating twice and keeping the better test stayed at 15 (post hoc). Three further results show why checks are needed: 72 of 73 failing runs break at API or framework binding; showing the agent the implementation raises the pass rate in two runs (158→173 and 159→171 of 180) without a significant per-run gain in fault detection; and UT specifications alone showed no difference beyond run-to-run variability. The gain belongs to the whole check-and-repair workflow and was measured with one model on two open-source projects. A tool developer at the department rated it favourably and reproduced the check reports offline.

**Keywords:** test generation, LLM agents, requirements, unit-test specifications, mutation testing, verification gates

## 1 Introduction

### 1.1 Industrial Context

The study was conducted with a software development department at a company that is building a generative BA tool. From customer requirements (RF), the tool drafts requirements and design documents and traceable UT, IT and ST specifications; each UT specification case records inputs, steps, expected results and the requirement it verifies. A coding agent then writes executable tests from the requirements, with or without the UT specification. The department's question is RQ4: whether UT specifications help agent-written tests detect faults, at what cost, and what must be checked before a passing test is trusted.

**Sources.** One joint interview with two department members, mainly the tool's primary developer (P1) [B]; follow-up answers by P1 [B §8] and by a team member working in the department [H], which is internal knowledge rather than P1's statement. We cite the anonymised interview record as [B] and the follow-up note as [H]; both are in the replication package. Company documents and code are under NDA, so all results evaluate the department's tool on public benchmarks, not an enterprise deployment.

**AS-IS.** Each document is reviewed by the BA lead, team lead (TL) and customer before the next step; UT code has its own review loop (DD developer, tester, TL, customer) [H]. No step checks UT specifications against acceptance criteria [B §4].

**TO-BE.** We propose inserting four verification gates between the UT specification and agent-written tests while keeping both review loops: G1 checks the specification, G2 binding to framework and API, G3 assertions adjusted to the code, and G4 whether passing tests detect faults. G1 results return to the document review loop and G2–G4 results to the UT-code review loop; this split is our reading of [B §5] and [H], not yet confirmed by P1. Gates run automatically and the TL reviews results [H]. P1 would *block* when a specification is unclear or possibly wrong and only *warn* when the source of truth is unaffected [B §8]. We keep G1 *advisory* because the UTQ-01 rule still produces 51 false flags among 153 and has not been evaluated out of sample; G2–G4 warn. Adoption requires customer agreement [B §5].

**The main result in one sentence.** Tests written by an LLM agent often pass without catching faults; running them on correct code and on a few seeded faults, then letting the agent repair them, raised the share that catch all the remaining faults from 15/38 to 24/38, at about 63% more generation tokens. Figure 1 shows where tests are lost and where the two gates act.

![**Figure 1.** From a passing test to a test that detects faults. (a) First run, scenario-only input: 22 of 180 tests fail on correct code, all through wrong API or framework calls, and 72 pass but leave at least one reference fault undetected. (b) Confirmatory run on 38 held-out scenarios, both arms with UT specifications; the last column excludes the ten seeded faults used by Gate 4. A reference fault is a mutant killed by the developers' own test. The two panels come from different runs and should not be compared column by column.](../hinh1/hinh1_en.png)

### 1.2 Research Questions and Contributions

We evaluate agent-based test generation along an eight-stage outcome ladder: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. We address four research questions spanning public benchmarks (RQ1–RQ3) and industrial applicability (RQ4):

- **RQ1 (Failure stages):** When an agent translates requirements into executable tests, where do failures occur on the generation → compilation → binding → execution → oracle ladder, and at what rate? *(Pass@1, stage failure rates; E1, A+, DevBench)*
- **RQ2 (Code visibility and prompting):** How do implementation visibility (on clean or buggy code) and a "scenario-is-truth" instruction affect Pass@1, KillComplete@1 (KC), seeded-fault detection (M1), and fault copying (M2)? *(E1 2 runs, E2, `y1-mo-rong`)*
- **RQ3 (Pass, coverage, and surviving mutants):** Among passing tests, how well do Pass and coverage predict KC, and do mutants survive because tests never reach them or reach them without checking? *(P(KC | pass), AUC, reachability; E1, A+, Gate 4, BG-09)*
- **RQ4 (UT specifications and verification gates):** Do UT specifications from a generative BA tool—before and after verification gates—improve fault detection, at what cost, and how does the department's tool developer assess applicability? *(KC of A, A+, gated A+; cost; Likert survey; Aplus2/r2, BG-09, BG-10)*

Every result carries one of three evidence tags from our experiment registry (`EXPERIMENTS.md`): *protocol-specified* (protocol committed before generation/scoring), *descriptive* (counts/coding without hypothesis testing), or *post-hoc* (chosen after inspecting outcomes).

#### Contributions

| ID | Contribution | Primary Evidence (Evidence Type) |
|---|---|---|
| **C1** | Replicated evidence across two E1 runs that code visibility helps agents bind tests to APIs/frameworks via execution rather than strengthening oracles; disabling execution (`B-norun`, 45 `python-docx` instances, single preliminary run) drops Pass@1 back to target-hidden levels. | E1 Pass@1: 158→173 and 159→171 of 180 ($p < 0.001$); run-specific KC@1: 86→94 ($p=0.096$) and 90→99 ($p=0.064$) (*protocol-specified*); pooled KC +4.7 pp, 95% CI [0.6, 9.0] (*post-hoc*); `B-norun` Pass@1 84.4% vs. A 84.4% (*protocol-specified*, preliminary). |
| **C2** | Benchmark outcome labels mask the true failure stage (100% tagged `assertion_failure`, whereas 72/73 failures are API/framework binding errors), motivating a static check whose historical gain is a post-hoc ceiling. | 72/73 failures in E1 (2 runs) + A+ are binding/API errors (reviewer agreed 73/73; *descriptive*); `context.table` static repair ceiling (*post-hoc*). |
| **C3** | On buggy code, a "scenario-is-truth" prompt raises seeded-fault detection without increasing observed fault copying, with a trade-off in clean-code failures. | M1: 245/320→280/320 (+10.9 pp, 95% CI [5.4, 16.6], $p=0.0007$; *protocol-specified*); clean-code failures 20→25/320; fault copying 0/320 in both arms (one reviewer; *descriptive*). |
| **C4** | Evaluation of a generative BA tool's UT specifications using KC and run-to-run variability, plus a four-gate pipeline validated on held-out pairs. | A+ vs. A (45 instances, 2 runs): no difference beyond run-to-run variability detected (*post-hoc*); BG-09 (38 held-out pairs): `KC_outside` 15/38→24/38 (+9/38, $p=0.0156$; *protocol-specified*). |

Three caveats apply: C1 does not claim per-run KC significance in E1 (pooling is post-hoc); C3 always pairs M1 with clean-code failures and single-reviewer M2 labels; C4 measures the bundled G2/G4 workflow rather than isolated gates, and C1/C3 were tested on one model (`gpt-6.1-sol`).

## 2 Background and related work

### 2.1 Information available to test generators (RQ2)

Liang et al. [1] organize 95 sources along testing goal, model-visible information, generation mechanism, and quality evidence. Two observations motivate this study: evidence types are not interchangeable (a running, high-coverage test matching a reference implementation need not have a requirement-consistent oracle), and a code-seeing generator may copy its behaviour, including faults, into the oracle.

Most unit-test studies show the implementation. Walczak et al. [2] report that docstrings help adequacy more than full implementations, and chain-of-thought reaches 96.3% branch coverage but only 57% mutation score. MuTAP [3] prompts with surviving mutants; A3Test [4] adds assertion knowledge and signature checking, raising correct tests by 147% over AthenaTest. All assume available, correct code.

Huang et al. [5] compare five prompt styles over 11 models: description plus correct code improves accuracy by 57%, coverage by 12%, and fault detection by 24% over description plus faulty code. Zhao et al. [6] define misguided tests as passing on buggy but failing on fixed versions; across 318 buggy Defects4J methods, buggy instead of fixed code raises them from 16.46 to 137.69, motivating LLM-written docstring descriptions as input.

**Gap.** Single-function studies; none measures implementation visibility for a repository agent with executable feedback and requirement-scenario expectations, including buggy code (RQ2).

### 2.2 Generating tests and expected outcomes from requirements (RQ1)

Navarro and Ibarra [7] map 61 studies (2004–2024): free-text requirements, mostly intermediate automation, precision (often syntactic validity) most reported, mutation score in only 6. CiRA [8] extracted conditions for minimal acceptance tests, reaching 71.8% of 578 handwritten tests at three industrial partners. Alagarsamy et al. [9] fine-tuned GPT-3.5 on requirement text, reaching 67.09% requirement agreement and 61.7% coverage without mutant killing.

BDD uses Given–When–Then: Binamungu and Maro [10] find quality measures lacking in 166 studies and little industrial perspective; Hassani et al. [11] had 10 people evaluate 60 LLM-generated Gherkin scenarios, finding omissions, fabricated details, and confused intentions despite high scores; Ferreira et al. [12] chain user stories → Gherkin → Cypress scripts, with 60% correct at first and 92% after small fixes.

Milchevski et al. [13] generate system-level test specifications as intermediate artefacts in automotive engineering. Req2Test-Bench [14] is the only benchmark here scoring requirement-generated tests by fault detection: 5,086 instances, 8 open-source projects, best 82.8% pass and 33.8% kill-complete; DevEval [15] covers the full life cycle. For oracles, Ma and Eisty [16] generate Java oracle code from business requirements for 10 real Defects4J Lang bugs without source or input–output examples; agreement is higher with requirement-derived than with system oracles, accuracy varies strongly by bug and model, and correlations with requirement ambiguity are weak (preliminary preprint).

**Gap.** Apart from Req2Test-Bench, evaluation is mostly syntactic, similarity-based, or perceptual, with coarse failure analysis [12]; none traces requirement-generated tests through generation → compilation → binding → execution → oracle (RQ1).

### 2.3 Measuring test quality (RQ3)

Coverage does not show whether outcomes are checked. Schwartz et al. [17] run developer suites (≥80% statement coverage) on 163,919 mutants of 10 Java programs: killing varies by fault type, and hard-to-kill faults corrupt internal state, requiring strong oracles. Zhu et al. [18] find observability—especially direct method calls—predicts mutation score better than ordinary code metrics; Ba et al. [19] propose Metamorphic Coverage, 4× more sensitive than line coverage and 359× cheaper than mutation testing. For LLM tests, Zhao et al. [20] replicate studies on >100,000 tests from 11 LLMs on Defects4J: coverage and raw mutation score correlate moderately-to-strongly with real-bug detection across models on correct code, weakly within a model, and not at all with faulty code. Papadakis et al. [21] survey >400 studies and give seven practical guidelines for controlled mutation experiments.

**Gap.** This relation is unstudied for agent tests from requirement scenarios without implementation, including whether Pass and coverage predict KillComplete among passing tests (RQ3).

### 2.4 UT specifications and industrial deployment (RQ4)

Tools are used in practice: Milchevski et al. [13] compare specifications with historical documents via ROUGE-L, BERTScore, and LLM judgements and interview 10 engineers (30–40% estimated time savings, subjective); Ferreira et al. [12] manually match test cases to Gherkin (€0.12/script, 16 developers, one accidental real fault); CiRA [8] measures tests kept in the handwritten suite.

Industrial reports show LLMs improving real suites: TestGen-LLM [22] adds tests filtered for measurable improvements (75% build, 57% stable pass, 25% coverage gain, 73% accepted in production); ACH [23] targets bug classes with mutants (10,795 Kotlin Android classes, 9,095 mutants, 571 tests); TestPilot [24] reaches median 70.2% statement and 52.8% branch coverage on 25 npm packages; ChatUniTest [25] adds generation–validation–repair; IntUT [26] adds test intentions, increasing branch coverage by 94% on three industrial Java projects.

On oracles, Barr et al. [27] frame expected-versus-observed behaviour; Wang et al. [28] generate acceptance oracles from requirements (3.91/5 in an industrial case study); Konstantinou et al. [29] find LLM oracles on 24 Java repositories mostly follow actual code and miss bugs; TOGA [30] generates oracles from method context; Bodicoat et al. [31] improve oracle accuracy by adding the full class. All evaluate individual oracles; this study evaluates whole-test KillComplete and fault copying. Runeson and Höst [32] provide the case-study framework.

**Gap.** Existing work uses similarity, LLM scores, perception, or coverage and Pass; none scores UT specifications as tests by mutants killed by original tests, measures verification-gate cost, or asks the department's tool developer about applicability (RQ4).

### 2.5 Positioning and literature search limits

Five closest works are Req2Test-Bench [14], Konstantinou et al. [29], TestGen-LLM [22], ACH [23], and SWT-Bench [33]. We keep scenarios as ground truth, separate failure stages along the outcome ladder, measure fault copying and gate cost, and include the department's tool developer assessment; scope is two open-source projects and one evaluator, not an enterprise deployment.

The review added 12 papers (7 required, 3 gap-selected via Crossref, 2 screened). Six arXiv queries on 10 December 2026 yielded 1,046 raw records; deduplication left 527, title screening 222, abstract screening 149, publication checks 20 candidates, 10 with published versions, and 2 selected. Criteria were fixed beforehand (2020–2026 publication except required papers; relevance to LLM/agent test generation or oracles; link to an RQ; no overlap with 22 earlier or 7 required papers; excluding preprints unless required, test repair/readability/summarization, out-of-scope domains, redundant directions). Scopus, IEEE Xplore, and ACM Digital Library were inaccessible, so only arXiv and Crossref were searched; one additional preprint [16] is cited for RQ1 context outside the 12.

## 3 Study Design

### 3.1 Benchmarks, Arms, and Configuration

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

### 3.2 Metrics, Statistical Rules, and Run-to-Run Variability

The unit of analysis is the paired instance, with **feature files as clusters** to account for within-feature correlation. Key metrics are Pass@1, five-stage failure classification, KC@1, M1 (pass on clean code and kill the seeded mutant), M2 (fault copying), false alarms (clean-code failures in `y1-mo-rong`; benchmark FPR and contract FDR in BG-09), $P(\text{KC} \mid \text{pass})$, AUC of `coverage_j`/`api_f1`, `KC_outside` (killing all mutants in $G_i \setminus S_i$, excluding the 10-mutant Gate 4 feedback sample $S_i$), and operational cost. When $p \ge 0.05$, we report *no difference detected* (with CIs) rather than equivalence.

To calibrate LLM non-determinism, we repeated E1 on all 180 instances (*descriptive*). Pass@1 agreed across runs on 173/180 (96.1%, arm A) and 170/180 (94.4%, arm B); KC@1 agreed on 168/180 (93.3%, A) and 161/180 (89.4%, B), with highest variance in `algorand-sdk`. The A–B KC comparison changed direction on 25 instances, though none flipped strictly from A-better to B-better (every flip involved a tie). We therefore avoid single-instance arm claims and compare A+ against same-arm variability.

### 3.3 Two-Tier Measurement and Reproducibility

Evaluation spans two tiers: (i) the **benchmark tier** (public repos, reproducible offline scripts across RQ1–RQ4) and (ii) the **department tier** (BG-10: structured Likert and open-ended feedback from the generative BA tool's primary developer on public-benchmark BG-09 artifacts; no proprietary module pilot due to NDA). Every reported number is regenerated offline from committed logs and receipts via `make_tables.sh` without calling any LLM.

### 3.4 Methodological stance

Evaluation (RQ1–RQ3) follows post-positivism: outcomes are measurable but measurements carry error. Design (RQ4) follows Design Science Research. Every conclusion states what would make it wrong.

#### Post-positivism and falsifiability

No measurement yields true test quality: each run samples a model, and benchmark labels are one view. Four practices apply: paired controls (E1 180 pairs, exact McNemar; E2 vs E2ctrl; y1-mo-rong E2p vs E2o); one-variable changes (y1-mo-rong changes two prompt sentences; E1 changes code visibility, though A and B are not fully separated from feedback); repeated runs (E1r2, Aplus2r2); and reporting "no difference detected" rather than "no effect". For E1 KillComplete, run 1 gains 4.4 points (95% CI [−1.1; +10.9], p = 0.096), run 2 gains 5.0 (95% CI [+1.0; +9.6], p = 0.064), and the pooled post-hoc gain is 4.7 (95% CI [+0.6; +9.0]). Error is also non-random: the benchmark labels 100% of failures `assertion_failure`, yet 72/73 fail at binding or API calls; conclusions must be tied to measurement and coders.

Following Popper [34], a hypothesis states what observation would refute it. BG-08 requires p < 0.05 and a positive effect for "evidence of improvement"; the A+ versus noise-floor comparison was defined after inspecting data, so it is exploratory and "not detected" is descriptive. Preregistration before generation (y1-mo-rong; BG-08 counts a commit merged into `main` before the first model session) differs from locking the analysis protocol before opening results: E2 was generated on 21–22 November while its protocol was committed on 22 November and opened after labels were final. Preregistration prevents changing analyses after seeing results.

#### Verification gates as a Design Science artifact

Following Hevner et al. [35] and Peffers et al. [36], an artifact is evaluated on a real problem. The problem is that 72/73 failures stop at binding/API calls, the first bottleneck; the goal is fewer binding errors, higher KillComplete, and measured cost. Four gates are UT-specification filtering (1), static rules and sandbox execution (2), oracle constraints in the prompt (3), and sampled mutation checking with k = 10 (4). Old-data demonstrations estimate an upper bound; gate 1 on 7 post-hoc selected instances is optimistic. In the preregistered confirmation (BG-09), 40 instances lose 2 symmetrically when a shared UT feature hits the 20-call cap, leaving 38 pairs. Outside-sample KillComplete (KC_outside) rises from 15/38 to 24/38 (+23.68 percentage points; 9 improved, 29 unchanged, none worse; two-sided feature-cluster sign-flip p = 0.015625; 95% project-stratified cluster-bootstrap CI [+11.11; +36.84]). Pass rises from 33/38 to 38/38 and outside-sample recall on passing tests from 82.35% (n = 33) to 97.05% (n = 38). Observed generation/repair tokens are about 63% higher in gates (9,026,788 vs 5,539,572; one gates session lacks token counts), plus gate runtime; G2 and G4 effects are not separable. This is one-model, two-project benchmark evidence, not enterprise deployment. BG-10, an evaluation by the department's tool developer, had its questionnaire and case-selection rules approved before results; the package was sent on 16 December and the completed form returned on 16 December, before the 10:00 18 December deadline, with results under RQ4. The preregistered rejection condition—gates do not improve KC_outside—is not met.

#### Triangulation

Quantitative results are explained by case reading (73 failing runs) and UT coding (415 cases, five-label codebook, four labels used, no fault-case cases; 51-case recoding κ = 0.63, moderate; 9 disagreements before reconciliation, 0 after; six boundary cases remain). For example, 100% `assertion_failure` labels hide 72/73 binding errors: the number is a count, the reason comes from reading cases. Selection bias remains: Aplus2 was fixed before results (seed 20261120); only the 7 gate-1 instances were selected post-hoc. Estimates with confidence intervals, falsifiable hypotheses, and separation of confirmation from exploration constrain each other; the narrow scope (two projects, one model, one to two runs) justifies "not detected", not general truth.

## 4 Results

### 4.1 RQ1: Where do requirement-generated tests fail?

#### Stage ladder and attribution

Each failing run is assigned to the first failing stage: generation (no test file, exhausted budget, malformed output), compilation (syntax/type errors), binding (wrong name/signature, reserved attribute, missing setup, or wrong side-effect order when calling the framework, SDK, or API), execution (environment/fixture/timeout/infrastructure), or oracle (reaches checks with the wrong outcome: requirement misunderstanding, wrong constant/format, or copied code behaviour). A binding error takes precedence over a wrong expectation; definitions and examples are in `work/WS2-hien/fail_causes.md` (§2–3).

#### E1 results

E1 has 180 paired instances for arm A (implementation hidden) and arm B (visible), two runs each. Pass@1 (exact 95% Clopper–Pearson CI): run 1 A 158/180 = 87.8% [82.1; 92.2], B 173/180 = 96.1% [92.2; 98.4]; run 2 A 159/180 = 88.3% [82.7; 92.6], B 171/180 = 95.0% [90.7; 97.7]. All 59 failing runs are labelled `assertion_failure` (run 1: A 22, B 7; run 2: A 21, B 9), yet case reading finds only one oracle failure (a datetime constant without `tzinfo`); the other 58 fail at binding or API calls, none at generation, compilation, or execution.

Three binding families dominate: `context.table`, a reserved behave attribute reset per step, so later steps receive `None` and fail on `.cell`, `.rows`, `.style`, `.add_row`, etc. (59 of 73 cases, 50 in E1); `getRequestUrl()` before `execute()`, duplicating the SDK path (6 of 73, 2 in E1); and boolean setters adding a parameter when false (4 of 73, 3 in E1). **Evidence type:** E1 Pass@1/CIs are protocol-specified; stage distribution is descriptive (manual reading; Hiền classified, Thuỳ Anh independently agreed on 73/73).

#### A+ results: UT specifications from a generative BA tool

A+ keeps the implementation-hidden A task and adds UT specifications generated from the scenario by a generative BA tool. Batches: pilot 13 instances (3 features, one run) and sample 45 instances (15 features; python-docx 24, algorand-sdk 21); arms A and B use the same instances from E1 and E1r2.

| Batch | Branch | Pass@1 | KillComplete@1 |
|---|---|---:|---:|
| Sample (45) | A run 1 / run 2 | 37/45 = 82.2% / 36/45 = 80.0% | 20/45 = 44.4% / 22/45 = 48.9% |
| Sample (45) | **A+** | **37/45 = 82.2%** | **23/45 = 51.1%** |
| Sample (45) | B run 1 / run 2 | 42/45 = 93.3% / 42/45 = 93.3% | 21/45 = 46.7% / 25/45 = 55.6% |
| Pilot (13) | A run 1 / run 2 | 7/13 = 53.8% / 8/13 = 61.5% | 3/13 = 23.1% / 5/13 = 38.5% |
| Pilot (13) | **A+** | **7/13 = 53.8%** | **3/13 = 23.1%** |

A+ has 14 failing runs (pilot 6, sample 8), all at binding (`goi_sai_api`), none at oracle: 9 `context.table` (python-docx), 4 `getRequestUrl()` before `execute()` (algorand-sdk), 1 boolean setter false (algorand-sdk). Every A+ failure stops at binding on the five-stage ladder.

UT specifications describe what behaviour to check, not how to call the framework. None of the 415 UT cases mentions `context` in behave or `getRequestUrl()` (searching `input`, `expected`, `steps`, `precondition`); "execute" is only an ordinary step verb. In coding, 296/415 (71.3%) merely repeat scenario Examples. On the two `*_paths` features, UT cases check a different object than the scenario (URL paths vs. returned content); the two sample failures (`v2algodclient_paths.feature:34`, `:58`) lie there. Adding UT specifications does not change the bottleneck (14/14 binding); seeing the implementation or running tests (branch B, gate 2) helps, not more detailed behaviour text.

#### Answer to RQ1

Combining both E1 runs and A+ (pilot and sample): **72/73 failing runs fail at binding or API calls = 98.6% (exact 95% CI [92.6; 99.97])**. Scope: E1 two runs (59 cases) and A+ pilot + sample (14 cases); classifier Hiền; independent reviewer Thuỳ Anh agreed on 73/73 (`work/WS3-thuyanh/review_fail_causes.md`). Five-stage ladder over 73 failures: generation 0 — compilation 0 — binding 72 — execution 0 — oracle 1. **Evidence type:** descriptive — aggregate of E1 two runs and A+ (different machine, account, and date).

DevBench (PRD-style requirements) is a separate RQ4 case study (Hào), not merged into 72/73. Of 52 UT cases from two repositories (idcenter 20, java_heap 32), all compile; 12 stop at binding because the UT specification refers to non-existent components (all java_heap); 40 execute, 38 satisfy the oracle, and 2 fail at oracle due to PRD contradictions (idcenter). Thus 12/14 non-passing cases stop at binding and 2/14 at oracle—same direction, descriptive and separate (`work/WS4-hao/bao_cao/so_lieu.md`, §6.3.3).

**Interpretation.** The first bottleneck is binding: 72/73 failing runs stop there, direct cause classified as API/framework call error. Some still reach checks (6 `context.table` fail at an assertion, 2 compare raw URL strings), so checking was not absent everywhere. The data **do not allow a conclusion about oracle strength**: binding errors hide most checking, and cases reaching checks fail because expectations depend on the wrong API/framework call. The benchmark labels all failures `assertion_failure`; trusting labels alone would blame the oracle, whereas reading cases shows 72/73 binding errors. This underpins C2 and gate 2 (static rules plus sandbox).

**Limitations.** Two projects (python-docx, algorand-sdk), one model (gpt-6.1-sol via Codex), one to two runs per arm; labels AI-proposed, approved by Hiền, independently reviewed by Thuỳ Anh; 72/73 uses only the first A+ sample run (`results/Aplus2`), with `Aplus2r2` outside scope. The conclusion is scoped to test writing and does not generalize to all test generators.

### 4.2 RQ2: Code visibility and specification-prioritized prompting

Across two paired E1 runs on the same 180 instances, code visibility improved Pass@1 (158/180 to 173/180 and 159/180 to 171/180), while KillComplete (KC) increased more modestly (86/180 to 94/180 and 90/180 to 99/180); neither run-specific KC comparison reached the prespecified significance threshold (p=0.096 and 0.064). A post-hoc pooled analysis estimated gains of 7.5 percentage points in Pass (95% CI [3.5, 12.3]) and 4.7 in KC (95% CI [0.6, 9.0]). The primary E1 comparisons used two-sided exact McNemar tests within each run, with project-stratified feature-cluster bootstrap confidence intervals. In the preliminary B-norun comparison on 45 python-docx instances, Pass was 84.4%, 84.4%, and 94.4% for A, B-norun, and B, respectively; the corresponding KC rates were 46.7%, 40.0%, and 55.6%. A and B are means over both E1 runs on those same instances, whereas B-norun used one run (13/45 instances generated in a later quota-separated session with the same configuration). B-norun had no successful test-execution session. This suggests a role for execution feedback but does not isolate the mechanisms across the full benchmark.

In E2, all 30 tests in each arm passed on correct code; seeded-fault detection was 26/30 in the mutated-workspace arm versus 30/30 in the correct-workspace arm (p=0.125). No test met the prerequisite for fault-copy labeling, so the zero observed counts do not establish the absence of fault copying in the population. The sample was selected from instances for which B passed and killed the selected mutant in both E1 runs; 16 of the 30 mutants were ReturnValue mutants. Different execution environments and the absence of verified evidence that the agent read the mutated statement further limit inference. The four missed seeded faults despite passing on correct code illustrate why executability alone is not evidence of an adequate oracle.

In the protocol-defined extension, prioritizing the scenario increased M1 (passing on correct code and killing the seeded mutant) from 245/320 to 280/320 (+10.9 percentage points; 95% CI [5.4, 16.6]; two-sided feature-cluster sign-flip p=0.0007). The 320 paired observations represent run–instance combinations across 173 distinct instances. Failures on correct code increased from 20/320 to 25/320; no fault copying was identified in either arm (AI-proposed labels, reviewed by one human). These latter outcomes are descriptive. The results support improved seeded-fault detection with specification-prioritized prompting, with a trade-off in correct-code failures; not all such failures are oracle errors.

### 4.3 RQ3: Passing Tests, Coverage, and Surviving Mutants

On the outcome ladder, RQ3 examines the gap from *Pass* to *KillComplete*: conditioned on `passed = true`, how often do passing tests miss reference mutants, how well do coverage and API overlap predict KC, and why do mutants survive? E1 and A+ summaries are *descriptive*; surviving-mutant reachability and historical Gate 4 simulation are *post-hoc*.

#### Passing Does Not Imply Fault Detection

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

#### Why Mutants Survive and Gate 4 Validation

Classifying surviving mutants in passing, non-KC E1 tests (*post-hoc*) shows that most survive because tests never reach the mutated lines: **3,394/3,636 (93.3%)** unreached vs. 242 (6.7%) executed-but-unchecked in `python-docx` (tests often build minimal documents instead of loading fixtures), and **887 (68.0%)** unreached vs. 422 (32.0%) unchecked in `algorand-sdk` (mostly return-value and conditional mutations). Thus, weak fault detection stems mainly from missing input diversity and execution paths rather than solely weak assertions.

On historical passing runs (*post-hoc*), sampling $k=10$ mutants per test flags ~50% of non-KC tests at ~8% mutation cost. In the *protocol-specified* held-out study (BG-09, 38 pairs), $P(\text{KC}_{\text{outside}} \mid \text{pass})$ rose from 15/33 (`control`) to 24/38 (`gates`), lifting `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions—reflecting the combined G2/G4 gate-and-repair workflow.

> **[CHƯA CÓ: Thuỳ Anh, `work/WS3-thuyanh/arxiv/`]** RQ4, UT specifications: coding of 415 UT cases, A+ vs A, UTQ-01 (~800 words)

## 5 The verification gates

A paired confirmatory study with a protocol frozen before generation compared one-shot A+ generation with A+ followed by G2 (static checks and correct-code sandbox execution) and G4 (sampled mutation feedback), each allowing one repair. Both arms shared newly generated UT specifications from a generative BA tool. Ten mutants per effective pool were fixed before generation; the primary endpoint, outside-sample KillComplete, required passing on correct code and killing every mutant outside this feedback sample. Held-out status applies to instance IDs, not features or repositories. Two of the planned 40 instances were excluded symmetrically after their shared BA feature reached the approved budget cap.

Across 38 pairs in 13 feature clusters, outside-sample KillComplete increased from 15/38 to 24/38 (+23.68 percentage points; 95% project-stratified cluster-bootstrap CI [11.11, 36.84]; exact two-sided feature-cluster sign-flip p=0.015625). Nine pairs improved and none deteriorated. An independent reanalysis matched all primary counts and the p-value; the slight upper-CI difference was reproduced by changing cluster traversal order. Pass increased from 33/38 to 38/38. Mean outside-sample recall among passing tests increased from 82.35% (n=33) to 97.05% (n=38), with different passing subsets. Static checks flagged only two of the six initial G2 execution failures; sampled-mutation warnings decreased from 15/38 before G4 repair to 2/38 at the final candidate on the same feedback sample. These secondary observations are descriptive, not independent confirmatory tests. A post-hoc audit of repair paths found that four of six pairs receiving only G2 repair and five of fifteen receiving only G4 repair improved outside-sample KC; none of the seventeen pairs without repair improved, and no pair received both repairs. All four G2-only improvements occurred in algorand-sdk, and all five G4-only improvements occurred in python-docx. Repair paths were determined by initial gate outcomes, not randomized, so these counts cannot identify individual causal gate effects.

The frozen BG-08 protocol specified G2/G4, one primary endpoint and one test. The group retained two arms because of a single-account call budget and the submission schedule (a rationale documented retrospectively, not in the original protocol). G1 belongs to the BA tool and was studied separately with UTQ-01; the two BG-09 arms shared UT specifications. G3 targets potentially faulty code, whereas BG-09 used correct code; the scenario-as-authority prompt was studied separately in y1-mo-rong (C3), but G3 was not implemented as an independent semantic check here.

A descriptive post-hoc comparison of the 21 changed candidates (AI-proposed labels reviewed by one human through discussion) identified 11 API changes, 13 fixture changes, 12 added-assertion cases, and seven cases involving potentially meaning-altering changes to expectations or checks; labels overlap. Of the seven, three were judged consistent with the scenario (one conditional on fixture identity), three remained inconclusive, and one narrowed the check from an executed request to a constructed URL. The latter nevertheless had higher final outside-sample KC than its paired control, illustrating that mutation adequacy alone does not guarantee preservation of requirements. This analysis neither isolates individual gate effects nor evaluates G3.

In a descriptive post-hoc comparison, two available independent one-shot candidates (control and the initial gates candidate, before feedback, with the same A+ task and UT specification) were selected by Pass, breaking ties in favor of control. Outside-sample KillComplete remained 15/38, even with oracle selection by the better KC of the two (an upper bound), versus 24/38 for final gates. Two one-shot generations used 11.43 million observed tokens versus 9.03 million for gates (one gates session has missing token counts). On this sample, one extra generation alone did not account for the improvement; this comparison was not protocol-specified or budget-matched, does not cover three or more attempts, and does not isolate gate effects.

Observed generation/repair tokens increased from 5.54 to 9.03 million (approximately 63% higher), with one gates session missing token counts; shared BA expenditure was 4.17 million observed tokens, with incomplete accounting, and must not be counted twice. The final-candidate benchmark false-positive rate was 0/24 in the gates arm by construction of the mutant pool; it is not independent evidence of business-oracle correctness. The pre-G4-repair benchmark false-positive rate was unavailable in the original BG-09 analysis; a descriptive post-hoc cross-check of archived BG-09 and #102 outcomes yields 0/19, with no sample/full-pool outcome discrepancies. This remains a consequence of the benchmark definition; contract-level false-discovery estimates remain unavailable. The result estimates the complete G2/G4 repair-and-feedback procedure conditional on access to UT specifications, not individual gate effects or the incremental value of UT specifications; no gates-without-UT arm was included. G2 execution feedback exposes behavioral information about correct code, consistent with C1, while G4 mutation diffs reveal some implementation information. With one generation attempt in the control and up to two repairs in the intervention, no protocol-specified budget-matched control separates the effect of additional attempts from gate-specific feedback. Industrial effectiveness and generalization beyond the two projects and one model remain unestablished.

## 6 Case Study and Department Assessment

### 6.1 Case Study: UT Specifications from Prose PRDs (DevBench)

Req2Test-Bench inputs are structured Gherkin scenarios, whereas real requirements are usually prose. We therefore ran the generative BA tool on the PRDs of two DevBench Java repositories (`idcenter`, `java_heap`), selected among five for PRD clarity and for tests that need no external services, and translated its 52 UT specification cases into JUnit (AI-assisted, reviewed by one author). *Descriptive.*

| Repo | Generated | Compiled | **Bound** | Executed | **Passed** |
|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 |
| java_heap | 32 | 32 | 20 | 20 | 20 |
| Total | 52 | 52 | **40** | 40 | **38** |

**Binding, not the oracle, is the main failure stage.** All 12 unbound cases (java_heap) require components absent from the implementation: the tool turned the PRD's performance-measurement goals into functional modules with their own interfaces. **Both oracle failures sit on a PRD contradiction the tool had detected.** For `idcenter`, the PRD says the command generates *N* IDs but also that a count of 100 yields a 200-line file. The tool raised this as an open question at the SRS stage, yet the UT specification silently chose "exactly N IDs" and kept the cases active. Overall, 43/52 cases agree with the PRD. Line coverage rose by 19.8 points (idcenter) and 27.0 points (java_heap), but mutation testing was not run, so fault detection is unknown.

As on Req2Test-Bench, where 72/73 failing runs broke at API or framework calls, 12/14 non-passing DevBench cases stop at binding, through a different mechanism: the specification is written from the PRD before any code exists. The counts use different units, so only the direction is comparable. Limitations: two small repositories, one tool run each, and a single human reviewer of the AI-proposed labels.

### 6.2 Department Assessment

To address the last part of RQ4, the tool's primary developer (P1) reviewed a package of BG-09 results on public benchmarks: aggregate numbers copied from the result report, including both the improvement and the roughly 63% higher observed generation-and-repair token cost, plus two illustrative cases selected by a rule committed before results existed. P1 answered a five-point Likert form and three open questions on 16 December 2026 and consented to anonymous use. *Descriptive; one respondent.*

| Item | Statement about the verification gates | Score |
|---|---|---|
| L1 | I trust gated tests more than one-shot tests | 5 |
| L2 | Gate reports are useful to test reviewers | 5 |
| L3 | The added cost (waiting time, tokens) is acceptable | 4 |
| L4 | The gates could be adopted in the department's process | 5 |

All four items were rated agree or strongly agree. P1 recommended keeping all four gates (M1); this is an opinion, since BG-09 and the package measured only G2 and G4. P1 would require human review for decisions that change the specification or source of truth (M2), consistent with the earlier interview answer [B §8], without per-gate thresholds. P1 expected gates to reduce token use indirectly through faster fault tracing (L2); the measured BG-09 cost was higher, so we report this as an expectation next to the measurement. Adoption (L4) was conditioned on having a project ready to use an AI-based process (M3).

**Limitations.** P1 develops the BA tool and may favor it; the form therefore asked about the verification gates, not tool quality. One respondent, two cases and public artifacts provide preliminary expert opinion, not independent industrial validation. No case where gates hurt existed (empty N2 group), and contract-level false alarms were not labeled (N4 undetermined).

## 7 Discussion

### 7.1 Synthesizing the Outcome Ladder

Two bottlenecks govern agent-generated tests. **Before passing**, failures are overwhelmingly API/framework binding errors (72/73 across E1 and A+). Code visibility raises Pass@1 mainly by enabling test execution: disabling execution (`B-norun`, 45 `python-docx` instances, single preliminary run) drops Pass@1 back to target-hidden levels (84.4% vs. 84.4%). Adding unverified prose UT specifications from the generative BA tool did not produce a detectable KC gain over run-to-run variability on 45 instances—consistent with our coding of 415 UT cases showing 71.3% repeat scenario examples and 25.8% are untestable against the scenario target.

**After passing**, nearly half of E1 passing tests still miss reference mutants ($P(\text{KC}\mid\text{pass})=54\text{--}58\%$), mostly on unreached lines (93.3% in `python-docx`, 68% in `algorand-sdk`). On buggy code, a "scenario-is-truth" prompt increases M1 by +10.9 pp without increasing observed fault copying (clean-code failures rise from 20/320 to 25/320). Wrapping A+ in bounded G2/G4 verification and repair (BG-09) raises `KC_outside` from 15/38 to 24/38 ($p=0.0156$) at ~63% higher observed generation/repair tokens and additional gate runtime.

### 7.2 Methodological Lesson: Self-Correcting Our Initial RQ1 Diagnosis

In our milestone analysis, Req2Test-Bench labeled 100% of failures as `assertion_failure`, initially suggesting an *oracle* bottleneck. Manual inspection of all 73 failing traces (independently verified 73/73) overturned this: 72/73 were binding errors (59 overwriting Behave's reserved `context.table`, 6 calling `getRequestUrl()` before `execute()`, 4 passing `false` to boolean setters), and only 1 was an oracle defect. This re-diagnosis shifted our intervention toward Gate 2 static and sandbox checks and underscores the risk of accepting coarse benchmark labels unverified.

### 7.3 Implications for the Department

Within public-benchmark scope (not a production enterprise deployment), three steps follow: (1) enrich UT specifications with boundary/negative cases, preserve open-question flags instead of silently resolving contradictions (as seen in DevBench `idcenter`), and keep advisory checks like UTQ-01 in human review; (2) adopt gates incrementally—Gate 2 (static + sandbox) first, Gate 3 prompting whenever agents see code, and Gate 4 sampled mutation selectively on critical modules where ~63% extra token cost is acceptable; (3) never rely on Pass@1 alone as an acceptance criterion.

## 8 Threats to Validity

**Construct validity.** KillComplete depends on developer reference tests and uses automatically generated mutants rather than real production defects. Clean-code failure is an indirect false-alarm proxy; failure-stage and M2 labels were AI-proposed and human-reviewed (one reviewer for `y1-mo-rong`). UT coding inter-rater agreement was moderate before adjudication ($\kappa=0.63$, 95% CI [0.42, 0.83]; lower on the medium batch 0.58 than pilot 0.80), and 391/415 cases were reviewed in groups rather than individually.

**Internal validity.** A vs. A+ (and E2 vs. E2ctrl) ran on different hosts, accounts, and dates, with 6/45 quota-interrupted retries in A+ run 2 (`y1-mo-rong` and BG-09 interleaved arms on the same host). A+ noise comparison, reachability, historical gate ceilings, and UTQ-01 are *post-hoc* (the 7-instance Gate 1 subset is an optimistic selection). In BG-09: (i) `gates` received up to two repairs and ~63% more observed tokens without a prespecified budget-matched control. A *post-hoc*, descriptive reanalysis (`bg09-best2`, no hypothesis test) comparing `gates` against two independent one-shot generations (`control` plus initial `gates`) found that even selecting the best of two samples with oracle mutant knowledge still yielded `KC_outside` 15/38 (11.4M observed tokens) vs. 24/38 for `gates` (9.0M tokens); however, this covers only two draws and does not replace a prespecified budget-matched arm; (ii) both Gate 4 (mutant diffs from $S_i$) and Gate 2 (sandbox error logs on clean code, analogous to arm B execution in E1) leak target behavior; (iii) BG-09 measures the bundled G2/G4 workflow and cannot isolate single gates—omitting G1/G3 from BG-09 was driven by quota and schedule limits (documented post-protocol; G3 was studied in `y1-mo-rong`, G1 via UTQ-01); (iv) 2/40 instances were symmetrically excluded for BA call-cap exhaustion, and held-out splits are by instance ID, not feature or repo.

**External validity.** All experiments (including C1 and C3) used one model (`gpt-6.1-sol`, Codex 0.161.0) on two Req2Test-Bench projects and two small DevBench Java repos; cross-model replication is future work. Proprietary company RF/DD specifications are under NDA; DevBench PRDs only partially bridge the Gherkin–prose gap. Department-tier inputs (BG-07, BG-10) reflect a single practitioner on public artifacts with direct stakes: P1 is both the primary BA-tool developer and sole BG-10 evaluator, while one team member (`[H]`) acted simultaneously as interviewer, supplementary informant, and UTQ-01 author. Thus, department feedback represents preliminary expert opinion rather than independent industrial validation.

**Conclusion validity.** Sample sizes limit power (180 in E1, 45 in A+, 38 pairs / 7 nonzero clusters in BG-09, where exact two-sided $p \ge 2/128$). Pooled E1 estimates are *post-hoc* and do not establish per-run KC significance. Two runs provide only coarse variance estimates, and bootstrap upper bounds vary in the third decimal place with cluster traversal order (e.g., BG-09 36.67 vs. 36.84 pp), without altering conclusions.

## 9 Conclusion

We asked whether tests that a coding agent writes from requirements and UT specifications detect faults, and what a department needs before trusting them. The short answer: passing is not enough, and checking each test by execution and by a few seeded faults, then letting the agent repair it, helps. Four findings support this.

- **Failures concentrate at binding (RQ1).** 72/73 failing runs stop at API or framework binding, so failure analyses should read the failing stage instead of trusting benchmark outcome labels.
- **The benefit of seeing code comes from executing tests (RQ2).** Pass@1 rises consistently; fault detection rises less, and in a preliminary ablation, disabling execution removed the gain.
- **Passing is not enough (RQ3).** About half of the passing tests leave a developer-killed mutant alive.
- **Gates, not specifications alone, moved fault detection (RQ4).** UT specifications by themselves did not move KillComplete beyond run-to-run variability. The G2/G4 repair-and-feedback workflow did, on held-out pairs, at a measurable token cost. We attribute the effect to the whole workflow, not to an individual gate.

**What the department can use now.** Let agents execute their tests; add a fault-detection check beyond Pass; start the gates in warning mode and block only changes that touch the specification or the source of truth, as the department's tool developer suggested; keep the UT-quality rule (UTQ-01) advisory until it is measured out of sample.

**What was handed over.** The department's documents and code are under NDA, so every run used open-source repositories. We handed the department three things: the UTQ-01 rule and a proposal that places Gates 2–4 in the tool's test-generation loop, submitted as a pull request for the department's review; a command-line gate runner (v0.3), which a department developer re-ran offline and which reproduced the confirmatory warning counts (2/38 for Gate 2, 15/38 for Gate 4); and an anonymous expert assessment (Likert 5, 5, 4, 5). [Signed note of the department, to be filled after 18/12: the head of the department confirmed the study scope, reviewed the main results, and agreed to publication of aggregate results under the names "the company" and "the department".] None of this measures effectiveness on the department's own projects.

**Future work.** Replicate C1, C3 and the gates with another model under a protocol committed in advance; separate the gates from a budget-matched control with several attempts; label Gate 4 warnings against business contracts; keep versioned test snapshots so that assertions bent toward the code can be flagged (Gate 3); measure the catch rate of UTQ-01 on unseen UT specifications that contain untestable cases (a first held-out sample of 50 had none); and run the gate runner in warning mode on a real module once a data agreement allows it.

## Data Availability

> **[CHƯA CÓ: Lưu, `work/WS5-luu/arxiv/`]** public repository, Zenodo DOI, make_tables.sh (~300 words)

## Author Contributions (CRediT) and AI Usage Disclosure

Contributions follow CRediT based on self-declared roles from all seven team members audited against repository artifacts. Members who only reviewed AI-proposed labels do not claim *Formal analysis* for labeling.

| CRediT Role | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | no | x (BG-10) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (M2) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x | no | | x (BG-10) | | |

**AI Usage Disclosure.** We separate *experimental subjects*—the LLM inside the generative BA tool (`gpt-6.1-sol`, `medium`) and the coding agent (`Codex CLI 0.161.0`, `gpt-6.1-sol`, `high`) executed under frozen protocols—from *research assistants* (Claude / Claude Code; one member also used Codex and ChatGPT) used to draft offline scripts, parse logs, propose initial qualitative labels, and draft text. On the primary host, Claude Code packaged run batches, executed mutation scoring across all experiments and BG-09, and ran one read-only Codex audit session (Dec 14; not an experiment). Every reported number is reproduced offline by committed scripts (`make_tables.sh`) without calling any LLM. All AI-proposed labels (73 failure causes, 415 UT cases—24 reviewed individually and 391 in groups—M2 checks, interview codes, 21 BG-09 repair diffs) were reviewed by human authors; the 51-case inter-rater recoding ($\kappa$) was performed entirely manually and blinded without AI. Each author verified scripts and outputs and takes full responsibility for their sections.

## References

[1] Liang et al. (2026). LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence. arXiv:2610.05001.

[2] Walczak et al. (2026). Impact of code context and prompting strategies on automated unit test generation with modern general-purpose large language models. Journal of Systems and Software.

[3] Moradi Dakhel et al. (2024). Effective test generation using pre-trained Large Language Models and mutation testing. Information and Software Technology.

[4] Alagarsamy et al. (2024). A3Test: Assertion-Augmented Automated Test case generation. Information and Software Technology.

[5] Huang et al. (2026). Measuring the Influence of Incorrect Code on Test Generation. Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE '26).

[6] Zhao et al. (2026). Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests. Proceedings of the ACM on Software Engineering.

[7] Navarro and Ibarra (2026). Automatic test case generation using natural language processing: A systematic mapping study. Information and Software Technology.

[8] Fischbach et al. (2023). Automatic creation of acceptance tests by extracting conditionals from requirements: NLP approach and case study. Journal of Systems and Software.

[9] Alagarsamy et al. (2025). Enhancing large language models for text-to-testcase generation. Journal of Systems and Software.

[10] Binamungu and Maro (2023). Behaviour driven development: A systematic mapping study. Journal of Systems and Software.

[11] Hassani et al. (2026). From law to Gherkin: A human-centred quasi-experiment on the quality of LLM-generated behavioral specifications from food-safety regulations. Information and Software Technology.

[12] Ferreira et al. (2025). Acceptance Test Generation with Large Language Models: An Industrial Case Study. 2025 IEEE/ACM International Conference on Automation of Software Test (AST).

[13] Milchevski et al. (2025). Multi-Step Generation of Test Specifications using Large Language Models for System-Level Requirements. Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 6: Industry Track).

[14] Qi et al. (2026). Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements. arXiv:2610.36584.

[15] Li et al. (2024). Prompting Large Language Models to Tackle the Full Software Development Lifecycle: A Case Study. arXiv:2403.08604.

[16] Ma and Eisty (2026). From Business Requirements to Test Assertions: Evaluating LLM-Generated Oracles on Real Bugs. arXiv:2607.10277.

[17] Schwartz et al. (2018). Investigating faults missed by test suites achieving high code coverage. Journal of Systems and Software.

[18] Zhu et al. (2021). How to kill them all: An exploratory study on the impact of code observability on mutation testing. Journal of Systems and Software.

[19] Ba et al. (2026). Metamorphic Coverage. Proceedings of the ACM on Software Engineering.

[20] Zhao et al. (2026). Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study). Proceedings of the ACM on Software Engineering.

[21] Papadakis et al. (2019). Mutation Testing Advances: An Analysis and Survey. Advances in Computers.

[22] Alshahwan et al. (2024). Automated Unit Test Improvement using Large Language Models at Meta. Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE 2024).

[23] Harman et al. (2025). Mutation-Guided LLM-based Test Generation at Meta. Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE 2025).

[24] Sch\"afer et al. (2024). An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation. IEEE Transactions on Software Engineering.

[25] Chen et al. (2024). ChatUniTest: A Framework for LLM-Based Test Generation. Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE 2024).

[26] Nan et al. (2025). Test Intention Guided LLM-Based Unit Test Generation. Proceedings of the 47th International Conference on Software Engineering (ICSE 2025).

[27] Barr et al. (2015). The Oracle Problem in Software Testing: A Survey. IEEE Transactions on Software Engineering.

[28] Wang et al. (2026). Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software. Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE 2026).

[29] Konstantinou et al. (2024). Can we find bugs using LLM-generated oracles?. arXiv:2410.21136.

[30] Dinella et al. (2022). TOGA: A Neural Method for Test Oracle Generation. Proceedings of the 44th International Conference on Software Engineering (ICSE 2022).

[31] Bodicoat et al. (2025). Understanding LLM-Driven Test Oracle Generation. 2025 2nd IEEE/ACM International Conference on AI-powered Software (AIware).

[32] Runeson and H\"ost (2009). Guidelines for Conducting and Reporting Case Study Research in Software Engineering. Empirical Software Engineering.

[33] M\"undler et al. (2024). SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents. Advances in Neural Information Processing Systems 37 (NeurIPS 2024).

[34] Popper (2002). The Logic of Scientific Discovery. Routledge.

[35] Hevner et al. (2004). Design Science in Information Systems Research. MIS Quarterly.

[36] Peffers et al. (2007). A Design Science Research Methodology for Information Systems Research. Journal of Management Information Systems.
