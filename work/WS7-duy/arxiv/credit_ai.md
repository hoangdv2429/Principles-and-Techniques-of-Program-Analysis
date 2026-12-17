## Author Contributions (CRediT) and AI Usage Disclosure

Contributions follow CRediT based on self-declared roles from all seven team members audited against repository artifacts. Members who only reviewed AI-proposed labels do not claim *Formal analysis* for labeling.

| CRediT Role | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | x | | x | | | | |
| Methodology | x | | x | x | x | | x |
| Software | x | x | | | x | x | x |
| Validation | x | x | x | x | x | x | x |
| Formal analysis | x | x | x | | no | x (BG-10) | x |
| Investigation | x | | x | | x | x | x |
| Resources | x | | | | | x | |
| Data curation | x | x | x | x | x | x | x |
| Writing – original draft | x | x | x | x | x | x | x |
| Writing – review & editing | x | x | x | x | | x | x |
| Visualization | x (M2) | | x | | x | x | |
| Supervision | x | | | | | | |
| Project administration | x | x | no | | x (BG-10) | | |

**AI Usage Disclosure.** We separate *experimental subjects*—the LLM inside the generative BA tool (`gpt-6.1-sol`, `medium`) and the coding agent (`Codex CLI 0.161.0`, `gpt-6.1-sol`, `high`) executed under frozen protocols—from *research assistants* (Claude / Claude Code; one member also used Codex and ChatGPT) used to draft offline scripts, parse logs, propose initial qualitative labels, and draft text. On the primary host, Claude Code packaged run batches, executed mutation scoring across all experiments and BG-09, and ran one read-only Codex audit session (Dec 14; not an experiment). Every reported number is reproduced offline by committed scripts (`make_tables.sh`) without calling any LLM. All AI-proposed labels (73 failure causes, 415 UT cases—24 reviewed individually and 391 in groups—M2 checks, interview codes, 21 BG-09 repair diffs) were reviewed by human authors; the 51-case inter-rater recoding ($\kappa$) was performed entirely manually and blinded without AI. Each author verified scripts and outputs and takes full responsibility for their sections.
