# Req2Test-Bench report: run `E1r2-A-python-docx-c01`

Benchmark version: 1.1.

**SUBSET run: not every instance of the split was evaluated, so its values are not comparable to the leaderboard.** Selection: the instances listed in /home/linux_system/r2t-work/E1r2/eval-A-python-docx-c01.ids from the eval split (python-docx 21 of 237).

**Benchmark 1.1 population.** 0 instance(s) of this run are outside it: they were scored into `instances.jsonl`, and no measure or disclosure below counts them; summary.json (`population`) lists them (`benchmark/config/benchmark_2.0_population.yml`).

Values are percentages, and a non-passing test counts as 0 in every column. The headline is `leaderboard` mode, the aggregation of the leaderboard. `exact` mode is printed beside it (`docs/metrics.md`).

## Mode `leaderboard` (the headline: the leaderboard's aggregation; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R |
|---|---|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 21 | 85.7 | 42.9 | 74.9 | 78.1 | 83.6 |
| **mean** | TH | | **85.7** (1 of 8 projects) | **42.9** (1 of 8 projects) | **74.9** (1 of 8 projects) | **78.1** (1 of 8 projects) | **83.6** (1 of 8 projects) |

## Mode `exact` (each measure over the instances it is defined for; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R | KillComplete@1 (strict) | KillComplete@1 (recall ≥ 0.95) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 21 | 85.7 | 42.9 | 74.9 | 78.1 | 83.6 | 42.9 | 71.4 |
| **mean** | TH | | **85.7** (1 of 8 projects) | **42.9** (1 of 8 projects) | **74.9** (1 of 8 projects) | **78.1** (1 of 8 projects) | **83.6** (1 of 8 projects) | **42.9** (1 of 8 projects) | **71.4** (1 of 8 projects) |

## Disclosures

- python-docx/th: none

## Scoring rules

- python-docx: single_observation family, candidate timeout = drop, crash kill = false
