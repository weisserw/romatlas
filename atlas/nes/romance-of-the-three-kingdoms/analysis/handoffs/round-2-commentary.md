# Handoff: round 2 commentary and final editorial acceptance

- **Checkpoint:** `pass-002`, unchanged. All 262,160 bytes are classified.
- **Result:** strict audit and fresh verify passed. 2,822 regions, 800 units, byte-identical. Records: [audit](../../commentary/audit.json), [editorial review](../../commentary/editorial-audit.md), [current-audit.json](../current-audit.json).
- **Archive:** a read-only call to `recipe()` and `render()` reproduces every source file, with no naming problem. The archive command was not run.
- **Preserved:** the round 1 commentary is in `analysis/round-1/commentary/`, with checksums in `analysis/round-1/commentary.sha256`.

## Changed

- The whole redirect table, and the note on 0x3C254.
- About 1,150 branch labels, the record sizes and other constants.
- 24 procedure headers, 12 argument notes and 16 native descriptions.

## Remaining

- Some branch labels only name a shared exit or the first call after them.
- 21 word constants and 6 long constants stay plain. They are factors in formulas.
- The reading compared headers with the decompiled statements. Only a small part was checked again at operation level.
- Open meanings and oddities are in [uncertainties.md](../../commentary/uncertainties.md).

`current-audit.json` follows the form used for bandit-kings-of-ancient-china, because genghis-khan has no such file.

Do not run `analysis/r1src.py`, `r1map.py commit`, `r2apply.py` or the edit scripts in `analysis/r2notes/`. They would undo or repeat edits.
