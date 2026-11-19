# Req2Test-Bench report: run `Aplus-pilot-python-docx`

Benchmark version: 1.1.

**SUBSET run: not every instance of the split was evaluated, so its values are not comparable to the leaderboard.** Selection: the instances listed in /home/linux_system/r2t-work/Aplus/eval-python-docx.ids from the eval split (python-docx 6 of 237).

**Benchmark 1.1 population.** 0 instance(s) of this run are outside it: they were scored into `instances.jsonl`, and no measure or disclosure below counts them; summary.json (`population`) lists them (`benchmark/config/benchmark_2.0_population.yml`).

Values are percentages, and a non-passing test counts as 0 in every column. The headline is `leaderboard` mode, the aggregation of the leaderboard. `exact` mode is printed beside it (`docs/metrics.md`).

## Mode `leaderboard` (the headline: the leaderboard's aggregation; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R |
|---|---|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 6 | 50.0 | 0.0 | 21.7 | 17.6 | 17.6 |
| **mean** | TH | | **50.0** (1 of 8 projects) | **0.0** (1 of 8 projects) | **21.7** (1 of 8 projects) | **17.6** (1 of 8 projects) | **17.6** (1 of 8 projects) |

## Mode `exact` (each measure over the instances it is defined for; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R | KillComplete@1 (strict) | KillComplete@1 (recall ≥ 0.95) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 6 | 50.0 | 0.0 | 21.7 | 17.6 | 17.6 | 0.0 | 0.0 |
| **mean** | TH | | **50.0** (1 of 8 projects) | **0.0** (1 of 8 projects) | **21.7** (1 of 8 projects) | **17.6** (1 of 8 projects) | **17.6** (1 of 8 projects) | **0.0** (1 of 8 projects) | **0.0** (1 of 8 projects) |

## Disclosures

- python-docx/th: none

## Scoring rules

- python-docx: single_observation family, candidate timeout = drop, crash kill = false
