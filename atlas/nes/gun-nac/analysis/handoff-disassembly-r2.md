# Handoff: disassembly round 2

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Status: complete, not interrupted. Input pass-001 and lead L-006; output pass-002, byte-identical.
State to load: analysis/state.json. Previous state: analysis/pass-001-state.json.

## Result of the review
Of 451 proposed edits, 443 were accepted with extent and bank view as proposed, 7 fixed and 1 rejected.

| Edit | Decision | Reason |
|---|---|---|
| F:E000, E033, E053, E60C | fixed: both bank slots open | the reset path runs before the banks are set; E60C sets $8000 only |
| F:F009 | fixed: split at F:F01E (NmiExit) | bank 11 is replaced by the instruction at F:F01B |
| 3:BC45 | fixed: 9 + 8 bytes | EE59 reads nine colours; 3:BBAC reads the other eight as the hit flash |
| E:DA55 | fixed: 137 + 9 bytes | the last nine bytes are not part of a sprite list |
| F:E86B QueueVramBlock | rejected, stays 2/6 | used only by VRAM scripts of bank 6 |

How it was checked:
- Data: each of the 107 regions was read against every instruction that uses its address, with base and index range, and against the neighbouring regions.
- Code: views were compared with all traced contexts and, for banks E and F, with a separate propagation from the callers. The main loop, reset, NMI and far-call code was read by hand.
- After applying: no traced context conflicts with a view. One operand into $8000-$BFFF is unresolved (2:866D), where the bank really varies.

Other corrections:
- The proposal replaced evidence and reader lists with one generic sentence. Old evidence, labels and extents are now kept in `evidence`, readers in `comment`. Five former "readers" of 2:8000 and E:C000 were writes to mapper registers and were dropped.
- 112 labels were improved, mostly from address-based to the reviewed commentary names. The old name is in `evidence`.
- BossTileMasks (6:AABB) is now SurfacingBossPoseSpeeds: the values are animation speeds.
- Ids are kept for all regions that remain; 108 ids are gone and 57 are new.

## What changed, by physical range
The complete list with old regions is `disassembly-r2/changes.txt`. All other ranges are untouched.

Boundaries changed (first-last physical offset, decimal):

| Bank | Ranges |
|---|---|
| 0 | 16-68, 480-503, 2093-2110, 5342-5357, 5439-5446, 6119-6158, 7526-7533 |
| 2 | 16400-16813, 17208-17219, 21748-21811, 21822-21911, 21915-22020, 22026-22153, 22300-22386, 22474-24151 |
| 3 | 26235-26242, 26447-26458, 26741-26746, 27156-27165, 27375-27384, 31148-31210, 31758-31771, 31820-31845 |
| 4 | 33281-33288, 33772-33786 |
| 5 | 41227-41237, 41906-41915, 43126-43146, 43277-43300, 44786-44799, 47638-47672, 48685-48703, 48853-48922 |
| 6 | 50775-50794, 51915-51945, 54130-54322, 56543-56548 |
| 7 | 60527-60660, 60925-60931, 61540-61654 |
| 8, 9, A | 71409-73693, 81162-81651, 84649-85113, 86331-87145 |
| B | 90722-90791, 92669-92936, 92951-93075, 93713-93736, 93977-94122 |
| E | 114704-115413, 119247-119334, 119756-119779, 120038-120077, 121445-121590, 121872-122223 |
| F | 123113-123258, 123272-123650, 125956-125985, 126310-126324, 126869-127039 |

Same extent, but another bank view, label or evidence:

| Bank | Regions | Between offsets |
|---|---|---|
| 0 | 40 | 435-3566 |
| 2 | 67 | 17160-22243 |
| 3 | 1 | 25629-25716 |
| B | 37 | 90131-94123 |
| D | 1 | 112410 |
| E | 98 | 115414-121871 |
| F | 85 | 122896-127788 |

## For commentary
1. Carry text over by physical offset. Labels that were inside a region or written as `label-1` now start a region: HitboxPointersLo, HitboxPointersHi, MetaspriteAndHitboxData, NoteLengthTable, ClosingPairStage8Attributes. GroundTurretTiles starts one byte earlier.
2. New code regions need a heading: LoadStageRecord, InitLivesScoreAndWeapons, SetupStageMap, SetupStageObjects, MainLoopStageEngine, MainLoopObjects, StopSoundCallDriver, NmiSoundUpdate, NmiExit. They continue the routine before them.
3. Names that differ from the present commentary follow the pictures (type $78 octopus, $87 wooden figure): OctopusBoss*, OctopusTentacle*, WoodenFigure*. WallFlashColors is new.
4. Then apply L-007 (handoff-redirect-r1.md section 2).

## Open
- L-007 only. E:DADE (9 bytes) and the sprite lists at E:DABC and E:DACD have no known reader; their classification as data is not affected.
- Toolkit: no new issue (TK-001 and TK-002 stand).

## Files in analysis/disassembly-r2/
`build.py` makes `edits.json` from the proposal. `apply.py` applied it; do not run it again on the present state. `postcheck.py` compares the two states.
`review/` holds the reader listing and the check scripts; these were run from /tmp and are kept as a record.
