## RQ1: Where do requirement-generated tests fail?

### Stage scale and attribution

We assign each failing run to the first stage where it fails:

1. **Generation:** the agent produces no test file, runs out of session budget, or returns a malformed output.
2. **Compilation:** the test does not compile (syntax, types).
3. **Wiring:** the test compiles but calls the framework, SDK, or API incorrectly — wrong name or signature, use of a reserved attribute, missing setup, or wrong order of side effects.
4. **Execution:** the test runs but fails due to environment, fixture, timeout, or infrastructure errors.
5. **Oracle:** the test reaches its checks but expects the wrong outcome — misunderstanding the requirement, a wrong constant or format, or copying the behaviour of the code.

Only the first failing step is considered. When a case both calls an API incorrectly and has a wrong expectation, the wiring error takes precedence because it is the direct cause. Full definitions and examples are in `work/WS2-hien/fail_causes.md` (§2–3).

### E1 results

E1 contains 180 paired instances for branches A (code hidden) and B (code visible), with two runs per branch. Pass@1 and exact 95% Clopper–Pearson intervals are:

| Run | Branch | Pass@1 | 95% CI |
|---|---|---:|---|
| 1 | A | 158/180 = 87.8% | [82.1; 92.2] |
| 1 | B | 173/180 = 96.1% | [92.2; 98.4] |
| 2 | A | 159/180 = 88.3% | [82.7; 92.6] |
| 2 | B | 171/180 = 95.0% | [90.7; 97.7] |

All 59 failing runs of E1 carry the benchmark label `assertion_failure` (run 1: A 22, B 7; run 2: A 21, B 9). Reading each case along the stage scale tells a different story: only one case fails at the oracle stage (a datetime constant without `tzinfo`); all remaining cases fail at the wiring or API-call stage. No case stops at generation, compilation, or execution.

Three wiring error families dominate:

- **Using `context.table` — a reserved attribute of behave (59 of all 73 cases, 50 in E1).** The test assigns a table to `context.table` to keep it between steps; behave resets this attribute per step, so later steps receive `None` and fail when calling `.cell`, `.rows`, `.style`, `.add_row`, and so on.
- **Calling `getRequestUrl()` before `execute()` (6 of 73, 2 in E1).** The SDK duplicates the path; the test should call `execute()` and read the path at the mock server or use `TestingUtils.verifyPathUrls`.
- **Boolean setters that still add a parameter when set to false (4 of 73, 3 in E1).** The expected value comes from the Examples table, but the test calls a setter instead of omitting the parameter.

**Evidence type.** Pass and CIs of E1 are protocol-based (E1 was designed beforehand); the failure-stage distribution is descriptive (all cases were read manually; Hiền classified them and Thuỳ Anh independently reviewed and agreed on 73/73).

### A+ results: UT specifications from the generative BA tool

The A+ branch keeps the A task (code hidden) and adds one information source: UT specifications generated from the scenario by the department's generative BA tool. There are two batches: a pilot of 13 instances (3 features, one run) and a 45-instance sample (15 features; python-docx 24, algorand-sdk 21). Branches A and B take the same instances from E1 and E1r2.

| Batch | Branch | Pass@1 | KillComplete@1 |
|---|---|---:|---:|
| Sample (45) | A run 1 / run 2 | 37/45 = 82.2% / 36/45 = 80.0% | 20/45 = 44.4% / 22/45 = 48.9% |
| Sample (45) | **A+** | **37/45 = 82.2%** | **23/45 = 51.1%** |
| Sample (45) | B run 1 / run 2 | 42/45 = 93.3% / 42/45 = 93.3% | 21/45 = 46.7% / 25/45 = 55.6% |
| Pilot (13) | A run 1 / run 2 | 7/13 = 53.8% / 8/13 = 61.5% | 3/13 = 23.1% / 5/13 = 38.5% |
| Pilot (13) | **A+** | **7/13 = 53.8%** | **3/13 = 23.1%** |

