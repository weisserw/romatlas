# Handoff: round 2 disassembly

- **Checkpoint:** `pass-002` (`maps/pass-002.json`, `generated/pass-002`, [verification](../pass-002-verification.json)), byte-identical. Input was `pass-001-final`.
- **Classification:** 262160 of 262160 bytes; 0 unknown.
- **0x3C254:** accepted as Code, Static, confidence 0.75, no reachability claim. [Review](../evidence/r2-byte-review.md).
- **Sample review:** no kind or boundary changed. [Table](../investigation.md#round-2-sample-review).

## Changed map regions

| physical range | change |
|---|---|
| 246356..246357 (0x3C254, 1 byte) | was a gap; now Code `UnreferencedReturn`, one execution view at $C244 |
| 261694..261706 (0x3FE3E, four regions of 3 bytes) | label only: `CompositePortraitTiles_Eyes`, `_Nose`, `_MouthUpper`, `_MouthLower` |
| 1,162 other regions | label only, set to the name already used in `commentary/source/game.asm` |

No other region changed in offset, length, kind, provenance, views, comment or evidence, so all other commentary can be carried forward by physical range. The label changes are listed in [r2-renames.json](../evidence/r2-renames.json).

## For commentary

1. Replace `UnexplainedByte` with `UnreferencedReturn: rts`. Describe it as a second return that nothing is known to reach; the choice between an empty routine and a doubled return is open. Remove its entry from `uncertainties.md`, or reword it to that open question.
2. Rename the four `CompositePortraitTiles_*` labels as above. Their tile numbers confirm the names: $7C-$7E are part B, $7F-$81 part C, $82-$87 part D.
3. Apply the remaining corrections of [round-1-redirect.md](round-1-redirect.md). They concern RAM names, local labels and prose, so the map does not contain them.
4. Then the final editorial audit.

Evidence texts in the map predate the renaming, but none of them mentions a changed label. `r2apply.py` made the edit and refuses to run twice. Do not run `r1map.py commit`; it would discard these edits.

**Leads:** R1-L1 and R1-L7 are verified. None is open for disassembly. **Toolkit:** no new issues; TK-1 to TK-3 stand.
