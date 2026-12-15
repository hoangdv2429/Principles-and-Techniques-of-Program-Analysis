## Discussion

### Synthesizing Findings Across the Outcome Ladder

Viewing RQ1–RQ4 along the outcome ladder reveals two distinct bottlenecks. First, **before a test passes**, failures are overwhelmingly API and framework binding errors (72/73 failures across E1 and A+). Giving the agent access to implementation code helps primarily because it lets the agent execute and bind tests correctly: when execution is disabled (`B-norun`), Pass@1 drops back to the target-hidden level (84.4% vs. 84.4%). Conversely, supplying prose UT specifications from the generative BA tool without verification did not yield a detectable difference beyond run-to-run variability on 45 instances—consistent with our coding of 415 UT cases showing that 71.3% repeat existing scenario examples and 25.8% are untestable against the scenario's target.

Second, **after a test passes**, roughly half of passing tests in E1 still miss reference mutants ($P(\text{KC} \mid \text{pass}) = 54\text{--}58\%$), mostly because tests never execute the mutated branches (93.3% unreached in `python-docx`, 68% in `algorand-sdk`). When code contains bugs, a concise "scenario-is-truth" instruction increases seeded-fault detection by +10.9 percentage points without increasing observed fault copying (though clean-code failures rise from 20/320 to 25/320). Finally, wrapping generation in an automated verification-and-repair loop (G2/G4 in BG-09) raises outside-sample KillComplete on held-out instances from 15/38 to 24/38 ($p = 0.0156$), demonstrating that post-generation execution and sampled-mutation feedback meaningfully strengthen fault detection beyond one-shot A+ generation—at the cost of roughly 63% higher observed generation/repair tokens and additional gate execution time.

### Methodological Lesson: Self-Correcting Our Initial RQ1 Conclusion

An important lesson from our study concerns **trusting benchmark error labels**. In our initial milestone analysis, we relied on Req2Test-Bench's automated outcome field, which tagged 100% of test failures as `assertion_failure`, and tentatively concluded that agents struggled primarily with *oracles*. Manual inspection of all 73 failing traces (classified by one researcher and independently verified 73/73 by a second) overturned that conclusion: 72/73 failures were framework or API binding errors—59 from overwriting Behave's reserved `context.table` attribute, 6 from calling `getRequestUrl()` before `execute()`, and 4 from invoking boolean setters with `false`—while only 1 was a true oracle defect. That re-diagnosis shifted our intervention design from rewriting specifications to adding static and sandbox binding checks (Gate 2). We report this correction explicitly as a caution against accepting coarse benchmark failure labels at face value.

### Practical Implications for the Department

All empirical numbers reflect evaluation of the department's generative BA tool on public benchmarks, not a production enterprise deployment. Within that scope, three actionable recommendations emerge:

1. **Upgrade UT specifications before treating them as test-generation inputs.** Specifications that merely rephrase scenario examples add negligible signal; the tool should prioritize boundary and negative cases, preserve open-question flags rather than silently resolving requirement contradictions (as observed in DevBench `idcenter`), and surface advisory checks (such as UTQ-01) during human review.
2. **Adopt a phased verification workflow.** Gate 2 (static framework checks plus isolated sandbox execution) catches binding failures cheaply and should be adopted first. Gate 3 ("scenario-is-truth" prompting) is nearly zero-cost whenever the agent views implementation code, provided clean-code failures are monitored. Gate 4 (sampled mutation) should be restricted to passing tests on critical modules where ~63% higher token usage and mutation runtime are acceptable.
3. **Do not use Pass@1 alone as an acceptance criterion.** Roughly half of passing agent-generated tests miss faults killed by developer tests; quality gates must incorporate execution-path coverage or sampled mutation.

## Threats to Validity

### Construct Validity

- **Dependence of KillComplete on developer tests.** KC measures whether generated tests kill the same mutants as the reference suite; faults missed by developer tests are not rewarded.
- **Mutants as proxies for real defects.** Automatically generated mutants do not guarantee equivalence to real-world production bugs.
- **Indirect measures for false alarms and fault copying.** Clean-code test failures serve as a proxy for false alarms. Fault-copy (M2) and failure-stage labels were AI-proposed and human-reviewed (only a single reviewer for `y1-mo-rong`).
- **UT specification coding reliability.** Inter-rater agreement on the 51-case stratified sample was moderate ($\kappa = 0.63$, 95% CI [0.42, 0.83]) before adjudication, lower on the medium batch (0.58) than on the pilot (0.80); 391/415 cases were reviewed in groups rather than individually.

