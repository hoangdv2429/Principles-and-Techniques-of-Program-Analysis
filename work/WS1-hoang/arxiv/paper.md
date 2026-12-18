# Toward More Reliable Agent-Generated Tests from Requirements: Failure Analysis and Verification Gates

Đỗ Việt Hoàng, Lê Hoàng Duy, Trần Tuấn Việt, Ngô Văn Tấn Lưu, Đoàn Chính Hào, Đinh Thuỳ Anh, Nguyễn Thị Thu Hiền  
Hanoi University of Science and Technology

## Abstract

Tests written by LLM agents often pass without catching faults. We therefore call a test reliable only if it catches the faults that the developers' own tests catch, not merely if it passes. On 180 scenarios from two Req2Test-Bench projects, 158 agent-written tests passed on correct code, but only 86 caught every seeded fault that the developers' own tests catch. Apart from Req2Test-Bench, the work we surveyed mostly scores requirement-derived tests by syntax, similarity or user perception; none scores unit-test (UT) specifications by the faults the resulting tests detect, together with the cost of checking those tests. We study this for a company department that develops a generative BA tool writing such specifications. Our approach runs each test on correct code and on ten seeded faults, then lets the agent repair it. In a confirmatory run on 38 held-out scenarios, with the protocol committed before generation, this raised the number of tests catching all remaining reference faults from 15 to 24 (exact p = 0.0156; 95% CI [+11.1, +36.8] percentage points), at about 63% more generation tokens. Generating twice and keeping the better test stayed at 15 (post hoc). Three further results show why checks are needed: 72 of 73 failing runs break at API or framework binding; showing the agent the implementation raises the pass rate in two runs (158→173 and 159→171 of 180) without a significant per-run gain in fault detection; and UT specifications alone showed no difference beyond run-to-run variability. The gain belongs to the whole check-and-repair workflow and was measured with one model on two open-source projects. A tool developer at the department rated it favourably and reproduced the check reports offline.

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

We evaluate agent-based test generation along an eight-stage outcome ladder: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. Four research questions span public benchmarks (RQ1–RQ3) and industrial applicability (RQ4):

- **RQ1 (Failure stages):** Where on generation → compilation → binding → execution → oracle do agent-generated tests fail, and at what rate? *(E1, A+, DevBench)*
- **RQ2 (Code visibility and prompting):** How do code visibility (clean or buggy) and a "scenario-is-truth" instruction change Pass@1, KillComplete@1 (KC), seeded-fault detection (M1), and fault copying (M2)? *(E1 2 runs, E2, prompt experiment on buggy code)*
- **RQ3 (Pass, coverage, surviving mutants):** Among passing tests, how well do Pass and coverage predict KC, and why do mutants survive (unreached vs. unchecked)? *(E1, A+, Gate 4, confirmatory run)*
- **RQ4 (UT specs and gates):** Do generative BA tool UT specifications—before and after verification gates—improve fault detection, at what cost, and how does the tool developer assess applicability? *(two A+ runs, confirmatory run, department assessment)*

Every result carries one of three evidence tags: *protocol-specified* (locked before generation/scoring), *descriptive* (counts/coding without testing), or *post-hoc* (chosen after inspecting outcomes).

#### Contributions

| ID | Contribution | Primary Evidence (Evidence Type) |
|---|---|---|
| **C1** | Replicated evidence (two E1 runs) that code visibility aids API/framework binding via execution rather than oracle strength; the no-execution arm (45 `python-docx` instances, 1 preliminary run) returns Pass@1 to target-hidden levels. | E1 Pass@1: 158→173, 159→171 of 180 ($p<0.001$); per-run KC@1: 86→94 ($p=0.096$), 90→99 ($p=0.064$) (*protocol-specified*); pooled KC +4.7 pp [0.6, 9.0] (*post-hoc*); no-execution arm Pass@1 84.4% vs. A 84.4% (*protocol-specified*, prelim.). |
| **C2** | Benchmark labels mask the true failure stage (100% `assertion_failure`, yet 72/73 are API/framework binding errors), motivating a static check whose historical gain is a post-hoc ceiling. | 72/73 failures in E1 (2 runs) + A+ are binding/API errors (73/73 reviewer agreement; *descriptive*); `context.table` static repair ceiling (*post-hoc*). |
| **C3** | On buggy code, a "scenario-is-truth" prompt raises seeded-fault detection without raising observed fault copying, trading off more clean-code failures. | M1: 245→280/320 (+10.9 pp, 95% CI [5.4, 16.6], $p=0.0007$; *protocol-specified*); clean-code failures 20→25/320; fault copying 0/320 in both arms (1 reviewer; *descriptive*). |
| **C4** | Evaluation of a generative BA tool's UT specifications using KC and run-to-run variability, plus a four-gate verification design, of which Gates 2 and 4 were tested together on held-out pairs. | A+ vs. A (45 instances, 2 runs): no gain beyond run-to-run variability (*post-hoc*); confirmatory run (38 held-out pairs): `KC_outside` 15→24/38 (+9/38, $p=0.0156$; *protocol-specified*). |

