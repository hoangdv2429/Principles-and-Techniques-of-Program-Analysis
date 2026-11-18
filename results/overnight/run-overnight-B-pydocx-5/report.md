# Req2Test-Bench report: run `overnight-B-pydocx-5`

Benchmark version: 1.1.

**SUBSET run: not every instance of the split was evaluated, so its values are not comparable to the leaderboard.** Selection: the instances listed in /home/linux_system/work/results/overnight/inputs/eval-B-pydocx.ids.txt from the eval split (python-docx 5 of 237).

**Benchmark 1.1 population.** 0 instance(s) of this run are outside it: they were scored into `instances.jsonl`, and no measure or disclosure below counts them; summary.json (`population`) lists them (`benchmark/config/benchmark_2.0_population.yml`).

Values are percentages, and a non-passing test counts as 0 in every column. The headline is `leaderboard` mode, the aggregation of the leaderboard. `exact` mode is printed beside it (`docs/metrics.md`).

## Mode `leaderboard` (the headline: the leaderboard's aggregation; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R |
|---|---|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 5 | 80.0 | 40.0 | 68.9 | 74.8 | 79.5 |
| **mean** | TH | | **80.0** (1 of 8 projects) | **40.0** (1 of 8 projects) | **68.9** (1 of 8 projects) | **74.8** (1 of 8 projects) | **79.5** (1 of 8 projects) |

## Mode `exact` (each measure over the instances it is defined for; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R | KillComplete@1 (strict) | KillComplete@1 (recall ≥ 0.95) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 5 | 80.0 | 40.0 | 68.9 | 74.8 | 79.5 | 40.0 | 80.0 |
| **mean** | TH | | **80.0** (1 of 8 projects) | **40.0** (1 of 8 projects) | **68.9** (1 of 8 projects) | **74.8** (1 of 8 projects) | **79.5** (1 of 8 projects) | **40.0** (1 of 8 projects) | **80.0** (1 of 8 projects) |

## Disclosures

- python-docx/th: none

## Scoring rules

- python-docx: single_observation family, candidate timeout = drop, crash kill = false
