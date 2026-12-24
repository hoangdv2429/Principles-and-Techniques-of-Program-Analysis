## RQ1: Where do requirement-generated tests fail?

### Stage ladder and attribution

Each failing run is assigned to the first failing stage: generation (no file, exhausted budget, malformed output), compilation (syntax/type errors), binding (wrong name/signature, reserved attribute, missing setup, or wrong side-effect order in framework, SDK, or API calls), execution (environment/fixture/timeout), or oracle (reaches checks with a wrong outcome: requirement misunderstanding, wrong constant/format, or copied code behaviour). A binding error takes precedence over a wrong expectation; definitions and examples follow the report's five-stage codebook.

### E1 results

E1 has 180 paired instances for arm A (implementation hidden) and arm B (visible), two runs each. Pass@1 (exact 95% Clopper–Pearson CI): run 1 A 158/180 = 87.8% [82.1; 92.2], B 173/180 = 96.1% [92.2; 98.4]; run 2 A 159/180 = 88.3% [82.7; 92.6], B 171/180 = 95.0% [90.7; 97.7]. All 59 failing runs are labelled `assertion_failure` (run 1: A 22, B 7; run 2: A 21, B 9), yet case reading finds one oracle failure (a datetime constant without `tzinfo`); the other 58 fail at binding or API calls, none earlier. Three binding families dominate: `context.table`, reset per step (59 of 73 cases, 50 in E1); `getRequestUrl()` before `execute()` (6 of 73, 2 in E1); and boolean setters when false (4 of 73, 3 in E1). **Evidence type:** E1 Pass@1/CIs are protocol-specified; stage distribution is descriptive (manual reading; Hiền classified, Thuỳ Anh independently agreed on 73/73).

### A+ results: UT specifications from a generative BA tool

A+ keeps the implementation-hidden A task and adds UT specifications generated from the scenario by a generative BA tool. Batches: pilot 13 instances (3 features, one run) and sample 45 instances (15 features; python-docx 24, algorand-sdk 21); arms A and B use the same instances from both E1 runs.

| Batch | Branch | Pass@1 | KillComplete@1 |
|---|---|---:|---:|
| Sample (45) | A run 1 / run 2 | 37/45 = 82.2% / 36/45 = 80.0% | 20/45 = 44.4% / 22/45 = 48.9% |
| Sample (45) | **A+** | **37/45 = 82.2%** | **23/45 = 51.1%** |
| Sample (45) | B run 1 / run 2 | 42/45 = 93.3% / 42/45 = 93.3% | 21/45 = 46.7% / 25/45 = 55.6% |
| Pilot (13) | A run 1 / run 2 | 7/13 = 53.8% / 8/13 = 61.5% | 3/13 = 23.1% / 5/13 = 38.5% |
| Pilot (13) | **A+** | **7/13 = 53.8%** | **3/13 = 23.1%** |

A+ has 14 classified failing runs (pilot 6, sample run 1: 8; the 11 of sample run 2, classified later and not counted in the 73, also fail at binding), all at binding, none at oracle: 9 `context.table` (python-docx), 4 `getRequestUrl()` before `execute()` (algorand-sdk), 1 boolean setter false (algorand-sdk). UT specifications describe behaviour to check, not framework calls: none of 415 cases mentions `context` or `getRequestUrl()`, and 296/415 (71.3%) repeat Examples. On the two `*_paths` features, UT cases check returned content rather than URL paths. Adding UT specifications leaves 14/14 classified failures at binding; seeing code or running tests (branch B, Gate 2) helps, not more detailed behaviour text.

### Answer to RQ1

Combining both E1 runs and A+ (pilot and sample): **72/73 failing runs fail at binding or API calls = 98.6% (exact 95% CI [92.6; 99.97])**. Scope: E1 two runs (59 cases) and A+ pilot + sample run 1 (14 cases); classifier Hiền; independent reviewer Thuỳ Anh agreed on 73/73. Five-stage ladder over 73 failures: generation 0 — compilation 0 — binding 72 — execution 0 — oracle 1. **Evidence type:** descriptive — aggregate of E1 two runs and A+ (different machine, account, and date).

DevBench (PRD-style requirements) is a separate RQ4 case study (Hào), not merged into 72/73: all 52 UT cases compile; 12 stop at binding (non-existent components, all java_heap); 40 execute, 38 satisfy the oracle, and 2 fail at oracle due to PRD contradictions (idcenter). Thus 12/14 non-passing cases stop at binding and 2/14 at oracle—same direction, descriptive and separate.

**Interpretation.** The first bottleneck is binding (72/73), directly classified as API/framework call errors; at the first failing step, 23 of the 72 fail in Given/When, 31 reach Then but crash before comparing, and 18 compare and fail (6 `context.table`, 10 SDK call order or argument, 2 raw URL strings), so checking was not absent everywhere. The data **do not allow a conclusion about oracle strength**: binding errors hide most checking, and tests reaching checks fail because expectations depend on the wrong API call. Benchmark labels call all failures `assertion_failure`; trusting labels alone would blame the oracle, whereas reading cases shows 72/73 binding errors. This underpins C2 and Gate 2 (static rules plus sandbox).

**Limitations.** Two projects (python-docx, algorand-sdk), one model (gpt-6.1-sol via Codex), one to two runs per arm; labels AI-proposed, approved by Hiền, independently reviewed by Thuỳ Anh; the 72/73 count uses only the A+ pilot and run 1 of the 45-instance sample, with the repeated 45-instance run outside scope. The conclusion is scoped to test writing and does not generalize to all test generators.
