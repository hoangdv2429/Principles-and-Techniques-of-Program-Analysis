## Conclusion

We asked whether tests that a coding agent writes from requirements and UT specifications detect faults, and what a department needs before trusting them. Four answers emerge.

- **Failures concentrate at binding (RQ1).** 72/73 failing runs stop at API or framework binding, so failure analyses should read the failing stage instead of trusting benchmark outcome labels.
- **The benefit of seeing code comes from executing tests (RQ2).** Pass@1 rises consistently; fault detection rises less, and in a preliminary ablation, disabling execution removed the gain.
- **Passing is not enough (RQ3).** About half of the passing tests leave a developer-killed mutant alive.
- **Gates, not specifications alone, moved fault detection (RQ4).** UT specifications by themselves did not move KillComplete beyond run-to-run variability. The G2/G4 repair-and-feedback workflow did, on held-out pairs, at a measurable token cost. We attribute the effect to the whole workflow, not to an individual gate.

**What the department can use now.** Let agents execute their tests; add a fault-detection check beyond Pass; start the gates in warning mode and block only changes that touch the specification or the source of truth, as the department's tool developer suggested; keep the UT-quality rule (UTQ-01) advisory until it is measured out of sample.

**What was handed over.** The department's documents and code are under NDA, so every run used open-source repositories. We handed the department three things: the UTQ-01 rule and a proposal that places Gates 2–4 in the tool's test-generation loop, submitted as a pull request for the department's review; a command-line gate runner (v0.3), which a department developer re-ran offline and which reproduced the confirmatory warning counts (2/38 for Gate 2, 15/38 for Gate 4); and an anonymous expert assessment (Likert 5, 5, 4, 5). [Signed note of the department, to be filled after 18/12: the head of the department confirmed the study scope, reviewed the main results, and agreed to publication of aggregate results under the names "the company" and "the department".] None of this measures effectiveness on the department's own projects.

**Future work.** Replicate C1, C3 and the gates with another model under a protocol committed in advance; separate the gates from a budget-matched control with several attempts; label Gate 4 warnings against business contracts; keep versioned test snapshots so that assertions bent toward the code can be flagged (Gate 3); measure UTQ-01 on unseen UT specifications; and run the gate runner in warning mode on a real module once a data agreement allows it.
