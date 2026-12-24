# Toward More Reliable Agent-Generated Tests from Requirements: Failure Analysis and Verification Gates

Đỗ Việt Hoàng, Lê Hoàng Duy, Trần Tuấn Việt, Ngô Văn Tấn Lưu, Đoàn Chính Hào, Đinh Thuỳ Anh, Nguyễn Thị Thu Hiền  
Hanoi University of Science and Technology

## Abstract

Tests written by LLM agents often pass without catching faults. We therefore call a test reliable only if it catches the faults that the developers' own tests catch, not merely if it passes. On 180 scenarios from two Req2Test-Bench projects, 158 agent-written tests passed on correct code, but only 86 caught every seeded fault that the developers' own tests catch. Recent benchmarks score specification-derived tests by killed mutants, but none we surveyed traces where such tests fail stage by stage or scores unit-test (UT) specifications by the faults the resulting tests detect, together with the cost of checking those tests. We study this for a company department that develops a generative BA tool writing such specifications. Our approach runs each test on correct code and on ten seeded faults, then lets the agent repair it. In a confirmatory run on 38 held-out scenarios, with the protocol committed before generation, this bundle as a whole raised the number of tests catching all remaining reference faults from 15 to 24 (exact p = 0.0156; 95% CI [+11.1, +36.8] percentage points), at about 63% more generation tokens. Generating twice and keeping the better test stayed at 15 (post hoc). Three further results show why checks are needed: 72 of 73 failing runs break at API or framework binding; showing the agent the implementation and letting it run tests raises the pass rate in two runs (158→173 and 159→171 of 180) without a significant per-run gain in fault detection; and UT specifications alone showed no difference beyond run-to-run variability. The gain was measured with one model on two open-source projects. The BA tool's primary developer gave a favourable preliminary opinion and reproduced the check reports offline.

**Keywords:** test generation, LLM agents, requirements, unit-test specifications, mutation testing, verification gates

## 1 Introduction

### 1.1 Industrial Context

The study was conducted with a software development department at a company that is building a generative BA tool. From customer requirements (RF), the tool drafts requirements and design documents and traceable UT, IT and ST specifications. A coding agent then writes executable tests from the requirements, with or without the UT specification. The department asks whether UT specifications help these tests detect faults, at what cost, and what must be checked before a passing test is trusted (RQ4).

**Sources.** One joint interview with two department members, mainly the tool's primary developer (P1) [B], and follow-up answers by P1 [B §8] and by a team member working in the department [H]; [H] is internal knowledge, not P1's statement. Both anonymised records are in the replication package. Company documents and code are under NDA, so all experiments use public benchmarks.

**AS-IS.** Each document is reviewed by the BA lead, team lead (TL) and customer before the next step; UT code has its own review loop (DD developer, tester, TL, customer) [H]. No dedicated step checks UT specifications against acceptance criteria [B §4].

**TO-BE.** Four verification gates sit between the UT specification and agent-written tests, and both review loops stay: G1 checks the specification, G2 binding to framework and API, G3 assertions adjusted to the code, and G4 whether passing tests detect faults. G1 reports to the document review loop and G2–G4 to the UT-code loop; this split is our reading of [B §5] and [H]. Gates run automatically and the TL reviews results [H]. P1 would *block* when a specification may be wrong and only *warn* when the source of truth is unaffected [B §8]. We keep G1 *advisory*: its rule caught 102/107 untestable cases, but one in three flags were false (51/153), and its catch rate on other features is unmeasured. G2–G4 warn. Adoption requires customer agreement [B §5].

**The main result in one sentence.** Tests written by an LLM agent often pass without catching faults; running them on correct code and on a few seeded faults, then letting the agent repair them, together raised the share that catch all the remaining faults from 15/38 to 24/38, at about 63% more generation tokens. Figure 1 shows where tests are lost and where the two gates act.

