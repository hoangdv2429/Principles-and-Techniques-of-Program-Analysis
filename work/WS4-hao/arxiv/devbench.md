## Case Study: UT Specifications from Prose PRDs (DevBench)

Req2Test-Bench inputs are structured Gherkin scenarios, whereas real requirements are usually prose. We therefore ran the generative BA tool on the PRDs of two DevBench Java repositories (`idcenter`, `java_heap`), selected among five for PRD clarity and for tests that need no external services, and translated its 52 UT specification cases into JUnit (AI-assisted, reviewed by one author). *Descriptive.*

| Repo | Generated | Compiled | **Bound** | Executed | **Passed** |
|---|---|---|---|---|---|
| idcenter | 20 | 20 | 20 | 20 | 18 |
| java_heap | 32 | 32 | 20 | 20 | 20 |
| Total | 52 | 52 | **40** | 40 | **38** |

**Binding, not the oracle, is the main failure stage.** All 12 unbound cases (java_heap) require components absent from the implementation: the tool turned the PRD's performance-measurement goals into functional modules with their own interfaces. **Both oracle failures sit on a PRD contradiction the tool had detected.** For `idcenter`, the PRD says the command generates *N* IDs but also that a count of 100 yields a 200-line file. The tool raised this as an open question at the SRS stage, yet the UT specification silently chose "exactly N IDs" and kept the cases active. Overall, 43/52 cases agree with the PRD. Line coverage rose by 19.8 points (idcenter) and 27.0 points (java_heap), but mutation testing was not run, so fault detection is unknown.

As on Req2Test-Bench, where 72/73 failing runs broke at API or framework calls, 12/14 non-passing DevBench cases stop at binding, through a different mechanism: the specification is written from the PRD before any code exists. The counts use different units, so only the direction is comparable. Limitations: two small repositories, one tool run each, and a single human reviewer of the AI-proposed labels.
