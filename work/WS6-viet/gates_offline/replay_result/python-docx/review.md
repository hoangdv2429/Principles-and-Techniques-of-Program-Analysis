# Offline sample: python-docx/features/cmt-mutations.feature:42

G2 source: BG09-python-docx-b02-gates-initial-g2-20261210; G4 source: BG09-python-docx-b02-gates-initial-g4-20261210.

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
- Framework: behave
- Test SHA-256: c29e9d6f6861cb59bfcf6604a842cbe6a30611e1280b4b429ccd7e2d695ef42d
- Declared project revision: BG09-archive:python-docx:469d755324467a79757ea9c46fdf9c5073ab712127e290fa74055ba263ebce4e
- Planned sample IDs: ["6b1c7e0587482e65", "c4436f16a0f09ccd", "3b0edc2acfad0017", "28cfc12ae02fbdaa", "82fcb5b47a4cd5d7", "2846dc55da96bae1", "9e098a1a66e7ab12", "84e9120a85795b43", "1ec838c6fbc06249", "cfc1023db5589aa5"]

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
- Framework: behave
- Test SHA-256: c29e9d6f6861cb59bfcf6604a842cbe6a30611e1280b4b429ccd7e2d695ef42d
- Declared project revision: BG09-archive:python-docx:469d755324467a79757ea9c46fdf9c5073ab712127e290fa74055ba263ebce4e
- Planned sample IDs: ["6b1c7e0587482e65", "c4436f16a0f09ccd", "3b0edc2acfad0017", "28cfc12ae02fbdaa", "82fcb5b47a4cd5d7", "2846dc55da96bae1", "9e098a1a66e7ab12", "84e9120a85795b43", "1ec838c6fbc06249", "cfc1023db5589aa5"]

## Static findings

| File | Rule | Detail |
|---|---|---|

## Sample outcomes

| Mutant | Outcome |
|---|---|
| 6b1c7e0587482e65 | killed |
| c4436f16a0f09ccd | killed |
| 3b0edc2acfad0017 | survived |
| 28cfc12ae02fbdaa | killed |
| 82fcb5b47a4cd5d7 | survived |
| 2846dc55da96bae1 | killed |
| 9e098a1a66e7ab12 | killed |
| 84e9120a85795b43 | killed |
| 1ec838c6fbc06249 | survived |
| cfc1023db5589aa5 | killed |

Unknown outcomes are not kills. No benchmark KillComplete or independent oracle validity is inferred from a project-local pool.
