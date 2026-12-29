# Round 4 disassembly handoff

Status: complete. Input: pass-003. Checkpoint: pass-004, byte_identical true.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Only six labels changed. All 4,257 regions keep id, bounds, kind, provenance, evidence and views of pass-003. commentary/ was not touched and no gameplay was run.

| CPU | Physical | Old | New | Proposal |
|---|---|---|---|---|
| 1:8A67 | 19063..19107 | Divide24By16 | Divide16By8 | as proposed |
| 4:887A | 67722..67733 | MapRoomsStart | MapCellRoomLimit | as proposed |
| 4:8A49 | 68185..68196 | MapRoomsEnd | MapCellDoorsAboveRoom | instead of MapCellDoorLimit |
| 4:A476 | 74886..74892 | WeaponPageBox | WeaponPageLettersAndLineEnds | instead of WeaponPageLineEnds |
| 4:AF99 | 77737..77811 | DrawWeaponBox | DrawWeaponLettersAndLineEnds | instead of DrawTitleLineEnds |
| 7:E7CC | 124892..124908 | OpenAllDoors | OpenFirstDoor | as proposed |

- MapCellDoorsAboveRoom: this table is a lower bound (4:$8A08, skipped when table >= room), while MapCellRoomLimit is an upper bound. "Limit" in both would hide that.
- Letters and line ends: the four tiles are B ($22 at $2464), A ($21 at $24C4) and the two line ends ($17 at $24C1, $18 at $24DE). MenuPageStart sets chrBank1 to 0, where $21 and $22 are these letters. They mark the buttons: B strikes with the fist or knife, A fires.

## For the commentary worker (lead r4-label-names)
- Take the six names into the overlay, also in comments and in the inner label Divide24By16_rts, which RevealHiddenTrap uses too.
- 4:$A476 and 4:$AF99: the comments speak of four tiles that complete the line, or stand at and below the headings. Say letters B and A plus the two line ends.

## Object type $25 / $26
The side patrol guard is type $25, the side sentry $26. No map evidence or comment says otherwise; it uses decimal B37 and B38. A correction is appended to lead r3-side-patrol-cycle and to investigation.md. The round 3 disassembly handoff keeps its wrong $26 as a historical record.

Records: analysis/disassembly-r4/apply.py, label-changes.json. Toolkit issues: no new one; NES-MAP-1 workaround used again (analysis/toolkit-issues.md).
