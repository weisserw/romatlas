# Commentary uncertainties

Current as of round 4. Nothing here blocks the final audit, and no byte of the ROM is unclassified. The round 4 rebase
neither closed nor added an item.

## Probable mistakes in the original program
Explained where they occur in source/.

Confirmed in the emulator (round 1 redirect, analysis/redirect/r1-a1/bug-checks.txt):
- TouchThrownPlate (bank 7): damage but no knockback state, and a store at twice the slot number.
- PunchBiker (bank 6): tests the state of slot 0 instead of the biker's own slot.

Confirmed in the emulator (round 2 redirect, analysis/redirect/r2-a1/bug-checks.txt, objects injected by RAM edits):
- MoveWithGravity (bank 7): the limit on falling speed tests the high byte and has no effect. A falling object reached
  16 pixels per frame. That a limit of 8 was intended is inferred from the code.
- HoverSoldierFallFrames (bank 6): in sprite tile bank $1e the frames shown are $3f, $3c, $41, $42, then $40. That the
  second set was meant to start one entry later is inferred from the table layout, not confirmed.

Read from the code only:
- SpearmanPlanJump: the compare tests A, not Y, so the faster rate is never used.
- ReadControllers: bit 1 of each read is merged into A but never reaches the carry, so pads on the expansion port are not
  read. A missing shift is likely. New in round 3.
- FindElevatorFloor: the search begins one word past the table. It looks harmless.
- HoverKnockback and ParachutistKnockback: the second pair looks like high bytes of 16-bit x speeds, but is used as the
  y speed. New in round 3.
- ReadSpawnVertical: a distant record with a negative x and without flag bit 3 would unbalance the stack. No vertical
  room has such a record. New in round 3.
- ParachutistDescend: the dropped bomb takes its sideways speed from a state byte that is zero.
- MarkPlayerHitbox, MarkObjectHitbox and SolidMetatileFilterUnused: their stores lie in ROM and would clock MMC1.
  No path to them was found in decoded code.
- Stores that a branch always skips, in RopeBirdWait and UpdatePhotographer, and the last RTS of EnvelopeDecay.
- Song 10: one drum pattern is two frames shorter than the melody it plays against.

## No path found in decoded code
This is a limit of the search, not proof.
- Object types OBJ_ROPE_DROP and OBJ_CRUMBLING_FLOOR, player state PLAYER_STAGGER, songs 7, 11 and 12, picture
  rooms 11 and 12 of bank 4, and ten music patterns. Names describe the handler or data only.
- Bank 1 room 6 looks like a cut route. So does entry 0 of bank 0 room 9.
- The routines marked "No caller was found".

## Meaning unknown or inferred
- UnidentifiedSoundBytes, SpearmanUnknownBytes and ParachutistUnknownBytes have no known role.
- Bank tails (INV-01): a shared residue pattern and missing references support "leftover", not a reader.
- Object names come from sprites and behavior, not from a manual. The round rope creature, the swallower and the
  crawler are the least certain. Songs are named after the screens that start them; the others keep their number.
- LastProbeHeight is written, but no reader was found.
- CameraBeamSlope has entries for a steep beam, but the frame shown at those steps has no beam test.

Closed since round 1: the missing map row of bank 4 rooms 7 and 9. The bytes read as that row are zero and draw blank tiles.
