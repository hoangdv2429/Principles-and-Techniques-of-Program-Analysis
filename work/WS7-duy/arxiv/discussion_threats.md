## Discussion

### Synthesizing the Outcome Ladder

Two bottlenecks govern agent-generated tests. **Before passing**, 72/73 failures (E1 + A+) are API/framework binding errors. Giving the agent access to the implementation and test execution improved Pass@1. A preliminary ablation (45 `python-docx` instances, one run) suggests that execution feedback may explain part of this improvement. Adding unverified UT specs from the generative BA tool showed no KC gain beyond run-to-run variability on 45 instances—consistent with 71.3% of 415 UT cases repeating examples and 25.8% being untestable against the target.

**After passing**, nearly half of E1 passing tests miss reference mutants ($P(\text{KC}\mid\text{pass})=54\text{--}58\%$), mostly unreached (93.3% `python-docx`, 68% `algorand-sdk`). On buggy code, "scenario-is-truth" raises M1 by +10.9 pp without raising observed fault copying (clean-code failures 20→25/320). Wrapping A+ in bounded Gate 2 + Gate 4 verification and repair raises `KC_outside` from 15/38 to 24/38 ($p=0.0156$) at ~63% more observed tokens and extra gate runtime.

### Self-Correcting Our Initial RQ1 Diagnosis

Req2Test-Bench labeled 100% of failures `assertion_failure`, initially suggesting an *oracle* bottleneck. Inspecting all 73 traces (verified 73/73) overturned this: 72/73 were binding errors (59 overwriting Behave's `context.table`, 6 calling `getRequestUrl()` before `execute()`, 4 passing `false` to boolean setters), and only 1 was an oracle defect—motivating Gate 2 and showing why coarse benchmark labels require trace audits.

### Implications for the Department

Within public-benchmark scope (not production deployment), three steps follow: (1) enrich UT specs with boundary/negative cases, surface open-question flags rather than silently resolving contradictions (as in DevBench `idcenter`), and keep UTQ-01 advisory in human review; (2) adopt gates incrementally—Gate 2 first, Gate 3 prompting whenever agents see code, and Gate 4 selectively where ~63% extra token cost is justified; (3) never accept generated tests on Pass@1 alone.

## Threats to Validity

**Construct validity.** KC depends on reference tests and synthetic mutants rather than production defects. Clean-code failure is an indirect false-alarm proxy; failure-stage and M2 labels were AI-proposed and human-reviewed (one reviewer in the prompt experiment on buggy code). UT inter-rater agreement was moderate before adjudication ($\kappa=0.63$ [0.42, 0.83]; medium batch 0.58 vs. pilot 0.80), with 391/415 cases reviewed in groups.

**Internal validity.** A vs. A+ (and E2 vs. its control arm) used different hosts, accounts, and dates, with 6/45 quota retries in A+ run 2 (the prompt experiment interleaved arms within each batch, and the confirmatory run on one host). A+ noise comparison, reachability, historical ceilings, and UTQ-01 are *post-hoc* (the 7-instance Gate 1 subset is optimistic). In the confirmatory run: (i) `gates` used up to two repairs and ~63% more observed tokens without a prespecified budget-matched control. A *post-hoc* descriptive reanalysis (no test) comparing `gates` to two independent one-shot runs (`control` plus initial `gates`) found even oracle best-of-two selection achieved only `KC_outside` 15/38 (11.4M tokens) vs. 24/38 for `gates` (9.0M), though two draws do not replace a prespecified budget-matched arm; (ii) both Gate 4 (mutant diffs from $S_i$) and Gate 2 (clean-code sandbox errors, analogous to arm B execution) leak target behavior; (iii) the confirmatory run bundles Gates 2 and 4 without isolating either—omitting Gates 1 and 3 reflected quota/schedule limits (post-protocol; Gate 3 was tested on buggy code, Gate 1 via UTQ-01); (iv) 2/40 instances were symmetrically excluded for BA call-cap exhaustion, and held-out splits are by instance ID, not feature or repo.

**External validity.** All experiments (including C1, C3) used one model (`gpt-6.1-sol`, Codex 0.161.0) on two Req2Test-Bench projects and two small DevBench Java repos; cross-model replication is future work. Company RF/DD documents are under NDA; DevBench PRDs only partly bridge Gherkin to prose. Department-tier inputs involve direct stakes on public artifacts: the interview had two practitioners, while the assessment reflects a single evaluator (P1, also primary BA-tool developer), and one team member acted as interviewer, informant, and UTQ-01 author—making department feedback preliminary expert opinion rather than independent validation.

**Conclusion validity.** Sample sizes limit power (180 in E1, 45 in A+, 38 pairs / 7 nonzero clusters in the confirmatory run, exact two-sided $p\ge 2/128$). Pooled E1 estimates are *post-hoc* and do not establish per-run KC significance. Two runs give coarse variance estimates, and bootstrap upper bounds vary in the third decimal place with cluster order (36.67 vs. 36.84 pp) without changing conclusions.
