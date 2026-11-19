# Req2Test-Bench report: run `E1-A-python-docx-c04`

Benchmark version: 1.1.

**SUBSET run: not every instance of the split was evaluated, so its values are not comparable to the leaderboard.** Selection: the instances listed in /home/linux_system/r2t-work/E1/eval-A-python-docx-c04.ids from the eval split (python-docx 21 of 237).

**Benchmark 1.1 population.** 0 instance(s) of this run are outside it: they were scored into `instances.jsonl`, and no measure or disclosure below counts them; summary.json (`population`) lists them (`benchmark/config/benchmark_2.0_population.yml`).

Values are percentages, and a non-passing test counts as 0 in every column. The headline is `leaderboard` mode, the aggregation of the leaderboard. `exact` mode is printed beside it (`docs/metrics.md`).

## Mode `leaderboard` (the headline: the leaderboard's aggregation; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R |
|---|---|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 21 | 90.5 | 61.9 | 84.1 | 82.8 | 85.2 |
| **mean** | TH | | **90.5** (1 of 8 projects) | **61.9** (1 of 8 projects) | **84.1** (1 of 8 projects) | **82.8** (1 of 8 projects) | **85.2** (1 of 8 projects) |

## Mode `exact` (each measure over the instances it is defined for; `docs/metrics.md`)

| Project | View | N | Pass@1 | KillComplete@1 | API F1 | Coverage J | Mutation R | KillComplete@1 (strict) | KillComplete@1 (recall ≥ 0.95) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| python-docx | TH | 21 | 90.5 | 61.9 | 84.1 | 82.8 | 85.2 | 61.9 | 81.0 |
| **mean** | TH | | **90.5** (1 of 8 projects) | **61.9** (1 of 8 projects) | **84.1** (1 of 8 projects) | **82.8** (1 of 8 projects) | **85.2** (1 of 8 projects) | **61.9** (1 of 8 projects) | **81.0** (1 of 8 projects) |

## Disclosures

- python-docx/th: none

## Scoring rules

- python-docx: single_observation family, candidate timeout = drop, crash kill = false
