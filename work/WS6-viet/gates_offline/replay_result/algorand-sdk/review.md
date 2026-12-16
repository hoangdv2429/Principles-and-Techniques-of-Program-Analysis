# Offline sample: algorand-sdk/features/unit/v2algodclient_paths.feature:120

G2 source: BG09-algorand-sdk-b04-gates-initial-g2-20261212; G4 source: BG09-algorand-sdk-b04-gates-after-g2-g4-20261213.

Only archived evidence; no execution.

## Static-only on initial candidate

# Verification review

Prototype; warnings are not proof of correctness.

- Test files inspected: 1
- G1: not evaluated (UT specification review is separate).
- G2 static findings: 0; status: no_warning (threshold 1)
- G2 baseline execution: not_run
- G3: manual oracle review required; no automatic semantic verdict.
- G4 sample mutation: not_run
- Requested k: 10; evaluated sample: 0; warning if surviving fraction > 0
- Evidence: static-only
- Framework: cucumber
- Test SHA-256: 0864b19be60e25d5e738b1dac02a52c17b9145ea12da695a8106f56ab8d63e73
- Declared project revision: BG09-archive:algorand-sdk:469d755324467a79757ea9c46fdf9c5073ab712127e290fa74055ba263ebce4e
- Planned sample IDs: ["a983923e899685cb", "7fcb65618485093b", "2a8b8ef1303bb203", "572b30ffcd542045", "d0e4e51526d7cc05", "412b406ee6bdebf4", "4890ea1c565bad8b", "de5bf54e3f394f8b", "f037667c49ca6013", "057f2ded21f04dd1"]

## Static findings

| File | Rule | Detail |
|---|---|---|

## Sample outcomes

| Mutant | Outcome |
|---|---|

Unknown outcomes are not kills. No benchmark KillComplete or independent oracle validity is inferred from a project-local pool.

## Receipt import on pre-G4 candidate

# Verification review

Prototype; warnings are not proof of correctness.

- Test files inspected: 1
- G1: not evaluated (UT specification review is separate).
- G2 static findings: 0; status: no_warning (threshold 1)
- G2 baseline execution: pass
- G3: manual oracle review required; no automatic semantic verdict.
- G4 sample mutation: warning
- Requested k: 10; evaluated sample: 10; warning if surviving fraction > 0
- Evidence: imported operator receipt (not independently authenticated)
- Framework: cucumber
- Test SHA-256: 0864b19be60e25d5e738b1dac02a52c17b9145ea12da695a8106f56ab8d63e73
- Declared project revision: BG09-archive:algorand-sdk:469d755324467a79757ea9c46fdf9c5073ab712127e290fa74055ba263ebce4e
- Planned sample IDs: ["a983923e899685cb", "7fcb65618485093b", "2a8b8ef1303bb203", "572b30ffcd542045", "d0e4e51526d7cc05", "412b406ee6bdebf4", "4890ea1c565bad8b", "de5bf54e3f394f8b", "f037667c49ca6013", "057f2ded21f04dd1"]

## Static findings

| File | Rule | Detail |
|---|---|---|

## Sample outcomes

| Mutant | Outcome |
|---|---|
| a983923e899685cb | killed |
| 7fcb65618485093b | killed |
| 2a8b8ef1303bb203 | killed |
| 572b30ffcd542045 | killed |
| d0e4e51526d7cc05 | killed |
| 412b406ee6bdebf4 | killed |
| 4890ea1c565bad8b | killed |
| de5bf54e3f394f8b | survived |
| f037667c49ca6013 | killed |
| 057f2ded21f04dd1 | killed |

Unknown outcomes are not kills. No benchmark KillComplete or independent oracle validity is inferred from a project-local pool.
