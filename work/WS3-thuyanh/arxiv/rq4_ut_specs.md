## RQ4 (Part 1): Do UT specifications improve fault detection?

**What the UT specification adds.** The generative BA tool wrote 415 UT cases for 18 features (86 in the pilot, 329 in the medium sample). We compared each case with its Gherkin scenario using five codes in priority order: *untestable* > *contradiction* > *new error case* > *new boundary case* > *restates Examples*. An LLM proposed a code and rationale per case; one author reviewed 24 cases one by one and the remaining 391 in groups, after reading each group's shared rationale (a threat, since our rule asks for case-by-case review).

| Code | Cases | Share |
|---|---:|---:|
| Restates Examples | 296 | 71.3% |
| Untestable | 107 | 25.8% |
| New boundary case | 11 | 2.7% |
| Contradiction | 1 | 0.2% |
| New error case | 0 | 0.0% |

Of the 107 untestable cases, 102 check the wrong object: in the two `algorand-sdk` `*_paths` features the scenario checks the URL path, while the UT case checks the response content. Only 11 cases, in two features, add a boundary condition.

**Coding reliability.** Two other authors re-coded 51 cases, selected in advance, by hand and blind to the first codes: 42/51 cases agreed, κ = 0.63 (95% bootstrap CI [0.42, 0.83]), moderate. Seven of the nine disagreements were expectations that paraphrase the Examples (*restates Examples* versus *untestable*); a codebook rule for them was added after measuring, so we report κ before reconciliation.

**A+ compared with A.** Arm A+ adds the scenario's UT cases to the task of arm A. On the 45 medium-sample instances, two runs per arm:

| Metric (45 instances) | A run 1 | A run 2 | A+ run 1 | A+ run 2 |
|---|---:|---:|---:|---:|
| Pass@1 | 82.2% | 80.0% | 82.2% | 75.6% |
| KC@1 | 44.4% | 48.9% | 51.1% | 42.2% |

Averaged over runs, A and A+ both reach KC on 21/45 instances (46.7%). Differences between runs of the two arms (−3 to +3 instances) lie within run-to-run variability: rerunning A changes the KC outcome of 2 instances, and rerunning A+ changes 10. We detect no difference beyond this variability, which does not show that the specification has no effect. The comparison is descriptive and *post hoc*: the arms ran on different hosts, accounts and dates, and 6/45 instances of A+ run 2 were regenerated after a quota block.

**Gate 1 (G1) as rule UTQ-01.** From these codes the group wrote an advisory rule, UTQ-01, for the tool's quality report; it is on a branch of the tool, in a pull request the owner has not yet merged. It flags an active UT case whose expectation and steps share no content word with any `Then` step, ignoring quoted values and `<placeholders>`. On the 415 cases it flags 153 cases and catches 102/107 untestable cases (95.3%); precision is 102/153 (66.7%). The 51 false alarms come from four features whose cases paraphrase the `Then` step. Our reimplementation from the description also catches 102/107 but raises 29 false alarms; all 22 extra flags of the tool are in one feature (`v2algodclient_responses`). All 102 catches come from the two `*_paths` features, which share one kind of mismatch; the rule misses the other five untestable cases. The matching catch count shows agreement on these features, not that the rate holds elsewhere.

These figures are an upper bound on benefit: the rule was chosen after seeing the codes and measured on the same cases; the codes come from one reviewer with κ = 0.63; and removing all untestable cases at most turns A+ back into A: on the 7 instances whose UT cases are all untestable, KC is 71% for A and 43% for A+, a group itself defined after seeing the results.

**Held-out check (descriptive).** We drew 50 UT cases, selected in advance with a fixed seed, from seven features outside the 415; an LLM proposed codes, one author reviewed them, and the codes were committed before running the reimplementation. The sample had 46 cases restating Examples, 4 new boundary cases and no untestable case, and no `*_paths` feature, so it cannot estimate the catch rate. The rule flagged 1/50 cases, and that flag was a false alarm. We then re-measured on the 109 active cases that the tool regenerated for the two `*_paths` features, all taken; an LLM proposed codes, one author reviewed each case, and the codes were committed before running the rule. All 109 are untestable; the rule catches 108/109 with no false alarm, missing one case whose steps mention a "request". This shows only that the rule still catches this mismatch when the tool regenerates the same two features.

**Answer (RQ4, part 1).** The UT specification mostly restates the scenario (71.3%) and a quarter of it cannot be checked (25.8%). Given to the agent, it shows no difference from A beyond run-to-run variability (KC 46.7% for both). A lexical rule finds most untestable cases in the data used to choose it, with one false alarm in three, still catches 108/109 on regenerated specifications of the two features it was chosen on, and its catch rate on other features remains unmeasured. To help, the tool's UT cases need new boundary and error cases and checks on the object the scenario targets; the next section evaluates verification gates after generation.
