# Round 3 commentary handoff

Status: complete, with the final editorial review. Input checkpoint: pass-003. Classification, maps, state.json and ROM unchanged; no game run was made.

- Source: commentary/source, byte-identical on a fresh verify (commentary/verification.json). Reading copy: commentary/reading-after.asm. `commentary.py verify`, `read` and `audit` pass.
- Round 2 commentary: complete copy in analysis/round-2/commentary, compared by hash before the original was replaced.
- review.json: 4,257 regions with summary and source lines; editorial_audit is reviewed. Limits: commentary/editorial-audit.md.

## Leads
- r2-comment-corrections, r2-object-names (commentary half) and r3-side-patrol-cycle are applied and verified.
- Correction to r3-side-patrol-cycle and to the round 3 disassembly handoff: the side patrol guard is object type $25, not $26. ObjectTypeTable has SidePatrolGuardStates at $25 and SideSentryStates at $26. The labels are right.

## Comments checked
All 2,668 hand-written comments of the program banks were read beside their instructions; about 1,653 make a checkable claim. Corrected per bank 0-7: 8, 114, 10, 15, 34, 16, 22, 24, together 243. About 45 of them only describe an object better. Table: commentary/progress.md.

Examples:
- 4:9409 SideExplosionBurn: only a blast under water raises the alarm. The comment said the opposite.
- 7:E7CC OpenAllDoors opens the first door in the list of the room, not all event doors.
- 6:B19B RestoreCheckpoint moves Snake down when he was in the right half, not the left.
- 7:E6A8 AngleToVelocity: X and Y of the result were exchanged.
- 6:A30F PrintMessageText: one character every seven frames, not six.
- 1:AF90 actor scripts: bit 4 means walk, not stand still.

A random second reading of about 80 comments found one more mistake, now fixed. Isolated wrong details may remain.

## Names
Every region name in the source equals the label in maps/current.json. Better names are possible for these; nothing was changed:

| CPU | Label | What it does | Possible name |
|---|---|---|---|
| 1:8A67 | Divide24By16 | divides 16 bits by 8 bits | Divide16By8 |
| 4:887A | MapRoomsStart | highest room for which the map cell moves | MapCellRoomLimit |
| 4:8A49 | MapRoomsEnd | a door moves the map cell only into rooms above it | MapCellDoorLimit |
| 4:A476 | WeaponPageBox | four single tiles at the title line | WeaponPageLineEnds |
| 4:AF99 | DrawWeaponBox | the same, the drawing routine | DrawTitleLineEnds |
| 7:E7CC | OpenAllDoors | opens the first door of the room | OpenFirstDoor |

## Still open
See commentary/uncertainties.md. Mainly: what types $07, $14, $19 and $2C show, 18 code fragments without a found caller, sounds not listened to, 1,778 uniform records reviewed by format only.

The audit rejected constants with the words FACE and FADE in capitals. They are now FACING_ and _FADING_ (analysis/toolkit-issues.md, COMMENTARY-AUDIT-1).
