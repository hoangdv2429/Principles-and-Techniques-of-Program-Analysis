## Background and related work

### Information available to test generators (RQ2)

Liang et al. \cite{liang2026llmtestgen} organize 95 sources along testing goal, model-visible information, generation mechanism, and quality evidence. Two observations motivate this study: evidence types are not interchangeable (a running, high-coverage test matching a reference implementation need not have a requirement-consistent oracle), and a code-seeing generator may copy its behaviour, including faults, into the oracle.

Most unit-test studies show the implementation. Walczak et al. \cite{walczak2026impact} report that docstrings help adequacy more than full implementations, and chain-of-thought reaches 96.3% branch coverage but only 57% mutation score. MuTAP \cite{dakhel2024effective} prompts with surviving mutants; A3Test \cite{alagarsamy2024a3test} adds assertion knowledge and signature checking, raising correct tests by 147% over AthenaTest. All assume available, correct code.

Huang et al. \cite{huang2026incorrect} compare five prompt styles over 11 models: description plus correct code improves accuracy by 57%, coverage by 12%, and fault detection by 24% over description plus faulty code. Zhao et al. \cite{zhao2026misguidance} define misguided tests as passing on buggy but failing on fixed versions; across 318 buggy Defects4J methods, buggy instead of fixed code raises them from 16.46 to 137.69, motivating LLM-written docstring descriptions as input.

**Gap.** Single-function studies; none measures implementation visibility for a repository agent with executable feedback and requirement-scenario expectations, including buggy code (RQ2).

### Generating tests and expected outcomes from requirements (RQ1)

Navarro and Ibarra \cite{navarro2026automatic} map 61 studies (2004–2024): free-text requirements, mostly intermediate automation, precision (often syntactic validity) most reported, mutation score in only 6. CiRA \cite{fischbach2023automatic} extracted conditions for minimal acceptance tests, reaching 71.8% of 578 handwritten tests at three industrial partners. Alagarsamy et al. \cite{alagarsamy2025enhancing} fine-tuned GPT-3.5 on requirement text, reaching 67.09% requirement agreement and 61.7% coverage without mutant killing.

BDD uses Given–When–Then: Binamungu and Maro \cite{binamungu2023bdd} find quality measures lacking in 166 studies and little industrial perspective; Hassani et al. \cite{hassani2026law} had 10 people evaluate 60 LLM-generated Gherkin scenarios, finding omissions, fabricated details, and confused intentions despite high scores; Ferreira et al. \cite{ferreira2025acceptance} chain user stories → Gherkin → Cypress scripts, with 60% correct at first and 92% after small fixes.

Milchevski et al. \cite{milchevski2025multistep} generate system-level test specifications as intermediate artefacts in automotive engineering. Req2Test-Bench \cite{qi2026req2test} is the only benchmark here scoring requirement-generated tests by fault detection: 5,086 instances, 8 open-source projects, best 82.8% pass and 33.8% kill-complete; DevEval \cite{li2024deveval} covers the full life cycle. For oracles, Ma and Eisty \cite{ma2026requirements} generate Java oracle code from business requirements for 10 real Defects4J Lang bugs without source or input–output examples; agreement is higher with requirement-derived than with system oracles, accuracy varies strongly by bug and model, and correlations with requirement ambiguity are weak (preliminary preprint).

**Gap.** Apart from Req2Test-Bench, evaluation is mostly syntactic, similarity-based, or perceptual, with coarse failure analysis \cite{ferreira2025acceptance}; none traces requirement-generated tests through generation → compilation → binding → execution → oracle (RQ1).

### Measuring test quality (RQ3)

