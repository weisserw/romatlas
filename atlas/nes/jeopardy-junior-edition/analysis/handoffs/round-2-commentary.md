# Handoff: round 2 commentary

Status: complete for map pass-002 (685 regions, 750 units). `verify` byte-identical, `audit` passed, `reading-after.asm` refreshed, archive recipe check `recipe ok` / `render equal True`. ROM, maps, state and toolkit unchanged. Round 1 commentary kept in `analysis/round-1/commentary/`.

## Done
- All corrections from `round-1-redirect.md` and `round-2-disassembly.md` applied, including padding wording, removal of the phase 1 map notes, and the `CheckResponse` letter-or-digit rule.
- Renamed in the source (the map keeps the old names): `UnusedReturn` -> `LoneReturn`, `UnusedJumpShowClue` -> `JumpToShowClue`, `TxtUnusedMustWager` -> `TxtMustWagerFromBoard`, `VecUnused` -> `VecReturnOnly`, `UnusedVectorTarget` -> `ReturnOnly`. These are the only region labels that differ from the map.
- The count byte of each picture block is now `CharacterNBaseCount`, as in the map.
- Screen text: `.incbin` slices of the image with the wording in comments, instead of string literals; macro and character map removed.
- A full reread found eight wrong statements (list in `commentary/editorial-audit.md`); the worst was the computer's typing pace, which was given the wrong way round.
- Bank 2 and 3 loaders: byte-identical copies of bank 1's apart from addresses (`analysis/tools/commentary/compare_loaders.py`).

## Questions for redirect
1. Map labels: take over the five source names above? They are renames only (no boundary or kind change); `label_diff.py` prints the list.
2. Archive policy: about 950 rows of plain numeric `.byte`/`.word` data (tile maps, palettes, pose records, prefix tables, effect steps) pass `recipe()` only through its numeric character references, which are documented as a formatting aid. If that path should not carry ROM-derived values, these rows would also have to become `.incbin` slices, which would hide structured tables (pose records, palettes) from the reader. A decision is needed before archiving.
3. `BoardFrame`: a computer contestant goes one amount down only if its random row value is 0 (one time in four). A bounded check: patch `RandomB` to 0 and 1 before a computer turn and see which amount it takes.

## Not closely read
Picture data, question streams and the values inside byte tables (layout and consumers checked). Music streams were not compared with the sound.
