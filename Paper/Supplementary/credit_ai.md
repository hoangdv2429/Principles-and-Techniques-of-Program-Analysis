## Author Contributions (CRediT) and AI Usage Disclosure

Contributions follow CRediT based on self-declared roles from all seven team members audited against repository artifacts. Members who only reviewed AI-proposed labels do not claim *Formal analysis* for labeling.

| CRediT Role | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | no | x (dept. eval.) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (slides) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x | no | | x (dept. eval.) | | |

**Handover of December 20.** By the lead's decision, the remaining work of Lưu and Hiền moved to Hoàng and the primary host before the third submission. The commit history from December 20 shows that Hoàng completed the rebuilt report PDF and Word file on the primary host (AI-run), building on the framework and earlier builds by Lưu; Hoàng (primary host) reorganized the research blueprint into the instructor's seven items and Hiền condensed it on December 20–21; Hoàng (primary host) updated the review-response table, with one line edited by Hiền; and Hoàng (primary host) made the pending fixes in Hiền's files, with one file of the English draft edited by Lưu. The table keeps each member's self-declared roles.

**AI Usage Disclosure.** We separate *experimental subjects*—the generative BA tool LLM (`gpt-6.1-sol`, `medium`) and coding agent (`Codex CLI 0.161.0`, `gpt-6.1-sol`, `high`) under frozen protocols—from *research assistants* (Claude / Claude Code; one member also used Codex and ChatGPT) used to draft offline scripts, parse logs, propose initial labels, and draft prose. On the primary host, Claude Code packaged batches, executed mutation scoring across all experiments and the confirmatory run, and ran one read-only Codex audit (Dec 14; not an experiment). Every experimental statistic is regenerated offline by committed scripts in the replication package without calling an LLM; interview estimates and the four Likert scores (an initial opinion from a single rater who also develops the tool) are transcribed verbatim from the interview record and evaluation form. All AI-proposed labels (73 failure causes, 415 UT cases—24 individually, 391 in groups—M2 checks, interview codes, 21 confirmatory-run diffs) were human-reviewed; the 51-case recoding ($\kappa$) was manual and blinded without AI. Each author verified scripts and outputs and takes full responsibility for their sections.