### Internal Validity

- **Environment differences across A and A+ (and E2 vs. E2ctrl).** A and A+ ran on different hosts, accounts, and dates, and 6/45 instances in A+ run 2 experienced quota-interrupted retries. The extended study (`y1-mo-rong`) and confirmatory study (BG-09) mitigated this by interleaving paired arms on the same host and account.
- **Post-hoc analyses.** Comparisons of A+ against run-to-run variability, surviving-mutant reachability, historical Gate 1/2/4 simulations, and the UTQ-01 rule were defined after inspecting data and represent post-hoc upper bounds or exploratory signals. In particular, the 7-instance Gate 1 subset was selected where A+ underperformed, yielding an optimistic estimate.
- **BG-09 budget mismatch and lack of a budget-matched control.** The `gates` arm received up to two bounded repair sessions and consumed approximately 63% more observed generation/repair tokens than one-shot `control` (with one error session missing token telemetry). Without a budget-matched control (e.g., generating twice under `control` and selecting a passing candidate), we cannot separate the effect of extra attempts/tokens from gate-specific feedback.
- **BG-09 information leakage through both Gate 2 and Gate 4.** Gate 4 repair sessions receive mutant diffs from the 10-mutant sample $S_i$, exposing parts of the hidden implementation. Moreover, Gate 2 executes generated tests against clean code inside a sandbox and returns execution error logs to the agent—creating a second behavioral leakage channel analogous to test execution in arm B of E1. Although `KC_outside` excludes $S_i$, both channels remain threats to internal validity.
- **Composite gate effect and symmetric exclusions in BG-09.** BG-09 measures the bundled G2/G4 gate-and-repair workflow and cannot isolate individual gate contributions. Two of 40 sampled instances were symmetrically excluded prior to final analysis because the BA tool hit its call cap; held-out partitioning is by instance ID rather than by feature file or repository.

### External Validity

- **Single model and limited repositories.** All experiments—including C1 and C3—used one model (`gpt-6.1-sol` via Codex CLI 0.161.0) on two Req2Test-Bench projects (`python-docx`, `algorand-sdk`) and two small Java DevBench repositories. Generalization to other models, languages, or enterprise codebases is unestablished (cross-model replication is left to future work).
- **Gherkin vs. proprietary requirements.** Production requirements at the company (functional requirements and detailed design documents) are protected by NDA and could not be analyzed; DevBench PRDs only partially bridge this gap.
- **Department-tier evaluation and dual roles.** The department assessment (BG-07, BG-10) involves a single practitioner evaluating public-benchmark outputs rather than a live module pilot. Furthermore, department-tier inputs come from individuals with direct stakes in the tool and study: P1 is both the primary developer of the generative BA tool and the sole BG-10 evaluator, while one research-team member (source `[H]`) served simultaneously as interviewer, supplementary informant on four current-state questions, and author of the advisory UTQ-01 rule. Consequently, department-tier feedback constitutes preliminary expert opinion rather than independent industrial validation.

### Conclusion Validity

- **Limited sample sizes and statistical power.** E1 (180 instances) had modest power for small KC differences; A+ used 45 instances; BG-09 had 38 pairs across 13 feature clusters, with only 7 nonzero cluster differences (minimum attainable exact two-sided $p = 2/128 = 0.015625$).
- **Post-hoc pooling and non-determinism.** Pooled two-run E1 estimates are post-hoc and cannot be used to assert per-run KC significance. Each run is a single stochastic draw; although we repeated E1 and A+, two runs provide only a coarse estimate of variance.
- **Bootstrap ordering sensitivity.** Cluster-bootstrap confidence bounds vary in the third decimal place depending on cluster traversal order (e.g., BG-09 upper bound 36.67 vs. 36.84 percentage points in independent scripts), without affecting any conclusion.
