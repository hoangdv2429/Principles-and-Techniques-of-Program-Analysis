## Author Contributions (CRediT) and AI Usage Disclosure

### Author Contributions

Contributions follow the CRediT taxonomy based on self-declared roles verified against repository artifacts. Members who only reviewed AI-proposed labels do not claim *Formal analysis* for those labeling tasks. *(Note: Đỗ Việt Hoàng's column is left blank pending his self-declaration before final submission.)*

*Table 9. CRediT contribution matrix across team members (draft as of 2026-12-15; `x` = claimed role, `no` = explicitly declined per labeling rule).*

| CRediT Role | Hoàng | Duy | Hiền | Thuỳ Anh | Hào | Lưu | Việt |
|---|---|---|---|---|---|---|---|
| Conceptualization | | | x | | | | |
| Methodology | | | x | x | x | | x |
| Software | | x | | | x | x | x |
| Validation | | x | x | x | x | x | x |
| Formal analysis | | x | x | | no | x (pending BG-10) | x |
| Investigation | | | x | | x | x | x |
| Resources | | | | | | x | |
| Data curation | | x | x | x | x | x | x |
| Writing – original draft | | x | x | x | x | x | x |
| Writing – review & editing | | x | x | x | | x | x |
| Visualization | | | x | | x | x | |
| Supervision | | | | | | | |
| Project administration | | x | no | | x (BG-10) | | |

### AI Usage Disclosure

We strictly distinguish between **experimental models** and **research-assistance tools**:

1. **Experimental subjects:** The LLM inside the generative BA tool (`gpt-6.1-sol`, `medium` reasoning) and the coding agent (`Codex CLI 0.161.0`, `gpt-6.1-sol`, `high` reasoning) were executed under frozen protocols to produce benchmark artifacts and are the subjects of study, not writing assistants.
2. **Research and writing assistants:** Team members used AI coding and writing assistants (primarily Claude / Claude Code by Anthropic; one member additionally used Codex and ChatGPT) to write offline analysis scripts, parse logs, propose initial qualitative labels, generate figures, and draft text sections.

Integrity safeguards applied throughout the study:
- Every reported metric is backed by a committed offline script (`make_tables.sh`) that reproduces the exact figures from raw benchmark artifacts without invoking any LLM.
- All AI-proposed qualitative labels (73 failure-stage classifications, 415 UT specification codes, fault-copy checks, interview thematic codes) were reviewed and finalized by human authors; the 51-case recoding used to compute inter-rater agreement ($\kappa$) was performed entirely manually without AI assistance and blinded to the primary coder's labels.
- Each author verified their scripts, checked all numbers against raw artifacts, reviewed and edited their text, and takes full responsibility for their attributed sections.
