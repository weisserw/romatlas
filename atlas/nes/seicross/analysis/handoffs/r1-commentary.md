# Round 1 commentary handoff

Status: complete for current-source readability. Final audit not run (reserved).

- Scope: whole ROM, baseline pass-001 (map unchanged). 4,909 instructions, 155 routines, 455 local labels; all data tables. 257/257 review entries reviewed, editorial_audit pending.
- Remaining gaps: none by range. Course maps, metatiles, spawns, metasprites and songs were reviewed by format and rendering, not entry by entry. $FD0F-$FFF9 and CHR remain binary includes.
- Verification: byte_identical true (commentary/verification.json, fresh after the last edit). reading-after.asm refreshed. Input hash unchanged. No address-like names by the toolkit's own check.
- No emulator was started; behavior claims are static.

## Readability assessment
- Routines state purpose plus the key mechanism, e.g. AimEnemyShot (octant + slope pattern), UpdateSharedFrame (sprite 0 split), BuildTileColumn (transparent tiles over the ground grid), UpdateMusic (event format).
- Operands are symbolic: `cmp #FINISH_CELL_AUTOPILOT`, `sta ObjPatternPtr,x`, `lda #OBJ_HOPPING_IMP`.
- Some literal animation masks, small pixel offsets and frame-interval masks stay numeric.
- Object names describe artwork (e.g. OBJ_BUSH_MONSTER); original names are unknown.

## Corrections to earlier notes (no boundary changes)
- $D0A6 and $D3A2 are 16 half-height bottom strips (32 tiles, 2 attributes each), not 8 full "horizon" metatiles. $868F is the gate wall.
- $E7DE holds full box width/height from the lower-left origin, not half sizes.
- $9FC5 popup codes and $0217 have type-dependent meanings; see symbols in source.
- Types $59-$5F are invisible item spots.

## Questions for redirect
1. After 8 cleared stages, does $B1 drop to 2-3 and $AE become $AD? (RunObjects, $96BD; poke $0503 = 8.)
2. Does a rival act on object 0's avoidance bit? ($9F15 returns X = 0; used at $9CBB.)
3. Do the jet sprites at $F0BB/$F0C7 visibly include the $F0D3 shot sprite?
4. Can a rival inherit state $04 left at $AD5F or $AD9B?
5. Any reader for $9FC3-$9FC4, $0616 or $52?
6. Map labels in maps/current.json are still first-pass; carry the new names over by physical range if wanted. No classification error found.

Details: commentary/uncertainties.md, commentary/progress.md.

## Tools (from any directory; WS = workspace path)
- python3 -B /root/romatlas/scripts/commentary.py verify WS
- python3 -B /root/romatlas/scripts/commentary.py read WS
- python3 -B /root/romatlas/scripts/commentary.py audit WS   (final acceptance only; first set editorial_audit in review.json)
- python3 commentary/authoring/build_source.py rebuilds source/game.asm and review entries from the notes in that directory. It overwrites direct edits to either file.

Incident: an unexpanded glob in mkdir briefly created a stray directory named `b875*` beside this workspace. It held only this worker's files; they were moved here and the empty directories removed. No other job was touched.