Coverage does not show whether outcomes are checked. Schwartz et al. \cite{schwartz2018investigating} run developer suites (≥80% statement coverage) on 163,919 mutants of 10 Java programs: killing varies by fault type, and hard-to-kill faults corrupt internal state, requiring strong oracles. Zhu et al. \cite{zhu2021kill} find observability—especially direct method calls—predicts mutation score better than ordinary code metrics; Ba et al. \cite{ba2026metamorphic} propose Metamorphic Coverage, 4× more sensitive than line coverage and 359× cheaper than mutation testing. For LLM tests, Zhao et al. \cite{zhao2026coverage} replicate studies on >100,000 tests from 11 LLMs on Defects4J: coverage and raw mutation score correlate moderately-to-strongly with real-bug detection across models on correct code, weakly within a model, and not at all with faulty code. Papadakis et al. \cite{papadakis2019mutation} survey >400 studies and give seven practical guidelines for controlled mutation experiments.

**Gap.** This relation is unstudied for agent tests from requirement scenarios without implementation, including whether Pass and coverage predict KillComplete among passing tests (RQ3).

### UT specifications and industrial deployment (RQ4)

Tools are used in practice: Milchevski et al. \cite{milchevski2025multistep} compare specifications with historical documents via ROUGE-L, BERTScore, and LLM judgements and interview 10 engineers (30–40% estimated time savings, subjective); Ferreira et al. \cite{ferreira2025acceptance} manually match test cases to Gherkin (€0.12/script, 16 developers, one accidental real fault); CiRA \cite{fischbach2023automatic} measures tests kept in the handwritten suite.

Industrial reports show LLMs improving real suites: TestGen-LLM \cite{alshahwan2024testgen} adds tests filtered for measurable improvements (75% build, 57% stable pass, 25% coverage gain, 73% accepted in production); ACH \cite{harman2025mutation} targets bug classes with mutants (10,795 Kotlin Android classes, 9,095 mutants, 571 tests); TestPilot \cite{schafer2024empirical} reaches median 70.2% statement and 52.8% branch coverage on 25 npm packages; ChatUniTest \cite{chen2024chatunittest} adds generation–validation–repair; IntUT \cite{nan2025intut} adds test intentions, increasing branch coverage by 94% on three industrial Java projects.

On oracles, Barr et al. \cite{barr2015oracle} frame expected-versus-observed behaviour; Wang et al. \cite{wang2026reag} generate acceptance oracles from requirements (3.91/5 in an industrial case study); Konstantinou et al. \cite{konstantinou2024oracles} find LLM oracles on 24 Java repositories mostly follow actual code and miss bugs; TOGA \cite{dinella2022toga} generates oracles from method context; Bodicoat et al. \cite{bodicoat2025oracle} improve oracle accuracy by adding the full class. All evaluate individual oracles; this study evaluates whole-test KillComplete and fault copying. Runeson and Höst \cite{runeson2009guidelines} provide the case-study framework.

**Gap.** Existing work uses similarity, LLM scores, perception, or coverage and Pass; none scores UT specifications as tests by mutants killed by original tests, measures verification-gate cost, or asks the department's tool developer about applicability (RQ4).

### Positioning and literature search limits

Five closest works are Req2Test-Bench \cite{qi2026req2test}, Konstantinou et al. \cite{konstantinou2024oracles}, TestGen-LLM \cite{alshahwan2024testgen}, ACH \cite{harman2025mutation}, and SWT-Bench \cite{mundler2024swtbench}. We keep scenarios as ground truth, separate failure stages along the outcome ladder, measure fault copying and gate cost, and include the department's tool developer assessment; scope is two open-source projects and one evaluator, not an enterprise deployment.

The review added 12 papers (7 required, 3 gap-selected via Crossref, 2 screened). Six arXiv queries on 10 December 2026 yielded 1,046 raw records; deduplication left 527, title screening 222, abstract screening 149, publication checks 20 candidates, 10 with published versions, and 2 selected. Criteria were fixed beforehand (2020–2026 publication except required papers; relevance to LLM/agent test generation or oracles; link to an RQ; no overlap with 22 earlier or 7 required papers; excluding preprints unless required, test repair/readability/summarization, out-of-scope domains, redundant directions). Scopus, IEEE Xplore, and ACM Digital Library were inaccessible, so only arXiv and Crossref were searched; one additional preprint \cite{ma2026requirements} is cited for RQ1 context outside the 12.