![**Figure 1.** From a passing test to a test that detects faults. (a) First run, scenario-only input: 22 of 180 tests fail on correct code, all through wrong API or framework calls, and 72 pass but leave at least one reference fault undetected. (b) Confirmatory run on 38 held-out scenarios, both arms with UT specifications; the last column excludes the ten seeded faults used by Gate 4. A reference fault is a mutant killed by the developers' own test. The two panels come from different runs and should not be compared column by column.](../hinh1/hinh1_en.png)

### 1.2 Research Questions and Contributions

We evaluate agent-based test generation along an eight-stage outcome ladder: *specification → generation → compilation → binding → execution → assertion → pass (Pass@1) → fault detection (KillComplete@1)*. Four research questions span public benchmarks (RQ1–RQ3) and industrial applicability (RQ4):

- **RQ1 (Failure stages):** Where on generation → compilation → binding → execution → oracle do agent-generated tests fail, and at what rate? *(E1, A+, DevBench)*
- **RQ2 (Code visibility and prompting):** How do code visibility (clean or buggy) and a "scenario-is-truth" instruction change Pass@1, KillComplete@1 (KC), seeded-fault detection (M1), and fault copying (M2)? *(E1 2 runs, E2, prompt experiment on buggy code)*
- **RQ3 (Pass, coverage, surviving mutants):** Among passing tests, how well do Pass and coverage predict KC, and why do mutants survive (unreached vs. unchecked)? *(E1, A+, Gate 4, confirmatory run)*
- **RQ4 (UT specs and gates):** Do generative BA tool UT specifications—before and after verification gates—improve fault detection, at what cost, and how does the tool developer assess applicability? *(two A+ runs, confirmatory run, department assessment)*

Every result carries one of three evidence tags: *protocol-specified* (locked before generation/scoring), *descriptive* (counts/coding without testing), or *post-hoc* (chosen after inspecting outcomes).

#### Contributions

**C1.** Replicated over two E1 runs, seeing code and running tests, together, raise Pass@1 (158→173, 159→171 of 180; $p<0.001$), mainly at API/framework binding; per-run KC@1 rises 86→94 ($p=0.096$) and 90→99 ($p=0.064$) (*protocol-specified*), pooled +4.7 pp [0.6, 9.0] (*post-hoc*). **C2.** Benchmark labels (100% `assertion_failure`) mask the true failure stage: 72/73 failures in E1 (2 runs) and A+ are API/framework binding errors (73/73 reviewer agreement; *descriptive*), motivating a static `context.table` check whose historical gain is a *post-hoc* ceiling. **C3.** On buggy code, a "scenario-is-truth" prompt raises seeded-fault detection (M1 245→280/320, +10.9 pp, 95% CI [5.4, 16.6], $p=0.0007$; *protocol-specified*) without raising observed fault copying (0/320 in both arms; *descriptive*). **C4.** UT specifications from a generative BA tool show no KC gain of A+ over A beyond run-to-run variability (45 instances, 2 runs; *post-hoc*); of our four-gate verification design, Gates 2 and 4, tested together on 38 held-out pairs, raise `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$; *protocol-specified*). Limits: C1 claims no per-run KC significance and does not separate the two factors (a preliminary no-execution arm on 45 `python-docx` instances returns Pass@1 to the target-hidden level, 84.4% vs. 84.4% for A; *protocol-specified*, prelim.); C3 trades off more clean-code failures (20→25/320) and rests on single-reviewer M2 labels; C4 tests Gates 2 and 4 bundled; C1 and C3 used one model.

## 2 Background and related work

### 2.1 Information available to test generators (RQ2)

Liang et al. [1] classify 95 sources by goal, model-visible information, generation, and quality evidence: passing on a reference does not prove the oracle right, and code-seeing generators may copy faults. Most unit-test studies show the implementation: Walczak et al. [2] find docstrings help adequacy more than full implementations, MuTAP [3] and MutGen [4] feed mutation results into the prompt (MutGen iteratively), and A3Test [5] adds assertion knowledge and signature checks—all assuming correct code. Huang et al. [6] compare five prompt styles over 11 models: correct code improves accuracy, coverage, and fault detection over faulty code. Zhao et al. [7] define misguided tests as passing on buggy but failing on fixed versions; across 318 Defects4J methods, buggy code raises them from 16.46 to 137.69.

**Gap.** Single-function studies; none measures implementation visibility for a repository agent with executable feedback and scenario expectations, including buggy code (RQ2).

### 2.2 Generating tests and expected outcomes from requirements (RQ1)

Navarro and Ibarra [8] map 61 studies (2004–2024): free-text requirements, precision most reported, mutation score in only 6. CiRA [9] extracts conditions for minimal acceptance tests (71.8% of 578 handwritten tests); Alagarsamy et al. [10] fine-tune GPT-3.5 on requirements without evaluating mutant killing. In BDD, Binamungu and Maro [11] find quality measures lacking in 166 studies; Hassani et al. [12] find omissions, fabrication, and confused intentions in 60 LLM-generated Gherkin scenarios; Ferreira et al. [13] chain user stories → Gherkin → Cypress, 60% correct at first and 92% after small fixes. Milchevski et al. [14] generate system-level test specifications in automotive engineering. Req2Test-Bench [15] scores requirement-generated tests by fault detection (5,086 instances, 8 projects, best 82.8% pass, 33.8% kill-complete), as do TestSuiteBench [16] (mutants tied to single requirements of 165 specifications; agents' suites score below 60%) and RESTestBench [17] (requirement-based mutants for REST API tests; refining against faulty code lowers effectiveness). DevEval [18] covers the full life cycle. Ma and Eisty [19] generate Java oracles from requirements for 10 Defects4J Lang bugs without source or examples; agreement exceeds system oracles but varies by bug and model (preliminary preprint).

**Gap.** Mutants already score specification-derived tests [15, 16, 17]; other evaluations are syntactic, similarity-based, or perceptual, with coarse failure analysis [13]. None we surveyed traces where such tests fail along generation → compilation → binding → execution → oracle (RQ1).

### 2.3 Measuring test quality (RQ3)

Coverage does not show whether outcomes are checked. Schwartz et al. [20] run developer suites (≥80% statement coverage) on 163,919 mutants of 10 Java programs: killing varies by fault type, and hard-to-kill faults require strong oracles. Zhu et al. [21] find observability, especially direct method calls, predicts mutation score better than code metrics; Ba et al. [22] propose Metamorphic Coverage, more sensitive than line coverage and cheaper than mutation testing. Zhao et al. [23] replicate studies on >100,000 LLM tests on Defects4J: coverage and mutation score correlate with real-bug detection across models on correct code, weakly within a model, and not at all with faulty code. Papadakis et al. [24] survey >400 studies and give guidelines for controlled mutation experiments. NameRTS [25] selects Python regression tests by linking identifiers to source elements, an idea we adapt as API F1 alongside Jaccard line coverage.

**Gap.** Unstudied for agent tests from requirement scenarios without implementation, including whether Pass and coverage predict KillComplete among passing tests (RQ3).

### 2.4 UT specifications and industrial deployment (RQ4)

Milchevski et al. [14] compare specifications with historical documents and interview 10 engineers; Ferreira et al. [13] match test cases to Gherkin manually; CiRA [9] counts tests kept in the handwritten suite. In industry, TestGen-LLM [26] filters tests by measurable improvement; ACH [27] targets bug classes with mutants; TestPilot [28] and ChatUniTest [29] generate and repair unit tests; IntUT [30] adds test intentions. On oracles, Barr et al. [31] frame expected-versus-observed behaviour; Wang et al. [32] generate acceptance oracles from requirements in an industrial case study; Konstantinou et al. [33] find LLM oracles on 24 Java repositories mostly follow actual code and miss bugs; TOGA [34] uses method context; Bodicoat et al. [35] add the full class. All evaluate individual oracles; we evaluate whole-test KillComplete and fault copying. Closest to our gates, ReqTestAgent [36] repairs requirement-derived tests on a reference solution, feeds back surviving mutants, and scores held-out ones; on 25 function-level tasks the full loop gains only 0.023 over run-and-repair at 4.59 times the model time. On contest problems with equal budgets, regeneration beats mutation-guided evolution [37]. Runeson and Höst [38] provide the case-study framework.

**Gap.** Existing work mostly uses similarity, LLM scores, perception, or coverage and Pass; none scores UT specifications as tests by mutants killed by original tests, or measures both gain and cost of verification gates on repository-level BDD tests with the tool developer's view on applicability (RQ4).

### 2.5 Positioning and literature search limits

Closest are the three mutant-scored benchmarks above, Konstantinou et al. [33], TestGen-LLM [26], ACH [27], and SWT-Bench [39]. We add stage-by-stage failure tracing, scoring of UT specifications by the faults their tests catch, gate cost, and fault copying with scenarios as ground truth, on two projects—not an enterprise deployment. Unlike MutGen, Gate 4 checks tests written from scenarios without the implementation against ten fixed mutants from an existing pool (the benchmark's developer-killed mutants; a supplied list in our runner) and warns if any survives; the confirmatory run allowed one repair from the surviving mutants' diffs and scored only unsampled mutants. The review added 12 papers (7 required, 3 gap-selected, 2 screened from six arXiv queries on 10 December 2026: 1,046 records, 527 unique, 20 candidates, 10 published). Criteria were fixed beforehand; only arXiv and Crossref were accessible (no Scopus, IEEE Xplore, or ACM). Cited outside the 12: Ma and Eisty [19], three works added after review [16, 17, 4], and two from a supplementary OpenAlex search on 23 December 2026 [36, 37] (797 records, 82 abstracts read).

## 3 Proposed Method and System Architecture

### 3.1 From a scenario to a reviewed test

A test can pass because it reproduces a defect. We therefore ask four questions before accepting a generated test. Reviewers retain authority over changes to the specification or the expected outcome.

**G1. Is the unit-test specification testable?** The advisory rule UTQ-01 flags cases whose steps and expected outcome share no content word with any normalized Then step in the scenario. A reviewer checks the flagged case against the requirement. A vocabulary mismatch alone never blocks generation.

**G2. Can the test run?** Static rules warn about framework and API misuse. The runner then executes the test on the unmodified program. A failed or indeterminate baseline blocks mutation testing because a subsequent failure could already be present.

**G3. What justifies the assertion?** A reviewer compares the expected value with the scenario. If a repair merely copies observed behavior, the reviewer flags it and refers any proposed requirement change for approval. The runner leaves this semantic decision to the reviewer.

**G4. Which faults escape detection?** The runner repeats the scenarios on sampled mutants. A surviving fraction above the configured threshold triggers a warning for review. An unknown outcome makes the assessment inconclusive.

The standalone V1.0 runner automates G2 and G4 for trusted Python projects. It snapshots `src/`, feature files, step definitions and the mutant manifest (`mutants.json`). The command-line core checks static rules and selects mutants using a fixed seed. The Behave adapter applies each patch to matching source bytes and separates scenario discovery from execution so the execution step starts from a fresh copy. It checks both copies for changes. Only an assertion originating in the test counts as a kill.

![V1.0 execution and offline review paths.](architecture.pdf)

For offline review, the core checks a supplied execution record against the input hashes, sample and policy. This check does not authenticate the operator. Both paths produce a reviewer report (`review.md`) and a machine-readable summary (`summary.json`). The benchmark experiment used a separate sandbox and allowed one repair per gate at G2 and G4. The standalone runner reports findings without generating repairs.

## 4 Experimental Design

### 4.1 Benchmarks, Arms, and Configuration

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

### 4.2 Metrics, Statistical Rules, and Run-to-Run Variability

The unit of analysis is the paired instance, clustered by **feature file**. Metrics are Pass@1, five-stage failure labels, KC@1, M1 (pass clean code and kill seeded mutant), M2 (fault copying), false alarms (clean-code failures on buggy code; benchmark FPR and contract FDR in the confirmatory run), $P(\text{KC}\mid\text{pass})$, AUC (`coverage_j`/`api_f1`), `KC_outside` (killing $G_i\setminus S_i$, excluding the 10-mutant Gate 4 sample $S_i$), and cost. When $p\ge 0.05$, we report *no difference detected* (with CIs), never equivalence.

Repeating E1 on all 180 instances (*descriptive*) showed Pass@1 agreement on 173/180 (96.1%, A) and 170/180 (94.4%, B), and KC@1 agreement on 168/180 (93.3%, A) and 161/180 (89.4%, B), highest variance in `algorand-sdk`. The A–B KC direction changed on 25 instances, always involving a tie (no strict reversal). We thus avoid single-instance claims and benchmark A+ against same-arm noise.

### 4.3 Two-Tier Measurement and Reproducibility

Evaluation spans (i) the **benchmark tier** (public repos, offline scripts across RQ1–RQ4) and (ii) the **department tier** (preliminary Likert and open-ended opinion from the BA tool's primary developer on confirmatory-run artifacts; no proprietary pilot due to NDA). Every experimental statistic is regenerated offline from committed logs and scoring receipts in our replication package without calling an LLM.

### 4.4 Methodological stance

Evaluation (RQ1–RQ3) follows post-positivism (outcomes measurable, measurements carry error); Design (RQ4) follows Design Science Research. Every conclusion states what would refute it.

#### Post-positivism and falsifiability

Each run samples a model, and benchmark labels are one view. Four practices apply: paired controls (E1 180 pairs, exact McNemar; E2 versus its control arm; prompt experiment E2p versus E2o); one-condition changes (the prompt experiment changes two prompt sentences; E1 changes code visibility, though A and B are not fully separated from feedback); repeated runs (E1 run 2, A+ run 2); and reporting "no difference detected" rather than "no effect". For E1 KillComplete, run 1 gains 4.4 points (95% CI [−1.1; +10.9], p = 0.096), run 2 gains 5.0 (95% CI [+1.0; +9.6], p = 0.064), and the pooled post-hoc gain is 4.7 (95% CI [+0.6; +9.0]). Error is non-random: 100% of failures are labelled `assertion_failure`, yet 72/73 fail at binding or API calls; conclusions must be tied to measurement and coders.

Following Popper [40], a hypothesis states what observation would refute it. The confirmatory protocol requires p < 0.05 and a positive effect for "evidence of improvement"; the A+ versus noise-floor comparison was defined after inspecting data, so "not detected" is descriptive. Preregistration before generation (the prompt experiment; a commit merged before the first model session) differs from locking the analysis protocol before opening results: E2 was generated on 21–22 November, its protocol was committed on 22 November, and results were opened after labels were final.

#### Verification gates as a Design Science artifact

Following Hevner et al. [41] and Peffers et al. [42], an artifact is evaluated on a real problem: 72/73 failures stop at binding/API calls, so the goal is fewer binding errors, higher KillComplete, and measured cost. Four gates are UT-specification filtering (1), static rules and sandbox execution (2), oracle constraints in the prompt (3), and sampled mutation checking with k = 10 (4). Old-data demonstrations estimate an upper bound; Gate 1 on 7 post-hoc selected instances is optimistic. In the confirmatory run, 40 instances lose 2 symmetrically when a shared UT feature hits the 20-call cap, leaving 38 pairs. Outside-sample KillComplete (KC_outside) rises from 15/38 to 24/38 (+23.68 percentage points; 9 improved, 29 unchanged, none worse; two-sided feature-cluster sign-flip p = 0.015625; 95% project-stratified cluster-bootstrap CI [+11.11; +36.84]); Pass rises from 33/38 to 38/38 and outside-sample recall on passing tests from 82.35% (n = 33) to 97.05% (n = 38). Generation/repair tokens are about 63% higher in the gates arm (9,026,788 vs. 5,539,572; one gates session lacks token counts), plus gate runtime; Gate 2 and Gate 4 effects are not separable. This is one-model, two-project benchmark evidence, not enterprise deployment. The department assessment (a preliminary opinion of the tool developer; questionnaire and case selection approved before results) was sent and returned on 16 December, before the 10:00 18 December deadline (RQ4). The preregistered rejection condition—gates do not improve KC_outside—is not met.

#### Triangulation

Triangulation explains quantitative results by case reading (73 failing runs) and UT coding (415 cases, five-label codebook, four labels used; 51-case recoding κ = 0.63, moderate; 9 disagreements before reconciliation, 0 after). Selection bias remains: the 45-instance A+ sample was fixed before results (seed 20261120); only 7 Gate 1 instances were selected post-hoc. The narrow scope (two projects, one model, one to two runs) justifies "not detected", not general truth.

### 4.5 Relation to the Original Req2Test-Bench Study

**Inherited.** We reuse Req2Test-Bench [15] at release v1.1.0: its Gherkin instances, Target-hidden view (our arm A), scoring harness, and headline metrics Pass@1 and KillComplete@1 (KC@1), with developer-killed mutants as the fault set.

**Changed.** (i) Agent: Codex CLI 0.161.0 with gpt-6.1-sol (high reasoning), not Codex CLI 0.157.1 with GPT-6 Sol. (ii) Scope: two of the eight projects (python-docx, Algorand SDK), with a seeded sample of 180 of their 348 Target-hidden instances. (iii) Added conditions: arm B (code visible), A+ (A plus UT specifications from a generative BA tool), and the verification gates. (iv) Main comparisons are run twice to measure run-to-run variability.

**Comparable scope.** Only arm A on these two projects can be compared with the original. The paper gives no per-project table, so we read the Codex/Sol bars of its Figure 3 from the vector PDF; the recomputed eight-project means match the printed values (Pass@1 73.5%, KC@1 31.3%), and an independent pixel measurement agrees within 0.3 points. On our two projects the original reaches KC@1 of 56.1% (python-docx) and 45.9% (Algorand SDK), first and third of eight, or 52.9% weighted by our sample. Arm A reaches 47.8% in run 1 and 50.0% in run 2, despite a higher Pass@1 (87.8% vs. 85.1%). Our 47.8% should therefore not be set against 31.3%, an unweighted eight-project mean: the gap reflects our choice of two of the easiest projects, not a stronger configuration. Even the same-project comparison is approximate, because the agent version and the instance subset differ.

## 5 Results and Discussion

### 5.1 RQ1: Where do requirement-generated tests fail?

#### Stage ladder and attribution

Each failing run is assigned to the first failing stage: generation (no file, exhausted budget, malformed output), compilation (syntax/type errors), binding (wrong name/signature, reserved attribute, missing setup, or wrong side-effect order in framework, SDK, or API calls), execution (environment/fixture/timeout), or oracle (reaches checks with a wrong outcome: requirement misunderstanding, wrong constant/format, or copied code behaviour). A binding error takes precedence over a wrong expectation; definitions and examples follow the report's five-stage codebook.

#### E1 results

E1 has 180 paired instances for arm A (implementation hidden) and arm B (visible), two runs each. Pass@1 (exact 95% Clopper–Pearson CI): run 1 A 158/180 = 87.8% [82.1; 92.2], B 173/180 = 96.1% [92.2; 98.4]; run 2 A 159/180 = 88.3% [82.7; 92.6], B 171/180 = 95.0% [90.7; 97.7]. All 59 failing runs are labelled `assertion_failure` (run 1: A 22, B 7; run 2: A 21, B 9), yet case reading finds one oracle failure (a datetime constant without `tzinfo`); the other 58 fail at binding or API calls, none earlier. Three binding families dominate: `context.table`, reset per step (59 of 73 cases, 50 in E1); `getRequestUrl()` before `execute()` (6 of 73, 2 in E1); and boolean setters when false (4 of 73, 3 in E1). **Evidence type:** E1 Pass@1/CIs are protocol-specified; stage distribution is descriptive (manual reading; Hiền classified, Thuỳ Anh independently agreed on 73/73).

#### A+ results: UT specifications from a generative BA tool

A+ keeps the implementation-hidden A task and adds UT specifications generated from the scenario by a generative BA tool. Batches: pilot 13 instances (3 features, one run) and sample 45 instances (15 features; python-docx 24, algorand-sdk 21); arms A and B use the same instances from both E1 runs.

*Table 2. A+ compared with A and B on the pilot and the 45-instance sample.*

| Batch | Branch | Pass@1 | KillComplete@1 |
|---|---|---:|---:|
| Sample (45) | A run 1 / run 2 | 37/45 = 82.2% / 36/45 = 80.0% | 20/45 = 44.4% / 22/45 = 48.9% |
| Sample (45) | **A+** | **37/45 = 82.2%** | **23/45 = 51.1%** |
| Sample (45) | B run 1 / run 2 | 42/45 = 93.3% / 42/45 = 93.3% | 21/45 = 46.7% / 25/45 = 55.6% |
| Pilot (13) | A run 1 / run 2 | 7/13 = 53.8% / 8/13 = 61.5% | 3/13 = 23.1% / 5/13 = 38.5% |
| Pilot (13) | **A+** | **7/13 = 53.8%** | **3/13 = 23.1%** |

A+ has 14 classified failing runs (pilot 6, sample run 1: 8; the 11 of sample run 2, classified later and not counted in the 73, also fail at binding), all at binding, none at oracle: 9 `context.table` (python-docx), 4 `getRequestUrl()` before `execute()` (algorand-sdk), 1 boolean setter false (algorand-sdk). UT specifications describe behaviour to check, not framework calls: none of 415 cases mentions `context` or `getRequestUrl()`, and 296/415 (71.3%) repeat Examples. On the two `*_paths` features, UT cases check returned content rather than URL paths. Adding UT specifications leaves 14/14 classified failures at binding; seeing code or running tests (branch B, Gate 2) helps, not more detailed behaviour text.

#### Answer to RQ1

Combining both E1 runs and A+ (pilot and sample): **72/73 failing runs fail at binding or API calls = 98.6% (exact 95% CI [92.6; 99.97], unadjusted for repeated runs of an instance)**. Scope: E1 two runs (59 cases) and A+ pilot + sample run 1 (14 cases); classifier Hiền; independent reviewer Thuỳ Anh agreed on 73/73. Five-stage ladder over 73 failures: generation 0 — compilation 0 — binding 72 — execution 0 — oracle 1. **Evidence type:** descriptive — aggregate of E1 two runs and A+ (different machine, account, and date).

DevBench (PRD-style requirements) is a separate RQ4 case study (Hào), not merged into 72/73: all 52 UT cases compile; 12 stop at binding (non-existent components, all java_heap); 40 execute, 38 satisfy the oracle, and 2 fail at oracle due to PRD contradictions (idcenter). Thus 12/14 non-passing cases stop at binding and 2/14 at oracle—same direction, descriptive and separate.

**Interpretation.** The first bottleneck is binding (72/73), directly classified as API/framework call errors; at the first failing step, 23 stop in Given/When, 31 crash in Then before comparing, and 18 compare and fail (6 `context.table`, 10 SDK calls, 2 raw URL strings). The data **do not allow a conclusion about oracle strength**: binding errors hide most checking, and tests reaching checks fail because expectations depend on the wrong API call. Benchmark labels call all failures `assertion_failure`; trusting them alone would blame the oracle. This underpins C2 and Gate 2 (static rules plus sandbox).

**Limitations.** Two projects (python-docx, algorand-sdk), one model (gpt-6.1-sol via Codex), one to two runs per arm; labels AI-proposed, approved by Hiền, independently reviewed by Thuỳ Anh; the 72/73 count uses only the A+ pilot and run 1 of the 45-instance sample, with the repeated 45-instance run outside scope. The conclusion is scoped to test writing and does not generalize to all test generators.

### 5.2 RQ2: Code visibility and specification-prioritized prompting

E1 compared tests generated with the implementation hidden (A) or visible (B) in two paired runs on the same 180 instances. Pass@1 increased from 158/180 to 173/180 and 159/180 to 171/180; KillComplete (KC) increased from 86/180 to 94/180 and 90/180 to 99/180, neither KC comparison reaching the prespecified significance threshold (p=0.096 and 0.064; two-sided exact McNemar tests per run). Post-hoc pooling estimated gains of 7.5 percentage points in Pass (95% project-stratified feature-cluster bootstrap CI [3.5, 12.3]) and 4.7 in KC (95% CI [0.6, 9.0]). On 45 python-docx instances, the preliminary no-execution arm (visible code, no successful test execution) yielded Pass 84.4% and KC 40.0%, versus 84.4%/46.7% for A and 94.4%/55.6% for B (A/B averaged over both E1 runs; the no-execution arm ran once, 13/45 in a later quota-separated session with the same configuration). This suggests a role for execution feedback without isolating it across the benchmark.

In E2, both arms passed on correct code (30/30 each); seeded-fault detection was 26/30 with a mutated workspace versus 30/30 with the correct workspace (p=0.125). No test met the prerequisite for fault-copy labeling. The zero counts do not establish its absence. The selected sample favored instances with successful B tests and mutant kills in both E1 runs (16/30 ReturnValue mutants); environments differed, and agent access to the mutated statement was not verified. Passing alone did not ensure fault detection.

In the protocol-defined prompt experiment on buggy code, prioritizing the scenario raised M1 (pass and kill the seeded mutant) from 245/320 to 280/320 (+10.9 points; 95% CI [5.4, 16.6]; two-sided feature-cluster sign-flip p=0.0007). The 320 pairs are run–instance combinations across 173 instances. Correct-code failures increased from 20/320 to 25/320; zero fault-copy labels were identified in either arm (AI-proposed, human-reviewed). These descriptive outcomes qualify the improvement; not all correct-code failures are oracle errors.

### 5.3 RQ3: Passing Tests, Coverage, and Surviving Mutants

Conditioned on `passed = true`, RQ3 asks how often passing tests miss reference mutants, how well coverage predicts KC, and why mutants survive. E1/A+ summaries are *descriptive*; reachability and historical Gate 4 simulation are *post-hoc*.

#### Passing Does Not Imply Fault Detection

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

#### Why Mutants Survive and Gate 4 Validation

In passing, non-KC E1 tests (*post-hoc*), most surviving mutants are never reached: **3,394/3,636 (93.3%)** unreached vs. 242 (6.7%) on executed lines but not killed in `python-docx` (minimal synthetic docs instead of fixtures), and **887 (67.8%)** unreached vs. 422 (32.2%) executed but not killed in `algorand-sdk` (mostly return-value and conditional mutations). Weak fault detection thus stems mainly from missing input diversity and paths rather than solely weak assertions; line coverage cannot tell a weak assertion from a change that never reaches the checked result.

On historical passing runs (*post-hoc*), $k=10$ sampled mutants per test flag ~50% of non-KC tests at ~8% mutation cost. In the *protocol-specified* confirmatory run (38 held-out pairs), $P(\text{KC}_{\text{outside}}\mid\text{pass})$ rose from 15/33 (`control`) to 24/38 (`gates`), lifting `KC_outside` from 15/38 to 24/38 (+9/38, $p=0.0156$, 95% CI [+11.1, +36.8] pp) with zero regressions under the bundled Gate 2 + Gate 4 workflow.

### 5.4 RQ4 (Part 1): Do UT specifications improve fault detection?

**What the UT specification adds.** The generative BA tool wrote 415 UT cases for 18 features (86 in the pilot, 329 in the medium sample). We compared each case with its Gherkin scenario using five codes in priority order: *untestable* > *contradiction* > *new error case* > *new boundary case* > *restates Examples*. An LLM proposed a code and rationale per case; one author reviewed 24 cases one by one and the remaining 391 in groups, after reading each group's shared rationale (a threat, since our rule asks for case-by-case review).

*Table 4. UT cases by code (415 cases).*

| Code | Cases | Share |
|---|---:|---:|
| Restates Examples | 296 | 71.3% |
| Untestable | 107 | 25.8% |
| New boundary case | 11 | 2.7% |
| Contradiction | 1 | 0.2% |
| New error case | 0 | 0.0% |

Of the 107 untestable cases, 102 check the wrong object: in the two `algorand-sdk` `*_paths` features the scenario checks the URL path, while the UT case checks the response content.

**Coding reliability.** Two other authors re-coded 51 cases, selected in advance, by hand and blind to the first codes: 42/51 cases agreed, κ = 0.63 (95% bootstrap CI [0.42, 0.83]), moderate. Seven of the nine disagreements were expectations that paraphrase the Examples (*restates Examples* versus *untestable*); a codebook rule for them was added after measuring, so we report κ before reconciliation.

**A+ compared with A.** Arm A+ adds the scenario's UT cases to the task of arm A. On the 45 medium-sample instances, two runs per arm:

*Table 5. Arms A and A+ on 45 instances.*

| Metric | A run 1 | A run 2 | A+ run 1 | A+ run 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 82.2% | 80.0% | 82.2% | 75.6% |
| KC@1 | 44.4% | 48.9% | 51.1% | 42.2% |

Averaged over runs, A and A+ both reach KC on 21/45 instances (46.7%). Per pair of runs, A and A+ differ in KC on 5.5 instances on average, and two runs of the same arm on 6 (A: 2, A+: 10). We detect no difference beyond this variability, which does not show that the specification has no effect. The comparison is descriptive and *post hoc*: the arms ran on different hosts, accounts and dates, and 6/45 instances of A+ run 2 were regenerated after a quota block.

**Gate 1 (G1) as rule UTQ-01.** From these codes the group wrote an advisory rule, UTQ-01; the owner merged it into the tool's main branch on 24 December 2026. It flags an active UT case whose expectation and steps share no content word with any `Then` step. On the 415 cases the version of 15 December, before the merge, flags 153 cases and catches 102/107 untestable cases (95.3%); precision is 102/153 (66.7%). The 51 false alarms come from four features whose cases paraphrase the `Then` step. All 102 catches come from the two `*_paths` features; the rule misses the other five untestable cases.

These figures are an upper bound on benefit: the rule was chosen after seeing the codes and measured on the same cases; the codes come from one reviewer with κ = 0.63; and removing all untestable cases at most turns A+ back into A: on the 7 instances whose UT cases are all untestable, KC is 71% for A and 43% for A+, a group itself defined after seeing the results.

**Held-out checks (descriptive).** In both checks an LLM proposed codes, one author reviewed them, and the codes were committed before running our reimplementation of the rule (same 102/107 catches as the tool, 29 instead of 51 false alarms). We drew 50 UT cases, seeded in advance, from seven features outside the 415: 46 cases restating Examples, 4 new boundary cases and no untestable case, so the catch rate cannot be estimated. The rule flagged 1/50 cases, and that flag was a false alarm. We then re-measured on the 109 active cases regenerated for the two `*_paths` features, reviewed case by case. All 109 are untestable, so false alarms cannot be measured here; the rule catches 108/109, missing one case whose steps mention a "request". These are the features the rule was chosen on, so this says nothing about others.

**Answer (RQ4, part 1).** The UT specification mostly restates the scenario (71.3%) and a quarter of it cannot be checked (25.8%). Given to the agent, it shows no difference from A beyond run-to-run variability (KC 46.7% for both). A lexical rule catches most untestable cases on the features it was chosen on, with one false alarm in three, and still catches 108/109 on regenerated specifications; elsewhere it is unmeasured. To help, the tool's UT cases need new boundary and error cases and checks on the object the scenario targets; the next section evaluates verification gates after generation.

### 5.5 Verification outcomes

The comparison, specified before generation, paired one-shot A+ with independent generation followed by G2/G4 feedback and repair. Both arms used the same new UT specifications. A shared specification-generation call cap excluded two of 40 planned instances from both arms. Holdout applied to instance IDs only. Outside-sample KillComplete (KC) required passing on correct code and killing every mutant outside the ten fixed feedback mutants per effective pool.

Across 38 pairs in 13 feature clusters, outside-sample KC rose from 15/38 to 24/38 (+23.68 percentage points, project-stratified cluster-bootstrap 95% CI [11.11, 36.84], exact two-sided feature-cluster sign-flip p=0.015625). Nine pairs improved and none deteriorated. Independent reanalysis confirmed the counts and p-value. Pass rose from 33/38 to 38/38. Mean outside-sample recall among passing tests rose from 82.35% to 97.05% across these different subsets. Static rules flagged two of six initial execution failures. Sample warnings fell from 15/38 to 2/38 after repair.

Post-hoc gains occurred in 4/6 G2-only repairs, 5/15 G4-only repairs and 0/17 unrepaired cases. No pair received both repairs. In a human-reviewed audit of 21 changed candidates, seven changes risked altering meaning. Three agreed with the scenario (one conditionally), three were inconclusive and one checked a constructed URL instead of the executed request despite higher KC. Benchmark false-positive rates of 0/24 after repair and 0/19 before G4 repair follow from pool construction. Contract-level false alarms remain unmeasured.

Observed generation and repair costs rose from 5.54 to 9.03 million tokens (+63%, one session missing), excluding 4.17 million observed shared specification tokens. Even choosing the better of two independent one-shot candidates by KC yielded 15/38 at 11.43 million observed tokens. This post-hoc comparison lacked matched budgets. Execution logs and mutation differences revealed implementation behavior. The design estimates the combined procedure on two projects with one model. It cannot isolate individual gates, feedback versus extra attempts, or the added value of UT specifications.

### 5.6 Discussion

#### Synthesizing the Outcome Ladder

Two bottlenecks govern agent-generated tests. **Before passing**, 72/73 failures (E1 + A+) are API/framework binding errors. Giving the agent access to the implementation and test execution improved Pass@1. A preliminary ablation (45 `python-docx` instances, one run) suggests that execution feedback may explain part of this improvement. Adding unverified UT specs from the generative BA tool showed no KC gain beyond run-to-run variability on 45 instances—consistent with 71.3% of 415 UT cases repeating examples and 25.8% being untestable against the target.

**After passing**, nearly half of E1 passing tests miss reference mutants ($P(\text{KC}\mid\text{pass})=54\text{--}58\%$), mostly unreached (93.3% `python-docx`, 68% `algorand-sdk`). On buggy code, "scenario-is-truth" raises M1 by +10.9 pp without raising observed fault copying (clean-code failures 20→25/320). Wrapping A+ in bounded Gate 2 + Gate 4 verification and repair raises `KC_outside` from 15/38 to 24/38 ($p=0.0156$) at ~63% more observed tokens and extra gate runtime.

#### Self-Correcting Our Initial RQ1 Diagnosis

Req2Test-Bench labeled 100% of failures `assertion_failure`, initially suggesting an *oracle* bottleneck. Inspecting all 73 traces (verified 73/73) overturned this: 72/73 were binding errors (59 overwriting Behave's `context.table`, 6 calling `getRequestUrl()` before `execute()`, 4 passing `false` to boolean setters), and only 1 was an oracle defect—motivating Gate 2 and showing why coarse benchmark labels require trace audits.

#### Implications for the Department

Within public-benchmark scope (not production deployment), three steps follow: (1) enrich UT specs with boundary/negative cases, surface open-question flags rather than silently resolving contradictions (as in DevBench `idcenter`), and keep UTQ-01 advisory in human review; (2) adopt gates incrementally—Gate 2 first, Gate 3 prompting whenever agents see code, and Gate 4 selectively where ~63% extra token cost is justified; (3) never accept generated tests on Pass@1 alone.

## 6 Industrial Evaluation

### 6.1 Case Study: UT Specifications from Prose PRDs (DevBench)

Req2Test-Bench inputs are structured Gherkin scenarios; real requirements are usually prose. We ran the generative BA tool on the PRDs of two DevBench Java repositories (`idcenter`, `java_heap`), chosen among five for PRD clarity and for tests that need no external services, and translated its 52 UT cases into JUnit with AI assistance. *Descriptive.*

*Table 6. DevBench UT cases reaching each stage.*

| Repo | Generated | Compiled | **Bound** | Executed | **Passed** |
|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 |
| java_heap | 32 | 32 | 20 | 20 | 20 |
| Total | 52 | 52 | **40** | 40 | **38** |

**Binding, not the oracle, is the main failure stage.** All 12 unbound cases (java_heap) require components the implementation lacks: the tool turned the PRD's performance-measurement goals into functional modules. **Both oracle failures sit on a PRD contradiction the tool had detected.** The `idcenter` PRD says the command generates *N* IDs but also that a count of 100 yields a 200-line file. The tool asked about this at the SRS stage, yet the UT specification silently chose "exactly N IDs". Overall, 43/52 cases agree with the PRD. Line coverage rose by 19.8 points (idcenter) and 27.0 points (java_heap); mutation testing was not run.

On Req2Test-Bench, 72/73 failing runs broke at API or framework calls; here 12/14 non-passing cases stop at binding, by a different mechanism: the specification is written from the PRD before code exists. The units differ, so only the direction is comparable. Limitations: two small repositories, one tool run each, and one human reviewer of the AI-proposed translations and labels.

### 6.2 Department Assessment

For the last part of RQ4, P1 reviewed the confirmatory-run results: the aggregate numbers, including the improvement and the roughly 63% higher generation-and-repair token cost, and two cases chosen by a hash rule, fixed before the aggregate analysis but after raw results for 20 of the 38 pairs, including both cases, were committed. On 16 December 2026, P1 answered a five-point Likert form and three open questions, anonymously, and replayed the gate CLI offline on these data, reproducing the reference warning counts. *Descriptive: preliminary opinion of one respondent.*

*Table 7. Likert answers of P1 (5 = strongly agree).*

| Item | Statement about the verification gates | Score |
|---|---|---|
| L1 | I trust gated tests more than one-shot tests | 5 |
| L2 | Gate reports are useful to test reviewers | 5 |
| L3 | The added cost (waiting time, tokens) is acceptable | 4 |
| L4 | The gates could be adopted in the department's process | 5 |

P1 recommended keeping all four gates (M1), an opinion, since the run measured only G2 and G4. P1 would require human review for decisions that change the specification or source of truth (M2), as in the interview [B §8]. P1 expected the gates to cut tokens indirectly through faster fault tracing (L2); the measured cost was higher. Adoption (L4) was conditioned on a project ready to use an AI-based process (M3).

**Limitations.** P1 develops the BA tool and may favor it, so the form asked about the gates, not the tool. One respondent, two cases and public data give preliminary expert opinion, not independent validation.

### 6.3 Department Confirmation

On 18 December 2026, the head of the department signed a confirmation letter addressed to the course lecturer. The letter confirms four points. First, the generative BA tool is a product under development in the department, and the department agreed to let the team experiment with it for research. Second, the team used only public open-source repositories, and no documents or code of the department or its customers. Third, the department reviewed the team's main results, including the confirmatory run of Gates 2 and 4. Fourth, the department agreed to comment on and assess the results of that confirmatory run.

On applicability, the department chose the highest of the four options in the letter, "applied or being applied in the process", counted from 15 December 2026, when the gate results were recorded in the tool's repository. The letter also states the scope. Gate 1 has code in the tool and is advisory for the reviewer. Gates 2–4 have a specification and a proposed place in the process, together with the experimental results for Gates 2 and 4. These changes are in a pull request to the tool's repository; the owner merged the accepted part on 24 December 2026, after the letter was signed. The department agreed to the publication of aggregate results on condition that the organisation is referred to only as "the company" and "the department". The signed original names the organisation, so it was submitted to the course lecturer separately and is not part of this paper or its repository.

The letter confirms the process, the scope, and the department's own assessment of how far the gates are applied. It is not a measurement of effectiveness on the department's projects. Review time and the rate of correct warnings on a company module remain future work.

## 7 Threats to Validity

**Construct validity.** KC depends on reference tests and synthetic mutants rather than production defects. Clean-code failure is an indirect false-alarm proxy; failure-stage and M2 labels were AI-proposed and human-reviewed (one reviewer in the prompt experiment on buggy code). UT inter-rater agreement was moderate before adjudication ($\kappa=0.63$ [0.42, 0.83]; medium batch 0.58 vs. pilot 0.80), with 391/415 cases reviewed in groups.

**Internal validity.** A vs. A+ (and E2 vs. its control arm) used different hosts, accounts, and dates, with 6/45 quota retries in A+ run 2 (the prompt experiment interleaved arms within each batch, and the confirmatory run on one host). A+ noise comparison, reachability, historical ceilings, and UTQ-01 are *post-hoc* (the 7-instance Gate 1 subset is optimistic). In the confirmatory run: (i) `gates` used up to two repairs and ~63% more observed tokens without a prespecified budget-matched control. A *post-hoc* descriptive reanalysis (no test) comparing `gates` to two independent one-shot runs (`control` plus initial `gates`) found even oracle best-of-two selection achieved only `KC_outside` 15/38 (11.4M tokens) vs. 24/38 for `gates` (9.0M), though two draws do not replace a prespecified budget-matched arm; (ii) both Gate 4 (mutant diffs from $S_i$) and Gate 2 (clean-code sandbox errors, analogous to arm B execution) leak target behavior; (iii) the confirmatory run bundles Gates 2 and 4 without isolating either—omitting Gates 1 and 3 reflected quota/schedule limits (post-protocol; Gate 3 was tested on buggy code, Gate 1 via UTQ-01); (iv) 2/40 instances were symmetrically excluded for BA call-cap exhaustion, and held-out splits are by instance ID, not feature or repo.

**External validity.** All experiments (including C1, C3) used one model (`gpt-6.1-sol`, Codex 0.161.0) on two Req2Test-Bench projects and two small DevBench Java repos; cross-model replication is future work. Company RF/DD documents are under NDA; DevBench PRDs only partly bridge Gherkin to prose. Department-tier inputs involve direct stakes on public artifacts: the interview had two practitioners, while the assessment reflects a single evaluator (P1, also primary BA-tool developer), and one team member acted as interviewer, informant, and UTQ-01 author—making department feedback preliminary expert opinion rather than independent validation.

**Conclusion validity.** Sample sizes limit power (180 in E1, 45 in A+, 38 pairs / 7 nonzero clusters in the confirmatory run, exact two-sided $p\ge 2/128$). Pooled E1 estimates are *post-hoc* and do not establish per-run KC significance. Two runs give coarse variance estimates, and bootstrap upper bounds vary in the third decimal place with cluster order (36.67 vs. 36.84 pp) without changing conclusions.

## 8 Conclusion

We asked whether tests that a coding agent writes from requirements and UT specifications detect faults, and what a department needs before trusting them. The short answer: passing is not enough, and checking each test by execution and by a few seeded faults, then letting the agent repair it, helps. Four findings support this.

- **Failures concentrate at binding (RQ1).** 72/73 failing runs stop at API or framework binding, so failure analyses should read the failing stage instead of trusting benchmark outcome labels.
- **Seeing code and running tests, together, raise the pass rate (RQ2).** Fault detection rises less, without per-run significance. The two factors are not separated; in a preliminary one-project ablation, code without execution gave no Pass@1 gain.
- **Passing is not enough (RQ3).** About half of the passing tests leave a developer-killed mutant alive.
- **Gates, not specifications alone, moved fault detection (RQ4).** UT specifications by themselves did not move KillComplete beyond run-to-run variability. The G2/G4 repair-and-feedback workflow as a whole did, on held-out pairs, at about 63% more generation tokens.

**What the department can use now.** Let agents run their tests; add a fault-detection check beyond Pass; start gates in warning mode, blocking only changes to the specification or source of truth, as P1 suggested; keep UTQ-01 advisory: it caught most untestable cases where it was chosen, but a third of its flags were false; elsewhere it is unmeasured.

**What was handed over.** The department's documents and code are under NDA, so every run used open-source repositories. We handed the department the UTQ-01 rule with a proposal for Gates 2–4, as a pull request whose accepted part was merged on 24 December 2026, and a command-line gate runner (v0.3) that a department developer re-ran offline. Only Gate 1 has code in the tool, as an advisory rule (see Department Confirmation). None of this measures effectiveness on the department's own projects.

**Future work.** Replicate C1, C3 and the gates with another model under a protocol committed in advance; separate code visibility from execution (2×2), and the gates from a budget-matched control; label Gate 4 warnings against business contracts; keep versioned test snapshots so that assertions bent toward the code can be flagged (Gate 3); measure the catch rate of UTQ-01 on unseen UT specifications that contain untestable cases; and run the gate runner in warning mode on a company module once a data agreement allows it.

## Data Availability

One repository holds all material behind the reported numbers: generated tests, execution logs and mutation-scoring receipts of every run, manual annotation tables (failure causes, UT-case coding, blind labels), analysis scripts, the verification-gate tool's source, and the report. The report's data-and-code appendix lists the files behind each result. This working repository will be restricted to the team and course lecturer; a cleaned, archived copy will be published only after the lecturer approves it (no DOI yet).

**Reproduction without an LLM.** A single script, `make_tables.sh`, re-runs 26 analysis steps on the committed logs and receipts and regenerates the numbers behind the tables in this paper. It needs only Python 3 (tested with 3.8 and 3.12) and its standard library, and calls no model. A second script replays the offline gate check on the 38 held-out instances of the confirmatory run; it needs Python 3.10 or newer and also calls no model.

**External benchmarks.** The benchmarks are not redistributed. They are public and are pinned by commit: Req2Test-Bench v1.1.0 (commit `c0d7138`) and DevEval (commit `bb593c1f`). Mutation scoring and the DevEval case study additionally need the Docker environments of those benchmarks.

**What cannot be shared.** The generative BA tool is an internal product of the department and is not released, nor are the department's project documents. Only its outputs on public benchmark inputs, the UT specifications used in the A+ arm and in the case study, are included. The interview record and the department assessment form are included in anonymised form, with the participants' consent; the signed confirmation is kept by the team.

**Limits.** Test generation used a hosted LLM through a subscription account and is not deterministic, so regenerating the tests will not reproduce the stored predictions instance by instance. The numbers in this paper are therefore reproducible from the stored outputs, not from a fresh generation run. Before the public release, file and folder names that identify the company or the tool will be replaced with neutral ones; this does not change any number.

## Author Contributions and AI Usage

CRediT roles and the full AI usage disclosure are in the supplementary file `credit_ai.md`. Generative AI was both the experimental subject (the BA tool and the coding agent) and a research assistant for scripts, prose, log parsing and label proposals. All AI-proposed labels were human-reviewed; the authors take full responsibility for the content.

## References

[1] Liang et al. (2026). LLM-Based Test Generation: Information Sources, Generation Strategies, and Quality Evidence. arXiv:2610.05001.

[2] Walczak et al. (2026). Impact of code context and prompting strategies on automated unit test generation with modern general-purpose large language models. Journal of Systems and Software.

[3] Moradi Dakhel et al. (2024). Effective test generation using pre-trained Large Language Models and mutation testing. Information and Software Technology.

[4] Wang et al. (2026). Mutation-Guided Unit Test Generation with a Large Language Model. IEEE Transactions on Software Engineering.

[5] Alagarsamy et al. (2024). A3Test: Assertion-Augmented Automated Test case generation. Information and Software Technology.

[6] Huang et al. (2026). Measuring the Influence of Incorrect Code on Test Generation. Proceedings of the IEEE/ACM 48th International Conference on Software Engineering (ICSE '26).

[7] Zhao et al. (2026). Evaluating and Mitigating the Misguidance Effect of Buggy Code in LLM-Generated Unit Tests. Proceedings of the ACM on Software Engineering.

[8] Navarro and Ibarra (2026). Automatic test case generation using natural language processing: A systematic mapping study. Information and Software Technology.

[9] Fischbach et al. (2023). Automatic creation of acceptance tests by extracting conditionals from requirements: NLP approach and case study. Journal of Systems and Software.

[10] Alagarsamy et al. (2025). Enhancing large language models for text-to-testcase generation. Journal of Systems and Software.

[11] Binamungu and Maro (2023). Behaviour driven development: A systematic mapping study. Journal of Systems and Software.

[12] Hassani et al. (2026). From law to Gherkin: A human-centred quasi-experiment on the quality of LLM-generated behavioral specifications from food-safety regulations. Information and Software Technology.

[13] Ferreira et al. (2025). Acceptance Test Generation with Large Language Models: An Industrial Case Study. 2025 IEEE/ACM International Conference on Automation of Software Test (AST).

[14] Milchevski et al. (2025). Multi-Step Generation of Test Specifications using Large Language Models for System-Level Requirements. Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 6: Industry Track).

[15] Qi et al. (2026). Benchmarking LLM Agents for Behaviorally Adequate Test Generation from Software Requirements. arXiv:2610.36584.

[16] Egashira et al. (2026). TestSuiteBench: Coding Agents Struggle to Generate Strong Test Suites from Specifications. arXiv:2610.13065.

[17] Kogler et al. (2026). RESTestBench: A Benchmark for Evaluating the Effectiveness of LLM-Generated REST API Test Cases from NL Requirements. arXiv:2604.25862.

[18] Li et al. (2024). Prompting Large Language Models to Tackle the Full Software Development Lifecycle: A Case Study. arXiv:2403.08604.

[19] Ma and Eisty (2026). From Business Requirements to Test Assertions: Evaluating LLM-Generated Oracles on Real Bugs. arXiv:2607.10277.

[20] Schwartz et al. (2018). Investigating faults missed by test suites achieving high code coverage. Journal of Systems and Software.

[21] Zhu et al. (2021). How to kill them all: An exploratory study on the impact of code observability on mutation testing. Journal of Systems and Software.

[22] Ba et al. (2026). Metamorphic Coverage. Proceedings of the ACM on Software Engineering.

[23] Zhao et al. (2026). Do Coverage and Mutation Scores of LLM-Generated Test Suites Correlate with Their Effectiveness? (Replicability Study). Proceedings of the ACM on Software Engineering.

[24] Papadakis et al. (2019). Mutation Testing Advances: An Analysis and Survey. Advances in Computers.

[25] Wang et al. (2026). Names Are All You Need: Effective and Safe Regression Test Selection for Python. arXiv:2605.25356.

[26] Alshahwan et al. (2024). Automated Unit Test Improvement using Large Language Models at Meta. Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE 2024).

[27] Harman et al. (2025). Mutation-Guided LLM-based Test Generation at Meta. Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering (FSE 2025).

[28] Sch\"afer et al. (2024). An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation. IEEE Transactions on Software Engineering.

[29] Chen et al. (2024). ChatUniTest: A Framework for LLM-Based Test Generation. Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering (FSE 2024).

[30] Nan et al. (2025). Test Intention Guided LLM-Based Unit Test Generation. Proceedings of the 47th International Conference on Software Engineering (ICSE 2025).

[31] Barr et al. (2015). The Oracle Problem in Software Testing: A Survey. IEEE Transactions on Software Engineering.

[32] Wang et al. (2026). Requirements-Augmented Generation for Trustworthy Acceptance Testing of LLM-Based Software. Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering (ASE 2026).

[33] Konstantinou et al. (2024). Can we find bugs using LLM-generated oracles?. arXiv:2410.21136.

[34] Dinella et al. (2022). TOGA: A Neural Method for Test Oracle Generation. Proceedings of the 44th International Conference on Software Engineering (ICSE 2022).

[35] Bodicoat et al. (2025). Understanding LLM-Driven Test Oracle Generation. 2025 2nd IEEE/ACM International Conference on AI-powered Software (AIware).

[36] Shi and Song (2026). ReqTestAgent: execution-grounded language-model agents for acceptance testing under requirement ambiguity. Frontiers in Artificial Intelligence.

[37] Liang et al. (2026). Auditing and Decomposing Feedback-Driven Evolution in LLM Test Generation under the Oracle Problem. arXiv:2608.19626.

[38] Runeson and H\"ost (2009). Guidelines for Conducting and Reporting Case Study Research in Software Engineering. Empirical Software Engineering.

[39] M\"undler et al. (2024). SWT-Bench: Testing and Validating Real-World Bug-Fixes with Code Agents. Advances in Neural Information Processing Systems 37 (NeurIPS 2024).

[40] Popper (2002). The Logic of Scientific Discovery. Routledge.

[41] Hevner et al. (2004). Design Science in Information Systems Research. MIS Quarterly.

[42] Peffers et al. (2007). A Design Science Research Methodology for Information Systems Research. Journal of Management Information Systems.
