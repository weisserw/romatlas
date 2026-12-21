# Handoff: round 1 commentary

Status: complete for the current map. `commentary/source/` is authoritative; do not re-render it after hand edits. Addresses below are bank:CPU address.

## Classification and boundary points (map not changed)
1. 0:$A4F4-$A4F7 (`08 09 08 0A`) is a pose table inside a code region. It is read by the instruction before it, `lda AnimFourStepPoses,y`. Suggest Data.
2. 1:$FA7B (`$80`) is the end mark of the last `GlobeLines` row, not the first byte of `StripCenterOffsets` ($FA7C).
3. 0:$907D: only $907D-$9081 is uncalled. $9082 on is the tail of `ReadControllers`.
4. 0:$B0F1: only the first three bytes are unreferenced; $B0F4 is reached by a branch.
5. 0:$B932 is unreferenced as an entry; $B935 is used.
6. 1:$8BA6: the last title tile block runs 32 bytes into `GlobeLineTiles`, and the cursor block takes three tiles of `BoardSurfaceTiles`. The overlap is in the tile lists; the boundaries look right.

## Phase-1 labels to update in the map
See "Main interpretations changed" in `commentary/progress.md`. The most misleading ones are the swapped tile list loaders (bank 1 entries $8003 and $8006).

## Questions for redirect, with bounded checks
1. Does `CheckResponse` ever run past `@TryShared` (0:$C453-$C4B5)? Statically no. Check: a RAM-patched clue with one of the 39 affected responses, breakpoint on the branch. Also see whether the first alternative alone is accepted.
2. Do the `cmp $7E` / `cmp $3E` compares (near 0:$93E9 and 0:$9C53) shift category titles with a line break by one column? Check: one board frame with such a category.
3. Does `SetupWagerEntry` produce an irregular computer wager when a score digit is odd? Check: patch a score such as $1100 and read `ComputerWagerText`.
4. Which glyphs do ticker bytes `$B6` and `$B7` show? Check: one title frame.
5. What do `DrawPodiumEdgeTiles` and the `CharacterChanged` flag do on screen? Check: one setup frame and one changed character.
6. Is `TxtUnusedMustWager` (0:$B243-$B286) really unused? No static reference was found.

## Tools
`analysis/tools/commentary/`: `render.py`, `formats.py`, `soundfmt.py`, the notes, `review.py` (fills review.json), `check_sets.py` (prints counts only).
