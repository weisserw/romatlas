# Handoff: round 3 disassembly

Input pass-002; output checkpoint pass-003 (`analysis/pass-003-verification.json`, byte_identical true). 131088 / 131088 bytes classified, 0 unknown, 685 regions.

Lead R2-L01 verified and applied with `analysis/tools/apply_round3.py`. Only labels changed; kind, bounds, provenance, comments and evidence are as in pass-002.

| Region id | Offset, length | CPU | Old label | New label |
|---|---|---|---|---|
| 64 | 4236, 1 | 0:$907C | UnusedReturn | LoneReturn |
| 170 | 12545, 3 | 0:$B0F1 | UnusedJumpShowClue | JumpToShowClue |
| 657 | 12883, 68 | 0:$B243 | TxtUnusedMustWager | TxtMustWagerFromBoard |
| 287 | 32811, 3 | 1:$801B | VecUnused | VecReturnOnly |
| 329 | 39822, 1 | 1:$9B7E | UnusedVectorTarget | ReturnOnly |

`label_diff.py` now prints only the 13 unlabeled padding rows: map and source labels agree. No classification lead remains open. Toolkit: no toolkit issues found.
Next: commentary re-prepare against pass-003 (`carry_review.py`), plus the $66 code-list note and optional `@ChooseAmount` wording from `round-2-redirect.md`.
