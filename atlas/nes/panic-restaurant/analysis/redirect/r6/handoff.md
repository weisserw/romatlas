# R6 redirect closure

[Pass-006](../../pass-006-verification.json) follows [D6](../../d6/handoff.md) and [C6](../../c6/handoff.md). Internal state, current map and pass-006 map matched byte for byte with SHA-256 `e1c25f71fecd7587584b120bc0bf6b563b98dea2ba8df36ef53492bcc4de573e`. Sorting internal regions by physical offset and checking each start against the running end covered [0, 262160) exactly. The unmapped complement is empty in every bank.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 67,299 code and 194,857 non-code bytes. D6 recorded the remaining four as user-authorized Manual Data at zero confidence. Each $60 could still be an RTS or a spare byte. Meaning, structural role and execution remain unresolved. The [R5 review](../r5/handoff.md), [bank and neighbor ledger](../r5/audit.txt) and [coordinator assessment](../../terminal.md) still apply because only the recording decision changed.

| Header-inclusive file offset | PRG and CPU | Manual ID | Blocked lead | Remaining ambiguity |
|---|---|---|---|---|
| $17D50 | 11 $BD40 | 1288 | r2-17d50-open | The shifted subtraction matches only the exit byte. |
| $195C2 | 12 $B5B2 | 1289 | r2-195c2-open | The sound tail jump needs no local return but could leave one behind. |
| $1B1D7 | 13 $B1C7 | 1290 | r5-1b1d7-open | The palette starts one byte later and the stack contract bypasses this byte. |
| $1FC07 | 15 $FBF7 | 1291 | r2-1fc07-open | The shifted branch conflicts with its neighbor but an isolated return still fits. |

[Lead history](../../leads.json) preserved. R6 added and updated no IDs, found zero ready leads and proposed or accepted zero bytes. No research resumed and no map edits made. Final editorial acceptance and audit remain with the coordinator.
