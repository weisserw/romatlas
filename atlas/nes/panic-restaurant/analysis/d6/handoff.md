## Round 6 disassembly — user-authorized exception

Pass-005 state, map and ROM hashes matched. Independent physical coverage and sorted region boundaries agreed on exactly [[97616,1],[103874,1],[111063,1],[130055,1]] in decimal [file offset including header, length], four bytes within the ten-byte limit.

| File | PRG | CPU | Prior unresolved lead |
|---|---:|---|---|
| $17D50 | 11 | $BD40 | r2-17d50-open |
| $195C2 | 12 | $B5B2 | r2-195c2-open |
| $1B1D7 | 13 | $B1C7 | r5-1b1d7-open |
| $1FC07 | 15 | $FBF7 | r2-1fc07-open |

Each $60 could be an RTS or spare byte. The user explicitly authorized generic Data with Manual provenance for these four bytes only. Meaning and code versus data remain unresolved. No structural proof, reachability claim, new research or lead resolution. See [prior assessment](../terminal.md).

Map coverage including exceptions

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence-backed structural count unchanged at 67,299 code and 194,857 non-code, excluding four exceptions

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

[Annotation](apply.py) added IDs 1288–1291 at zero confidence without labels or execution views. The first comparison overlooked the automatic next_id increment. [Resumed verification](finish.py) confirmed that increment and all prior records unchanged before export. [Validation](results.txt) passed. Saved state, current export and [byte-identical checkpoint](../pass-006-verification.json) share map SHA-256 e1c25f71fecd7587584b120bc0bf6b563b98dea2ba8df36ef53492bcc4de573e. No toolkit issues found ([report](../toolkit-issues.md)).

Each bank has zero unmapped bytes. Proven counts stay separate from Manual exceptions.
| Bank | Proven code | Proven non-code | Manual exception |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 3033 | 5159 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 3365 | 4827 | 0 |
| PRG 3 | 4375 | 3817 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 491 | 7701 | 0 |
| PRG 6 | 7462 | 730 | 0 |
| PRG 7 | 3822 | 4370 | 0 |
| PRG 8 | 4356 | 3836 | 0 |
| PRG 9 | 5971 | 2221 | 0 |
| PRG 10 | 5177 | 3015 | 0 |
| PRG 11 | 6091 | 2100 | 1 |
| PRG 12 | 3307 | 4884 | 1 |
| PRG 13 | 6757 | 1434 | 1 |
| PRG 14 | 6943 | 1249 | 0 |
| PRG 15 | 6149 | 2042 | 1 |
| CHR 0–15 each | 0 | 8192 | 0 |
