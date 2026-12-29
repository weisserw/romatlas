# Commentary progress

Baseline: pass-002. Status: complete, final editorial audit accepted (`editorial-audit.md`).

## Round 1 (baseline pass-001)
- Every code region was read instruction by instruction; all names, comments and 241 units date from this pass.
- Poses and tiles were identified from rendered images, music by decoding the streams (not by ear), and course
  objects by decoding type and position pairs.
- The original records, including the corrections to pass-1 interpretations, are in `analysis/round-1/commentary/`.

## Round 2 (baseline pass-002)
- The previous commentary was copied to `analysis/round-1/commentary/` and compared before a new baseline was prepared.
  The only structural change is $92C5, now a one-byte Code region.
- Carried by physical range: 741 review entries and their 241 units. Hand-written source was copied from the preserved
  tree; `mapping.json`, `image.nes` and `layout.cfg` are the new baseline's files.
- Lead L2 applied: slot timing (`HandleEmptySlot`), `ShowRecordsNext`, `UnreferencedReturn` ($92C5), and the uncertainty notes.
- Editorial fixes: see `editorial-audit.md`. One label was renamed: `TextMountainNames` is now `TextMountainSnowyHill`.
- Inventory: 742 entries and 242 units reviewed. Remaining ranges: none.
- `source/game.asm` and its modules are the master copy. Edit them by hand; never regenerate over them.
