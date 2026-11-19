# Req2Test-Bench report: run `Aplus-pilot-algorand-sdk`

Benchmark version: 1.1.

**SUBSET run: not every instance of the split was evaluated, so its values are not comparable to the leaderboard.** Selection: the instances listed in /home/linux_system/r2t-work/Aplus/eval-algorand-sdk.ids from the eval split (algorand-sdk 7 of 111).

**Benchmark 1.1 population.** 0 instance(s) of this run are outside it: they were scored into `instances.jsonl`, and no measure or disclosure below counts them; summary.json (`population`) lists them (`benchmark/config/benchmark_2.0_population.yml`).

Values are percentages, and a non-passing test counts as 0 in every column. The headline is `leaderboard` mode, the aggregation of the leaderboard. `exact` mode is printed beside it (`docs/metrics.md`).

## Mode `leaderboard` (the headline: the leaderboard's aggregation; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R |
|---|---|---:|---:|---:|---:|---:|---:|
| algorand-sdk | TH | 7 | 57.1 | 42.9 | 56.5 | 53.5 | 56.7 |
| **mean** | TH | | **57.1** (1 of 8 projects) | **42.9** (1 of 8 projects) | **56.5** (1 of 8 projects) | **53.5** (1 of 8 projects) | **56.7** (1 of 8 projects) |

## Mode `exact` (each measure over the instances it is defined for; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R | KillComplete@1 (strict) | KillComplete@1 (recall ≥ 0.95) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| algorand-sdk | TH | 7 | 57.1 | 42.9 | 56.5 | 53.5 | 56.7 | 42.9 | 57.1 |
| **mean** | TH | | **57.1** (1 of 8 projects) | **42.9** (1 of 8 projects) | **56.5** (1 of 8 projects) | **53.5** (1 of 8 projects) | **56.7** (1 of 8 projects) | **42.9** (1 of 8 projects) | **57.1** (1 of 8 projects) |

## Disclosures

- algorand-sdk/th: none

## Scoring rules

- algorand-sdk: single_observation family, candidate timeout = drop, crash kill = false
