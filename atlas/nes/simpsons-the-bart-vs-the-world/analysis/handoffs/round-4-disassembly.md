# Round 4 disassembly handoff

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Checkpoint `pass-007`, verified byte identical. Input was pass-006. Only region boundaries, labels and evidence texts changed.
Machine-readable list: `analysis/round-4-changes.json`. Checks: `python3 -B analysis/tools/r4_apply.py` (without `--write` it changes nothing).

## Applied
| Lead | Before | After |
|---|---|---|
| L019 | 10:9932 (19)<br>10:9945 (2) | 10:9932 (2) Bg8_PatchTable_9932<br>10:9934 (19) Bg8_Patch_9934 |
| L019 | 10:9996 (2)<br>10:9998 (1)<br>10:9999 (15) | 10:9996 (4) Bg8_PatchTable_9996<br>10:999A (7) Bg8_Patch_999A, open door<br>10:99A1 (7) Bg8_Patch_99A1, closed door |
| L019 | 16:993C (18) | 16:993C (9) AnimScript_993C, script 31<br>16:9945 (9) AnimScriptTail_9945, tail of scripts 21 to 26 |
| L019 | 16:9955 (16) | 16:9955 (7) AnimScript_9955, scripts 84 and 85<br>16:995C (9) AnimScriptTail_995C, tail of scripts 27 to 31 |
| L020 | RoomNN_ColumnMetatiles ends with the length word of the screen map | RoomNN_ScreenMap starts two bytes earlier, with that word. Rooms 0 to 9 and 11 to 22; labels unchanged |

In rooms 1, 14, 15 and 16 the second part of the column table was shortened (`RoomNN_ColumnMetatiles_19A000`, `_1BA000`, `_0FA000`, `_0DA000`).

## Compared with pass-006
- Kind, provenance and confidence are the same for all 393,232 bytes.
- 8,072 regions became 8,074. 8,021 are identical; every other one is in the change list.

## For commentary
- Each screen map now reads: length word (width * height + 4, counts itself), width, height, screen numbers.
- LoadRoom does not read that word. It steps over it with ADC #$02 at 1E:C0D1, then reads width and height.
- SpotPatchTable, DoorPatchTable, DoorPatchHigh and DoorPatches no longer match the regions. Both door addresses can now be written as words, and each patch can have its own name.
- The two shared script tails can have their own names.
- L021 is still open; its text corrections were not touched here. Its item 5 now needs only new text, because the boundary is corrected.

## Rejected or doubtful
- Nothing was rejected.
- Room 10 has no map: its pointer leads into other data. It was left alone.
- The evidence text of the four second parts still mentions a length word that is only in the first part.
- Toolkit: no new issues; see analysis/toolkit-issues.md.
