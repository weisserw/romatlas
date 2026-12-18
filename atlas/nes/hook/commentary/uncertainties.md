# Commentary uncertainties

Addresses are bank:CPU and name the instruction. No classification error is known.

## Mistakes in the program, seen at runtime

Evidence: analysis/redirect/r1-behavior-and-evidence/findings.md. Some runs had RAM patched; the findings say which.

- 3:95E5 PirateUnreachedChecks was never fetched and no jump leads there. It holds the only starts of PirateClimbDown
  and PirateThrow, so these never run.
- 3:9B61 UpdateRollingBall stores a position fraction without the slot index; it lands in slot 0.
- 3:9EA0 UpdateRockBarrier loads the first byte of PlayerSideOfObject instead of calling it and always pushes left.
- 1:948D ProbeSwimTiles tests SwimTileB twice; SwimTileC has no effect.
- 2:A2EB Hook's fall writes $78 to ScreenResult, where StageEndDelay was probably intended. The fight still counts as won.
- 7:CB96 DrawObjectSpriteWideCull has no caller. Called artificially, it releases near objects and keeps distant ones.
- 1:8BDC ApplyShove never moves the player; nothing sets ShoveActive in any run or in the code.
- 0:8105 DrawStageMarkers reads a 28th flag and then writes one tile into the hidden left column.
- 1:820E WalkAcceleration is read far past its end for tile class $FF. This affects the player's speed.
- 3:B1E1 InitFlame does not set ObjFrame. The wrong first picture was seen; that the object was a flame is inferred.
- 6:8627 ApplyPitchEnvelope would carry into the next channel. The carry never happens in the game's songs and effects.
- 7:C514 One late picture of the flying player can be copied from bank 0. Nothing of it was visible.

## Mistakes in the program, from static reading only

- 6:804C SfxStart tests for the noise voice with a value X never has there.
- 3:9745 PirateStagger compares the variant with the object types $19 and $1B. No placement list contains these types.
- 3:A5F6 UpdateAnvil stores the player's new X high byte in the anvil's slot. The placed anvils are too far from a
  multiple of 256 pixels for this to matter. Found in round 2.
- 1:8ABD SwapLeftRight has no caller, and no map contains the swap tile or a conveyor.
- 6:84A0 a lone rts; 6:8E63 an order list; 2:9C12 a fighter frame: no reference found.
- $0478-$0479, $031B and $0706 are only cleared.
- 7:C356 FillNametable still increments SrcPtr+1, which it does not use. Harmless.

Absence of a caller rests on static search, including the pointer tables.

## Meaning uncertain

- Creature names are judged from pictures: the insect of types $47/$48 (called a bee), the cave creature of types
  $27/$28 (called a spider), the acorn of types $45/$46 and the winged figure of the plank scene (called Tinker Bell).
- Object types 3 and 4 have table entries that point into data (3:9209); no placement record uses them.
- The camera sway in the town stages is probably the rolling of a ship. The motion is observed, the intent is inferred.
- SoftResetWriteTarget: the write and both zero values are certain; avoiding a bus conflict as the reason is inferred.
- That the music was written for 50 Hz is only a guess from the skipped frames.
- Frame and pose names (FRAME_*, POSE_*, FLYING_*) are judged from rendered pictures and the code that selects them.
- Stage number 15 has table entries but no map node.
- Single bytes before the vectors (0, 245, 0, 0, 0, 43, 66 in banks 0-6): no consumer found.
- 6:87B3 six bytes before the sound driver signature: no consumer found.
- 71 data regions were never read in any run; their roles rest on pointers and code.

## Phase-1 notes that the source contradicts

- The flying wave fields called X/Y velocity are world positions.
- The map picture called a ship is a whale.
- The magic item bits are 1 tooth, 2 clock, 4 sword, 8 horn; gameplay.md lists another order.
