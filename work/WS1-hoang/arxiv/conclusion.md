## Conclusion

We asked whether tests that a coding agent writes from requirements and UT specifications detect faults, and what a department needs before trusting them. The short answer: passing is not enough, and checking each test by execution and by a few seeded faults, then letting the agent repair it, helps. Four findings support this.

- **Failures concentrate at binding (RQ1).** 72/73 failing runs stop at API or framework binding, so failure analyses should read the failing stage instead of trusting benchmark outcome labels.
- **Seeing code and running tests, together, raise the pass rate (RQ2).** Fault detection rises less, without per-run significance. The two factors are not separated; in a preliminary one-project ablation, code without execution gave no Pass@1 gain.
- **Passing is not enough (RQ3).** About half of the passing tests leave a developer-killed mutant alive.
- **Gates, not specifications alone, moved fault detection (RQ4).** UT specifications by themselves did not move KillComplete beyond run-to-run variability. The G2/G4 repair-and-feedback workflow did, on held-out pairs, at a measurable token cost. We attribute the effect to the whole workflow, not to an individual gate.

**What the department can use now.** Let agents execute their tests; add a fault-detection check beyond Pass; start the gates in warning mode and block only changes to the specification or the source of truth, as the tool developer suggested; keep the UT-quality rule (UTQ-01) advisory until its catch rate is measured on unseen specifications.

**What was handed over.** The department's documents and code are under NDA, so every run used open-source repositories. We handed the department the UTQ-01 rule with a proposal for Gates 2–4, as a pull request not yet merged on 18 December 2026, and a command-line gate runner (v0.3) that a department developer re-ran offline. Only Gate 1 has code in the tool, as an advisory rule (see Department Confirmation). None of this measures effectiveness on the department's own projects.

**Future work.** Replicate C1, C3 and the gates with another model under a protocol committed in advance; separate code visibility from execution (2×2), and the gates from a budget-matched control; label Gate 4 warnings against business contracts; keep versioned test snapshots so that assertions bent toward the code can be flagged (Gate 3); measure the catch rate of UTQ-01 on unseen UT specifications that contain untestable cases; and run the gate runner in warning mode on a real module once a data agreement allows it.
