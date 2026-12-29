# Handoff: disassembly, round 3

ROM classification: 100.00% (163856 / 163856 bytes classified; 0 bytes unknown).
3 of these bytes are fallback and not proven.

| Basis | Bytes |
|---|---|
| Classified on evidence | 163853 |
| Data by user-authorized fallback | 3 |
| Unknown | 0 |

- Checkpoint: **pass-004**, byte-identical. It replaces pass-003.
- Map sha256: 0fc295f47a1cc269f5f1a705292e598357a2b13a702b87bf992bac56d4706ecc (state.json, maps/current.json, maps/pass-004.json).

## Changed regions
| Region id | Byte | File range [offset,length] | Value |
|---|---|---|---|
| 1576 | 5:A931 | [92481,1] | $CA |
| 1866 | 6:A931 | [108865,1] | $CA |
| 2229 | 7:F0BD | [127181,1] | $60 |

Each changed from Unknown/Static to Data/Manual. Confidence stays 0; the API accepts that for Data. The evidence text starts with the fallback statement and keeps the old text. There are no labels or views, and the ids and boundaries are the same.

The user authorized this exception to structural proof for these three bytes only. Leftover code (a DEX, an RTS) is still the more likely reading. The rejection review in handoff-redirect-r2.md stands. A caller, a reader or build information would reopen the question.

## Verification
- Unknown complement before the edit: exactly these three bytes, no gaps or overlaps.
- Compared with pass-003: three regions differ, in kind, provenance and evidence only.
- `map validate` on the map and the store: ok. Checkpoint: byte_identical true (analysis/pass-004-verification.json).
- input/game.nes: sha256 unchanged.
- Script and diff: analysis/disassembly/r3/.

## For commentary
1. Move the baseline and manifest from pass-003 to pass-004.
2. Three source comments start with "Unknown byte": in bank5_duplicate.asm, bank6_sound_menu.asm and bank7_fixed.asm. Say instead that the byte is kept as data by authorized fallback, that its meaning is unknown, and that it may be leftover code. The bytes are already written as data, so the form can stay. The notes in commentary/tools/notes/bank6.txt and bank7b.txt carry the same text.
3. Update the review entries of the three regions, uncertainties.md, editorial-audit.md and commentary/progress.md. Keep the fallback visible in every final document.
4. Refresh the reading copy, then run verify and audit again.