A+ has 14 failing runs (pilot 6, sample 8), and all 14 fail at the wiring/API-call stage (`goi_sai_api`), with none at the oracle stage. They fall into the same three families found in E1: `context.table` (9 cases, python-docx), `getRequestUrl()` before `execute()` (4 cases, algorand-sdk), and boolean setters with false (1 case, algorand-sdk). Across the generation → compilation → wiring → execution → oracle scale, every A+ failure stops at wiring.

**Why more detailed UT specifications still fail at wiring.** UT specifications describe what behaviour to check (inputs, expectations), not how to call the framework. None of the 415 UT cases mentions `context` in behave or `getRequestUrl()` (searching `input`, `expected`, `steps`, `precondition`); "execute" appears only as an ordinary verb in a step. Coding of the 415 UT cases shows that 296/415 (71.3%) merely repeat the scenario Examples, adding no information the agent did not already have. On the two `*_paths` features of algorand-sdk, the UT specifications check a different object than the scenario (the scenario checks URL paths, the UT case checks returned content), so they do not help the agent check paths correctly; the two failing runs in the sample (`v2algodclient_paths.feature:34`, `:58`) occur in exactly these features.

**Reading.** Adding UT specifications does not change the RQ1 bottleneck: in A+ as in A and B, the first failure is wiring the test to the framework/API (14/14). What helps at this stage is letting the agent see the code or run the test (branch B, gate 2), not a more detailed behaviour description.

### Answer to RQ1

Combining both E1 runs and A+ (pilot and sample): **72/73 failing runs fail at wiring or API calls = 98.6% (exact 95% CI [92.6; 99.97])**. Scope: E1 two runs (59 cases) and A+ pilot + sample (14 cases); classifier: Hiền; independent reviewer: Thuỳ Anh, agreement on 73/73 (`work/WS3-thuyanh/review_fail_causes.md`). On the five-stage scale, out of 73 failing runs: generation 0 — compilation 0 — wiring 72 — execution 0 — oracle 1.

| Scope | Failing runs | Wiring/API | Oracle | Wiring rate |
|---|---:|---:|---:|---:|
| E1 (2 runs) + A+ (pilot + sample) | 73 | 72 | 1 | 98.6% |

**Evidence type:** descriptive — aggregate of E1 two runs and A+ (A+ ran on a different machine, account, and date; see A+ section).

A separate case study on DevBench (PRD-style requirement documents) is reported in the RQ4 chapter (Hào) and is not merged into 72/73. On the 52 UT cases from two repositories (idcenter 20, java_heap 32), all 52 compile; 12 stop at wiring because the UT specification refers to code components that do not exist (all in java_heap); 40 execute, 38 satisfy the oracle, and 2 fail at the oracle because of contradictions in the PRD (idcenter). Thus 12/14 non-passing cases stop at wiring and 2/14 at the oracle — the same direction as 72/73, but **descriptive** and separate; numbers and counting rules are in `work/WS4-hao/bao_cao/so_lieu.md`, section 6.3.3.

**Interpretation.** The first bottleneck is wiring the test to the framework/API: 72/73 failing runs stop there. For these 72 cases the direct cause is classified as an API/framework call error; some still reach the checking step (6 `context.table` cases fail at an assertion and 2 compare raw URL strings), so one cannot say that checking was never performed in every case. The data **do not allow a conclusion about whether the oracle is strong or weak**: wiring errors hide most checking, and the cases that reach checks fail because expectations depend on the wrong way of calling the API/framework. The benchmark labels all failures `assertion_failure`; trusting only the label would conclude wrongly that the oracle is the problem, whereas reading the cases shows 72/73 are wiring errors. This is the basis for C2 and for gate 2 (static rules plus sandbox).

**Limitations.** Two projects (python-docx, algorand-sdk), one model (gpt-6.1-sol via Codex), one to two runs per branch; labels were proposed by AI, approved by Hiền, and independently reviewed by Thuỳ Anh; the 72/73 figure uses only the first A+ sample run (`results/Aplus2`), while the repeated run `Aplus2r2` is outside scope. The conclusion concerns how tests are written within this scope and does not generalize to all test generators.