Three caveats apply: C1 does not claim per-run KC significance (pooling is post-hoc); C3 pairs M1 with clean-code failures and single-reviewer M2 labels; C4 evaluates bundled Gates 2+4 rather than isolated gates, and C1/C3 used one model (`gpt-6.1-sol`).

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

## 3 Proposed Method and System Architecture

> **[CHƯA CÓ: Việt, `work/WS6-viet/arxiv/`]** the proposed four-gate verification method and the architecture of the gate runner V1.0 (CLI core, Behave adapter, inputs and outputs; figure from Code/architecture.svg), ~300-400 words, file work/WS6-viet/arxiv/architecture.md

## 4 Experimental Design

### 4.1 Benchmarks, Arms, and Configuration

Our primary benchmark is **Req2Test-Bench** (v1.1.0, `c0d7138`): each instance is a Gherkin scenario scored on clean code (`Pass@1`) and developer-killed mutants (`KillComplete@1`, KC) across **python-docx** (Python, Behave) and **algorand-sdk** (Java, Cucumber); Kapua was excluded due to host limits. As a prose-requirement case study, we evaluate two **DevBench** Java repos (DevEval `bb593c1f`: `idcenter`, `java_heap`), reported separately under RQ4.

All test generation uses **Codex CLI 0.161.0** with `gpt-6.1-sol` (`high` reasoning, ChatGPT Plus); the **generative BA tool** (A+, confirmatory run, DevBench) uses the same model (`medium`) through BRD, SRS, basic design, and detailed design with UT specs without human answers. Scripts pause near 5-hour/weekly quotas and retry interrupted instances (one quota reset in E1; 6/45 retries in A+ run 2, all `algorand-sdk`). Both E1 runs used the primary host; the two A+ runs used a second host/account; all mutation scoring ran on the primary host.

*Table 1. Experiments, single-variable interventions, samples, primary tests, and evidence types.*

| Experiment | Comparison | Sample | Primary Test & 95% CI | Evidence Type |
|---|---|---|---|---|
| **E1 (2 runs)** | A (target-hidden) vs. B (sees code), 2 runs | 180 (123 `python-docx`, 57 `algorand-sdk`), 80 features, seed 20261118 | Exact two-sided McNemar/run for Pass & KC (4 unadjusted); stratified feature-cluster bootstrap (10k, seed 20261118) | *protocol-specified* (pooled: *post-hoc*) |
| **No-execution arm** | Sees code, no test run vs. A, B | 45 `python-docx`, 1 run | Paired comparison; cluster bootstrap | *protocol-specified* (prelim.) |
| **Two A+ runs** | A+ (A + UT specs) vs. A, 2 runs | 45 (24 `python-docx`, 21 `algorand-sdk`), 15 features, seed 20261120 | Discordance vs. same-arm noise; within-instance permutation (100k, seed 20261124) | Sampling *protocol-specified*; noise *post-hoc* |
| **Prompt exp. (buggy code)** | `E2p` ("scenario-is-truth") vs. `E2o` | 320 pairs, 3 waves (173 instances) | Two-sided feature-cluster sign-flip on M1; unstratified cluster bootstrap (10k, seed 20261128) | M1 *protocol-specified*; M2/clean-fail *descriptive* |
| **Confirmatory run** | `gates` (A+ with G2, G4, $\le 2$ repairs) vs. `control` | 38 held-out pairs (20 `python-docx`, 18 `algorand-sdk`), 13 features (40 sampled; 2 symmetrically excluded) | Exact two-sided feature-cluster sign-flip on `KC_outside` (7 nonzero clusters); stratified cluster bootstrap (10k, seed 20261207) | `KC_outside` *protocol-specified*; Pass/recall/warnings/cost *descriptive* |

### 4.2 Metrics, Statistical Rules, and Run-to-Run Variability

The unit of analysis is the paired instance, clustered by **feature file**. Metrics are Pass@1, five-stage failure labels, KC@1, M1 (pass clean code and kill seeded mutant), M2 (fault copying), false alarms (clean-code failures on buggy code; benchmark FPR and contract FDR in the confirmatory run), $P(\text{KC}\mid\text{pass})$, AUC (`coverage_j`/`api_f1`), `KC_outside` (killing $G_i\setminus S_i$, excluding the 10-mutant Gate 4 sample $S_i$), and cost. When $p\ge 0.05$, we report *no difference detected* (with CIs), never equivalence.

Repeating E1 on all 180 instances (*descriptive*) showed Pass@1 agreement on 173/180 (96.1%, A) and 170/180 (94.4%, B), and KC@1 agreement on 168/180 (93.3%, A) and 161/180 (89.4%, B), highest variance in `algorand-sdk`. The A–B KC direction changed on 25 instances, always involving a tie (no strict reversal). We thus avoid single-instance claims and benchmark A+ against same-arm noise.

### 4.3 Two-Tier Measurement and Reproducibility

