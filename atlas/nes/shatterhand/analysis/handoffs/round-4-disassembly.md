# Round 4 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint: pass-006 (maps/pass-006.json, byte_identical true, map.validate ok). It equals maps/current.json and analysis/state.json. Rebaseline commentary on it.

| compared with pass-005 | count |
|---|---|
| regions changed | 155 of 2239 |
| labels | 30 |
| comments | 149 |
| evidence texts | 1 (CHR bank $04) |
| bounds, kinds, provenance, views | 0 |

The 2118 labels are unique and none contains the address of its region. `SetPrgSlotA000` names the bank slot at $A000, not its own place.
Old names in evidence texts: the renaming rule was applied and found none.

## Check of commentary/tools/map-sync.json
- All 30 labels and 148 of the 149 comments were compared with code, tables or pictures. No entry was rejected. The remaining one ($08:889C) only repeats its parent's new name.
- Limit: the emulator runs behind statements about looks (introduction, entrances of bosses E and F, wiped credits, gravity at the top of a jump) were not repeated. The code does not contradict them.

Two comments are corrected; the source has the same mistakes:
| place | source says | shown |
|---|---|---|
| $08:88F6 CollideSlotWithHostileShots | robot, blade and punch stop hostile shots | the grenade blast does too: $0D:A52B tests all four weapon slots, and the blast's pictures $170, $172 and $174 have damage 1. With the suit only the punch is tested |
| $09:A109 AreaA_LockTop | area A leaves map row 4 empty | the shaft room in column 1 is in that row (room map and spawn map); only the columns to its right are empty |

Thirteen comments also got RAM addresses, for example ObjAngle ($0610), because the map has no RAM symbols. The source does not need this.

## For commentary
1. Correct the two texts above.
2. Delete the sentence about Projectile from the @objects header in commentary/tools/notes/files.txt and run `src.py build`; `mapdiff.py` should then show only $06:82E7.
3. In commentary/uncertainties.md, mark the 30 label differences as settled.

## Documents read as final
- investigation.md: note on how to read the log; later counts beside the pass-001 counts; the present name of ReplacementMetatiles; bank $04 marked as corrected; new round-4 section.
- gameplay.md: $05C3 is the robot's arrival timer, not a letter; the letters are in $05C4. Added how long power punches last and the second refill tile.
- progress.md: note that old sections keep their names and counts, current checkpoint, later opcode count, new round-4 section. "Coordinator status" is untouched.
- Boss D's return to TEST MODE was already right in all three (about 720 frames after the last hit). The round-1 disassembly handoff still calls it unknown; handoffs stay as history.

## Files
- analysis/tools/map_sync.json is what `build_map.py apply` reads; it does not depend on commentary/. Two runs gave the same map.
- analysis/disassembly/round-4-sync/: listing.py, xref.py, make_map_sync.py, docs.py, compare.py, compare.out, apply-twice.out and the pass-005 build_map.py.
- A first pass-006, made minutes earlier without the RAM addresses, was removed and made again under the same name.

## Open
Nothing in the map. Toolkit: no new issues.
