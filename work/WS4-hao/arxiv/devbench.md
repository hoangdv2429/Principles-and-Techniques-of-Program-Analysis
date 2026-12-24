## Case Study: UT Specifications from Prose PRDs (DevBench)

Req2Test-Bench inputs are structured Gherkin scenarios; real requirements are usually prose. We ran the generative BA tool on the PRDs of two DevBench Java repositories (`idcenter`, `java_heap`), chosen among five for PRD clarity and for tests that need no external services, and translated its 52 UT cases into JUnit with AI assistance. *Descriptive.*

*Table 6. DevBench UT cases reaching each stage.*

| Repo | Generated | Compiled | **Bound** | Executed | **Passed** |
|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 |
| java_heap | 32 | 32 | 20 | 20 | 20 |
| Total | 52 | 52 | **40** | 40 | **38** |

**Binding, not the oracle, is the main failure stage.** All 12 unbound cases (java_heap) require components the implementation lacks: the tool turned the PRD's performance-measurement goals into functional modules. **Both oracle failures sit on a PRD contradiction the tool had detected.** The `idcenter` PRD says the command generates *N* IDs but also that a count of 100 yields a 200-line file. The tool asked about this at the SRS stage, yet the UT specification silently chose "exactly N IDs". Overall, 43/52 cases agree with the PRD. Line coverage rose by 19.8 points (idcenter) and 27.0 points (java_heap); mutation testing was not run.

On Req2Test-Bench, 72/73 failing runs broke at API or framework calls; here 12/14 non-passing cases stop at binding, by a different mechanism: the specification is written from the PRD before code exists. The units differ, so only the direction is comparable. Limitations: two small repositories, one tool run each, and one human reviewer of the AI-proposed translations and labels.