Evaluation spans (i) the **benchmark tier** (public repos, offline scripts across RQ1–RQ4) and (ii) the **department tier** (structured Likert and open-ended feedback from the BA tool's primary developer on confirmatory-run artifacts; no proprietary pilot due to NDA). Every experimental statistic is regenerated offline from committed logs and scoring receipts in our replication package without calling an LLM.

### 4.4 Methodological stance

Evaluation (RQ1–RQ3) follows post-positivism: outcomes are measurable but measurements carry error. Design (RQ4) follows Design Science Research. Every conclusion states what would make it wrong.

#### Post-positivism and falsifiability

No measurement yields true test quality: each run samples a model, and benchmark labels are one view. Four practices apply: paired controls (E1 180 pairs, exact McNemar; E2 vs E2ctrl; y1-mo-rong E2p vs E2o); one-variable changes (y1-mo-rong changes two prompt sentences; E1 changes code visibility, though A and B are not fully separated from feedback); repeated runs (E1r2, Aplus2r2); and reporting "no difference detected" rather than "no effect". For E1 KillComplete, run 1 gains 4.4 points (95% CI [−1.1; +10.9], p = 0.096), run 2 gains 5.0 (95% CI [+1.0; +9.6], p = 0.064), and the pooled post-hoc gain is 4.7 (95% CI [+0.6; +9.0]). Error is also non-random: the benchmark labels 100% of failures `assertion_failure`, yet 72/73 fail at binding or API calls; conclusions must be tied to measurement and coders.

Following Popper [34], a hypothesis states what observation would refute it. BG-08 requires p < 0.05 and a positive effect for "evidence of improvement"; the A+ versus noise-floor comparison was defined after inspecting data, so it is exploratory and "not detected" is descriptive. Preregistration before generation (y1-mo-rong; BG-08 counts a commit merged into `main` before the first model session) differs from locking the analysis protocol before opening results: E2 was generated on 21–22 November while its protocol was committed on 22 November and opened after labels were final. Preregistration prevents changing analyses after seeing results.

#### Verification gates as a Design Science artifact

Following Hevner et al. [35] and Peffers et al. [36], an artifact is evaluated on a real problem. The problem is that 72/73 failures stop at binding/API calls, the first bottleneck; the goal is fewer binding errors, higher KillComplete, and measured cost. Four gates are UT-specification filtering (1), static rules and sandbox execution (2), oracle constraints in the prompt (3), and sampled mutation checking with k = 10 (4). Old-data demonstrations estimate an upper bound; gate 1 on 7 post-hoc selected instances is optimistic. In the preregistered confirmation (BG-09), 40 instances lose 2 symmetrically when a shared UT feature hits the 20-call cap, leaving 38 pairs. Outside-sample KillComplete (KC_outside) rises from 15/38 to 24/38 (+23.68 percentage points; 9 improved, 29 unchanged, none worse; two-sided feature-cluster sign-flip p = 0.015625; 95% project-stratified cluster-bootstrap CI [+11.11; +36.84]). Pass rises from 33/38 to 38/38 and outside-sample recall on passing tests from 82.35% (n = 33) to 97.05% (n = 38). Observed generation/repair tokens are about 63% higher in gates (9,026,788 vs 5,539,572; one gates session lacks token counts), plus gate runtime; G2 and G4 effects are not separable. This is one-model, two-project benchmark evidence, not enterprise deployment. BG-10, an evaluation by the department's tool developer, had its questionnaire and case-selection rules approved before results; the package was sent on 16 December and the completed form returned on 16 December, before the 10:00 18 December deadline, with results under RQ4. The preregistered rejection condition—gates do not improve KC_outside—is not met.

#### Triangulation

Quantitative results are explained by case reading (73 failing runs) and UT coding (415 cases, five-label codebook, four labels used, no fault-case cases; 51-case recoding κ = 0.63, moderate; 9 disagreements before reconciliation, 0 after; six boundary cases remain). For example, 100% `assertion_failure` labels hide 72/73 binding errors: the number is a count, the reason comes from reading cases. Selection bias remains: Aplus2 was fixed before results (seed 20261120); only the 7 gate-1 instances were selected post-hoc. Estimates with confidence intervals, falsifiable hypotheses, and separation of confirmation from exploration constrain each other; the narrow scope (two projects, one model, one to two runs) justifies "not detected", not general truth.

> **[CHƯA CÓ: Thuỳ Anh, `work/WS3-thuyanh/arxiv/`]** relation to the original Req2Test-Bench study: what is inherited, what was changed, and which results are comparable with the original paper (per-project figures), ~200-300 words, file work/WS3-thuyanh/arxiv/original_study.md

## 5 Results and Discussion

### 5.1 RQ1: Where do requirement-generated tests fail?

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

### 5.2 RQ2: Code visibility and specification-prioritized prompting

E1 compared tests generated with the implementation hidden (A) or visible (B) in two paired runs on the same 180 instances. Pass@1 increased from 158/180 to 173/180 and 159/180 to 171/180; KillComplete (KC) increased from 86/180 to 94/180 and 90/180 to 99/180, neither KC comparison reaching the prespecified significance threshold (p=0.096 and 0.064; two-sided exact McNemar tests per run). Post-hoc pooling estimated gains of 7.5 percentage points in Pass (95% project-stratified feature-cluster bootstrap CI [3.5, 12.3]) and 4.7 in KC (95% CI [0.6, 9.0]). On 45 python-docx instances, the preliminary no-execution arm (visible code, no successful test execution) yielded Pass 84.4% and KC 40.0%, versus 84.4%/46.7% for A and 94.4%/55.6% for B (A/B averaged over both E1 runs; the no-execution arm ran once, 13/45 in a later quota-separated session with the same configuration). This suggests a role for execution feedback without isolating it across the benchmark.

In E2, both arms passed on correct code (30/30 each); seeded-fault detection was 26/30 with a mutated workspace versus 30/30 with the correct workspace (p=0.125). No test met the prerequisite for fault-copy labeling. The zero counts do not establish its absence. The selected sample favored instances with successful B tests and mutant kills in both E1 runs (16/30 ReturnValue mutants); environments differed, and agent access to the mutated statement was not verified. Passing alone did not ensure fault detection.

In the protocol-defined prompt experiment on buggy code, prioritizing the scenario raised M1 (pass and kill the seeded mutant) from 245/320 to 280/320 (+10.9 points; 95% CI [5.4, 16.6]; two-sided feature-cluster sign-flip p=0.0007). The 320 pairs are run–instance combinations across 173 instances. Correct-code failures increased from 20/320 to 25/320; zero fault-copy labels were identified in either arm (AI-proposed, human-reviewed). These descriptive outcomes qualify the improvement; not all correct-code failures are oracle errors.

### 5.3 RQ3: Passing Tests, Coverage, and Surviving Mutants

Conditioned on `passed = true`, RQ3 asks how often passing tests miss reference mutants, how well coverage predicts KC, and why mutants survive. E1/A+ summaries are *descriptive*; reachability and historical Gate 4 simulation are *post-hoc*.

#### Passing Does Not Imply Fault Detection

We compute $P(\text{KC}\mid\text{pass})$ and ROC-AUC of Jaccard line coverage (`coverage_j`) and `api_f1` against reference tests across E1 (2 runs, 180 instances) and A+ (2 runs, 45 instances), omitting `recall` (trivially AUC = 1 since KC iff `recall = 1`).

*Table 2. Conditional KillComplete rate among passing tests and predictive AUC.*

| Dataset / Arm | Passing ($n$) | $P(\text{KC}\mid\text{pass})$ | AUC (`coverage_j`) | AUC (`api_f1`) |
|---|---:|---:|---:|---:|
| E1 run 1 / A | 158 | 86/158 (54.4%) | 0.87 | 0.85 |
| E1 run 1 / B | 173 | 94/173 (54.3%) | 0.88 | 0.84 |
| E1 run 2 / A | 159 | 90/159 (56.6%) | 0.87 | 0.86 |
| E1 run 2 / B | 171 | 99/171 (57.9%) | 0.91 | 0.87 |
| A+ run 1 | 37 | 23/37 (62.2%) | 0.81 | 0.79 |
| A+ run 2 | 34 | 19/34 (55.9%) | 0.83 | 0.75 |

In E1, only **54–58%** of passing tests kill all reference mutants across both arms: seeing code yields more passing tests (RQ2) without strengthening already-passing ones. `coverage_j` predicts KC well (AUC 0.87–0.91 in E1; 0.81–0.83 in A+), ahead of `api_f1` (0.75–0.87), but requires a reference suite unavailable in practice—motivating sampled mutation (Gate 4).

#### Why Mutants Survive and Gate 4 Validation

In passing, non-KC E1 tests (*post-hoc*), most surviving mutants are never reached: **3,394/3,636 (93.3%)** unreached vs. 242 (6.7%) executed-but-unchecked in `python-docx` (minimal synthetic docs instead of fixtures), and **887 (68.0%)** unreached vs. 422 (32.0%) unchecked in `algorand-sdk` (mostly return-value and conditional mutations). Weak fault detection thus stems mainly from missing input diversity and paths rather than solely weak assertions.

On historical passing runs (*post-hoc*), $k=10$ sampled mutants per test flag ~50% of non-KC tests at ~8% mutation cost. In the *protocol-specified* confirmatory run (38 held-out pairs), $P(\text{KC}_{\text{outside}}\mid\text{pass})$ rose from 15/33 (`control`) to 24/38 (`gates`), lifting `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions under the bundled Gate 2 + Gate 4 workflow.

### 5.4 RQ4 (Part 1): Do UT specifications improve fault detection?

**What the UT specification adds.** The generative BA tool wrote 415 UT cases for 18 features (86 in the pilot, 329 in the medium sample). We compared each case with the original Gherkin scenario using five codes, applied in priority order: *untestable* > *contradiction* > *new error case* > *new boundary case* > *restates Examples*. An LLM proposed a code and a rationale for every case. One author reviewed 24 cases one by one and the remaining 391 in groups, after reading each group's shared rationale. This departs from our rule of case-by-case review and is listed as a threat.

| Code | Cases | Share |
|---|---:|---:|
| Restates Examples | 296 | 71.3% |
| Untestable | 107 | 25.8% |
| New boundary case | 11 | 2.7% |
| Contradiction | 1 | 0.2% |
| New error case | 0 | 0.0% |

Most cases restate what the scenario already contains. Of the 107 untestable cases, 102 check the wrong object: in the two `algorand-sdk` `*_paths` features the scenario checks the URL path built by the SDK, while the UT case checks the response content. Only 11 cases, in two features, add a new boundary condition, and no case adds a new error case.

**Coding reliability.** Two other authors re-coded a sample of 51 cases, selected in advance, by hand and without seeing the first codes. Agreement was moderate: 42/51 cases, Cohen's κ = 0.63 (95% bootstrap CI [0.42, 0.83]). Seven of the nine disagreements were of one kind: expectations that paraphrase the Examples, coded *restates Examples* by the first author and *untestable* by the re-coder. After measuring, we added a codebook rule that such paraphrases remain testable; a second author reviewed the rule and the nine cases and agreed with all nine. We report κ before reconciliation.

**A+ compared with A.** Arm A+ adds the scenario's UT cases to the task of arm A. On the 45 medium-sample instances, with two runs per arm:

| Metric (45 instances) | A run 1 | A run 2 | A+ run 1 | A+ run 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 82.2% | 80.0% | 82.2% | 75.6% |
| KC@1 | 44.4% | 48.9% | 51.1% | 42.2% |

Averaged over the two runs, A and A+ both reach KC on 21/45 instances (46.7%). The difference between any A+ run and any A run (−3 to +3 instances) lies within run-to-run variability: rerunning A changes the KC outcome of 2 instances, and rerunning A+ changes 10. We therefore detect no difference between A+ and A beyond run-to-run variability; this does not show that the specification has no effect. The comparison is descriptive and *post hoc*: only the 45-instance sample was fixed in advance, A and A+ ran on different hosts, accounts and dates, and 6/45 instances of A+ run 2 were regenerated after a quota block.

**Gate 1 (G1) as rule UTQ-01.** From these codes the group wrote an advisory rule, UTQ-01, for the quality report of the generative BA tool. It is on a branch of the tool, submitted as a pull request that the tool's owner has not yet merged, and the group decided to keep it advisory rather than blocking. UTQ-01 flags an active UT case whose expectation and steps share no content word with any `Then` step of the scenario, after removing quoted values and `<placeholders>`. On the 415 coded cases it flags 153 cases and catches 102/107 untestable cases (95.3%); its precision is 102/153 (66.7%), so about one flag in three is a false alarm. The 51 false alarms come from four features whose cases paraphrase the `Then` step in other words. An independent reimplementation from the rule's description, without the tool's code, also catches 102/107 but raises 29 false alarms; all 22 extra flags of the tool are in one feature (`v2algodclient_responses`). All 102 catches come from the two `*_paths` features, which share one kind of mismatch; the rule misses the other five untestable cases. The matching catch count therefore shows that the two implementations agree on these features, not that the rate would hold elsewhere, while the false-alarm count depends on implementation details.

These figures are an upper bound on the rule's benefit, for three reasons. First, the rule was chosen after seeing the codes and is measured on the same 415 cases. Second, the reference codes come from one reviewer, mostly reviewing in groups, with κ = 0.63. Third, removing every untestable case of an instance at most turns task A+ back into task A: on the 7 instances whose UT cases are all untestable, KC is 71% for A and 43% for A+, so the best the rule can do there is to recover A's level, not exceed it, and this 7-instance group was itself defined after seeing the results.

**Held-out check (descriptive).** We drew 50 UT cases, selected in advance with a fixed seed, from seven features outside the 415; an LLM proposed codes, one author reviewed them, and the codes were committed before the rule was run (our reimplementation). The sample contained 46 cases restating Examples, 4 new boundary cases and no untestable case, so it cannot estimate the catch rate on new data; it also contains no `*_paths` feature, since both were among the 415. The rule flagged 1/50 cases, and that flag was a false alarm. Six of the seven features come from `python-docx`, where untestable cases were rare, and the reimplementation raises fewer false alarms than the tool's own rule.

**Answer (RQ4, part 1).** On these two projects, the UT specification mostly restates the scenario (71.3%) and a quarter of it cannot be checked (25.8%). Given to the agent, it shows no difference from A beyond run-to-run variability (KC 46.7% for both). A simple lexical rule finds most untestable cases in the data used to choose it, but raises one false alarm in three there, and its catch rate on new data remains unmeasured. To help test generation, the tool's UT cases need new boundary and error cases and checks on the object the scenario targets; the following section evaluates verification gates applied after generation.

### 5.5 The verification gates

A paired study with the confirmatory protocol frozen before generation compared one-shot A+ with A+ followed by G2 (static checks and correct-code sandbox execution) and G4 (sampled mutation feedback), allowing one repair per gate. Both arms shared newly generated UT specifications from a generative BA tool. Ten feedback mutants per effective pool were fixed in advance. The primary endpoint, outside-sample KillComplete (KC), required passing on correct code and killing every mutant outside that sample. Held-out instance IDs do not imply held-out features or repositories. Two of 40 planned instances were excluded symmetrically after their shared specification-generation feature reached the approved call cap.

Across 38 pairs in 13 feature clusters, outside-sample KC rose from 15/38 to 24/38 (+23.68 percentage points; 95% project-stratified cluster-bootstrap CI [11.11, 36.84]; exact two-sided feature-cluster sign-flip p=0.015625). Nine pairs improved, none deteriorated; independent reanalysis matched counts and p-value, with the slight upper-CI difference reproduced by changing cluster order. Descriptively, Pass rose from 33/38 to 38/38, and mean outside-sample recall among passing tests from 82.35% (n=33) to 97.05% (n=38), on different passing subsets. Static checks flagged two of six initial G2 execution failures; warnings on the fixed G4 sample fell from 15/38 to 2/38 after repair. Post-hoc repair-path counts were 4/6 improved for G2-only, 5/15 for G4-only, and 0/17 without repair; no pair received both. These nonrandomized paths cannot identify individual causal effects.

The confirmatory run evaluated G2/G4 together, not all four gates: G1 (UT-specification quality, studied separately using UTQ-01) was not assessed here; G3 addresses potentially faulty code, while this run used correct code without an independent semantic check. The scenario-as-authority prompt on buggy code was examined separately. The two-arm choice reflected budget and schedule constraints documented retrospectively. In a post-hoc audit of 21 changed candidates (AI-proposed, human-reviewed labels), seven contained potentially meaning-altering changes: three consistent with the scenario (one conditional), three inconclusive, and one narrowing an executed-request check to a constructed URL despite improved outside-sample KC. Mutation adequacy therefore does not ensure requirement preservation.

A descriptive comparison of two independent one-shot candidates sharing the task and UT specification yielded 15/38 outside-sample KC even when selecting by the better KC (an oracle upper bound), versus 24/38 after gates. Selecting by Pass with control-favoring ties also yielded 15/38. Two generations used 11.43 million observed tokens versus 9.03 million for gates. This post-hoc comparison is not budget-matched, covers only two attempts, and cannot isolate information feedback from extra attempts.

Observed generation/repair tokens rose from 5.54 to 9.03 million (approximately 63% higher; one gates session missing token counts); shared specification-generation expenditure was 4.17 million observed tokens with incomplete accounting. Benchmark false-positive rates were 0/24 on final gates candidates and 0/19 before G4 repair (post-hoc archive cross-check); both follow from the mutant-pool definition, not contract-level correctness. Contract-level false-discovery remains unmeasured. G2 execution and G4 mutation diffs expose behavior or implementation; the protocol lacks budget-matched and gates-without-UT controls. The effect therefore pertains to the whole G2/G4 repair-and-feedback procedure with UT specifications, not individual gates or UT's incremental value. Generalization beyond two projects and one model, and industrial effectiveness, remain unestablished.

### 5.6 Discussion

#### Synthesizing the Outcome Ladder

Two bottlenecks govern agent-generated tests. **Before passing**, 72/73 failures (E1 + A+) are API/framework binding errors. Code visibility lifts Pass@1 mainly via execution: the no-execution arm (45 `python-docx` instances, 1 preliminary run) drops back to target-hidden Pass@1 (84.4% vs. 84.4%). Adding unverified UT specs from the generative BA tool showed no KC gain beyond run-to-run variability on 45 instances—consistent with 71.3% of 415 UT cases repeating examples and 25.8% being untestable against the target.

**After passing**, nearly half of E1 passing tests miss reference mutants ($P(\text{KC}\mid\text{pass})=54\text{--}58\%$), mostly unreached (93.3% `python-docx`, 68% `algorand-sdk`). On buggy code, "scenario-is-truth" raises M1 by +10.9 pp without raising observed fault copying (clean-code failures 20→25/320). Wrapping A+ in bounded Gate 2 + Gate 4 verification and repair raises `KC_outside` from 15/38 to 24/38 ($p=0.0156$) at ~63% more observed tokens and extra gate runtime.

#### Self-Correcting Our Initial RQ1 Diagnosis

Req2Test-Bench labeled 100% of failures `assertion_failure`, initially suggesting an *oracle* bottleneck. Inspecting all 73 traces (verified 73/73) overturned this: 72/73 were binding errors (59 overwriting Behave's `context.table`, 6 calling `getRequestUrl()` before `execute()`, 4 passing `false` to boolean setters), and only 1 was an oracle defect—motivating Gate 2 and showing why coarse benchmark labels require trace audits.

#### Implications for the Department

Within public-benchmark scope (not production deployment), three steps follow: (1) enrich UT specs with boundary/negative cases, surface open-question flags rather than silently resolving contradictions (as in DevBench `idcenter`), and keep UTQ-01 advisory in human review; (2) adopt gates incrementally—Gate 2 first, Gate 3 prompting whenever agents see code, and Gate 4 selectively where ~63% extra token cost is justified; (3) never accept generated tests on Pass@1 alone.

## 6 Industrial Evaluation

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

### 6.3 Department Confirmation

On 18 December 2026, the head of the department signed a confirmation letter addressed to the course lecturer. The letter confirms four points. First, the generative BA tool is a product under development in the department, and the department agreed to let the team experiment with it for research. Second, the team used only public open-source repositories, and no documents or code of the department or its customers. Third, the department reviewed the team's main results, including the confirmatory run of Gates 2 and 4. Fourth, the department agreed to comment on and assess the results of that confirmatory run.

On applicability, the department chose the highest of the four options in the letter, "applied or being applied in the process", counted from 15 December 2026, when the gate results were recorded in the tool's repository. The letter also states the scope. Gate 1 has code in the tool and is advisory for the reviewer. Gates 2–4 have a specification and a proposed place in the process, together with the experimental results for Gates 2 and 4. These changes are in a pull request to the tool's repository, and as of 18 December 2026 the repository owner had not merged it. The department agreed to the publication of aggregate results on condition that the organisation is referred to only as "the company" and "the department". The signed original names the organisation, so it was submitted to the course lecturer separately and is not part of this paper or its repository.

The letter confirms the process, the scope, and the department's own assessment of how far the gates are applied. It is not a measurement of effectiveness on the department's projects. Review time and the rate of correct warnings on a real module remain future work.

## 7 Threats to Validity

**Construct validity.** KC depends on reference tests and synthetic mutants rather than production defects. Clean-code failure is an indirect false-alarm proxy; failure-stage and M2 labels were AI-proposed and human-reviewed (one reviewer in the prompt experiment on buggy code). UT inter-rater agreement was moderate before adjudication ($\kappa=0.63$ [0.42, 0.83]; medium batch 0.58 vs. pilot 0.80), with 391/415 cases reviewed in groups.

**Internal validity.** A vs. A+ (and E2 vs. its control arm) used different hosts, accounts, and dates, with 6/45 quota retries in A+ run 2 (the prompt experiment and confirmatory run interleaved arms on one host). A+ noise comparison, reachability, historical ceilings, and UTQ-01 are *post-hoc* (the 7-instance Gate 1 subset is optimistic). In the confirmatory run: (i) `gates` used up to two repairs and ~63% more observed tokens without a prespecified budget-matched control. A *post-hoc* descriptive reanalysis (no test) comparing `gates` to two independent one-shot runs (`control` plus initial `gates`) found even oracle best-of-two selection achieved only `KC_outside` 15/38 (11.4M tokens) vs. 24/38 for `gates` (9.0M), though two draws do not replace a prespecified budget-matched arm; (ii) both Gate 4 (mutant diffs from $S_i$) and Gate 2 (clean-code sandbox errors, analogous to arm B execution) leak target behavior; (iii) the confirmatory run bundles Gates 2 and 4 without isolating either—omitting Gates 1 and 3 reflected quota/schedule limits (post-protocol; Gate 3 was tested on buggy code, Gate 1 via UTQ-01); (iv) 2/40 instances were symmetrically excluded for BA call-cap exhaustion, and held-out splits are by instance ID, not feature or repo.

**External validity.** All experiments (including C1, C3) used one model (`gpt-6.1-sol`, Codex 0.161.0) on two Req2Test-Bench projects and two small DevBench Java repos; cross-model replication is future work. Company RF/DD documents are under NDA; DevBench PRDs only partly bridge Gherkin to prose. Department-tier inputs (interview and assessment) reflect a single practitioner on public artifacts with direct stakes: P1 is both primary BA-tool developer and sole evaluator, while one team member acted as interviewer, supplementary informant, and UTQ-01 author—making department feedback preliminary expert opinion rather than independent validation.

**Conclusion validity.** Sample sizes limit power (180 in E1, 45 in A+, 38 pairs / 7 nonzero clusters in the confirmatory run, exact two-sided $p\ge 2/128$). Pooled E1 estimates are *post-hoc* and do not establish per-run KC significance. Two runs give coarse variance estimates, and bootstrap upper bounds vary in the third decimal place with cluster order (36.67 vs. 36.84 pp) without changing conclusions.

## 8 Conclusion

We asked whether tests that a coding agent writes from requirements and UT specifications detect faults, and what a department needs before trusting them. The short answer: passing is not enough, and checking each test by execution and by a few seeded faults, then letting the agent repair it, helps. Four findings support this.

- **Failures concentrate at binding (RQ1).** 72/73 failing runs stop at API or framework binding, so failure analyses should read the failing stage instead of trusting benchmark outcome labels.
- **The benefit of seeing code comes from executing tests (RQ2).** Pass@1 rises consistently; fault detection rises less, and in a preliminary ablation, disabling execution removed the gain.
- **Passing is not enough (RQ3).** About half of the passing tests leave a developer-killed mutant alive.
- **Gates, not specifications alone, moved fault detection (RQ4).** UT specifications by themselves did not move KillComplete beyond run-to-run variability. The G2/G4 repair-and-feedback workflow did, on held-out pairs, at a measurable token cost. We attribute the effect to the whole workflow, not to an individual gate.

**What the department can use now.** Let agents execute their tests; add a fault-detection check beyond Pass; start the gates in warning mode and block only changes that touch the specification or the source of truth, as the department's tool developer suggested; keep the UT-quality rule (UTQ-01) advisory until its catch rate is measured on unseen specifications.

**What was handed over.** The department's documents and code are under NDA, so every run used open-source repositories. We handed the department three things: the UTQ-01 rule and a proposal that places Gates 2–4 in the tool's test-generation loop, submitted as a pull request for the department's review; a command-line gate runner (v0.3), which a department developer re-ran offline and which reproduced the confirmatory warning counts (2/38 for Gate 2, 15/38 for Gate 4); and an anonymous expert assessment (Likert 5, 5, 4, 5). On 18 December 2026 the head of the department signed a letter that rates the gates as "applied or being applied in the process", with Gate 1 in the tool as an advisory rule and Gates 2–4 as a specification and proposal; the pull request that carries them was not yet merged on that date (Department Confirmation). None of this measures effectiveness on the department's own projects.

**Future work.** Replicate C1, C3 and the gates with another model under a protocol committed in advance; separate the gates from a budget-matched control with several attempts; label Gate 4 warnings against business contracts; keep versioned test snapshots so that assertions bent toward the code can be flagged (Gate 3); measure the catch rate of UTQ-01 on unseen UT specifications that contain untestable cases (a first held-out sample of 50 had none); and run the gate runner in warning mode on a real module once a data agreement allows it.

## Data Availability

All material behind the reported numbers is kept in one repository: the generated tests, execution logs and mutation-scoring receipts of every run, the manual annotation tables (failure causes, UT-case coding, blind labels), the analysis scripts, the source of the verification-gate tool, and the report. Data and scripts keep their original paths, and the data-and-code appendix of the accompanying report lists the files behind each result, including the RQ2 analyses and the confirmatory run. At the time of writing the repository is private and shared with the course lecturer. It will be made public, with an archived snapshot, once the lecturer has approved the content and the release plan; no DOI is assigned yet.

**Reproduction without an LLM.** A single script, `make_tables.sh`, re-runs 26 analysis steps on the committed logs and receipts and regenerates the numbers behind the tables in this paper. It needs only Python 3 (tested with 3.8 and 3.12) and its standard library, and calls no model. A second script replays the offline gate check on the 38 held-out instances of the confirmatory run; it needs Python 3.10 or newer and also calls no model.

**External benchmarks.** The benchmarks are not redistributed. They are public and are pinned by commit: Req2Test-Bench v1.1.0 (commit `c0d7138`) and DevEval (commit `bb593c1f`). Mutation scoring and the DevEval case study additionally need the Docker environments of those benchmarks.

**What cannot be shared.** The generative BA tool is an internal product of the department and is not released, nor are the department's project documents. Only its outputs on public benchmark inputs, the UT specifications used in the A+ arm and in the case study, are included. The interview record and the department assessment form are included in anonymised form, with the participants' consent; the signed confirmation is kept by the team.

**Limits.** Test generation used a hosted LLM through a subscription account and is not deterministic, so regenerating the tests will not reproduce the stored predictions instance by instance. The numbers in this paper are therefore reproducible from the stored outputs, not from a fresh generation run. Before the public release, file and folder names that identify the company or the tool will be replaced with neutral ones; this does not change any number.

## Author Contributions (CRediT) and AI Usage Disclosure

Contributions follow CRediT based on self-declared roles from all seven team members audited against repository artifacts. Members who only reviewed AI-proposed labels do not claim *Formal analysis* for labeling.

| CRediT Role | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | no | x (dept. eval.) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (slides) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x | no | | x (dept. eval.) | | |

**AI Usage Disclosure.** We separate *experimental subjects*—the generative BA tool LLM (`gpt-6.1-sol`, `medium`) and coding agent (`Codex CLI 0.161.0`, `gpt-6.1-sol`, `high`) under frozen protocols—from *research assistants* (Claude / Claude Code; one member also used Codex and ChatGPT) used to draft offline scripts, parse logs, propose initial labels, and draft prose. On the primary host, Claude Code packaged batches, executed mutation scoring across all experiments and the confirmatory run, and ran one read-only Codex audit (Dec 14; not an experiment). Every experimental statistic is regenerated offline by committed scripts in the replication package without calling an LLM; interview estimates and the four Likert scores are transcribed verbatim from the interview record and evaluation form. All AI-proposed labels (73 failure causes, 415 UT cases—24 individually, 391 in groups—M2 checks, interview codes, 21 confirmatory-run diffs) were human-reviewed; the 51-case recoding ($\kappa$) was manual and blinded without AI. Each author verified scripts and outputs and takes full responsibility for their sections.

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
