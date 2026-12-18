## RQ4 (Part 1): Do UT specifications improve fault detection?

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
