# Commentary uncertainties

State after round 4 (2026-12-15). Local notes are in the source docs.

Answered since round 2 (runtime evidence from redirect r2-a1): NmiMode 1-4 and 16, the three main
mode 9 screens, CutS1_P4_Done -> CutS1_InitPart5, the score counters, most enemy and boss identities.
Names marked "Looks like" are descriptions of a screenshot, not names used by the game.

Answered in round 3 redirect (lead RD3-L01, applied in round 4)
- Enemy types $09 and $0A look like a yellow-green fish in the sewer (room $02), type $12 like a
  large blue hand in the forest swamp (room $0B). Static rendering and patched runtime states agree.
- Type $12 leads to entrance $18, the underwater boss room $0D. Entrance $18 and room $18 are
  different things: room $18 has no known entrance.
- Enemy type $0C shares its frames with $0B and $0D (hairy pink and black head). Static only; no
  spawn list and no known creator uses it.
- DlgFinish_Scene12 does set KeyItemFlag at runtime (seen in a patched state). It comes after the
  locked doors of room $12, so it has no known effect in normal order.

Meaning open
- Enemy types $2B and $2C: in no spawn list, no known creator, and their frame lists do not fit the
  handler. They look unused; what they were meant to show is unknown.
- ObjType 3 looks like a horned, bat-winged creature, but only in a static rendering with CHR bank 0.
  Its colours are not verified.
- ObjType $0D: no creator was found.
- Rooms $18, $19 and $22: no entrance leads there as far as known. Room $0F has no known entrance
  either, and no usable map: its screen list pointer ($8072) points at screen data.
- ChrScreen_5C and ChrScreen_7C draw empty window frames and are probably unused: no caller is
  known. ChrScreenTable offsets $54 and $58 are empty. Two $00 bytes at 0x3C2B0 have no known consumer.
- PlayerDisplayFlags bit 0 is tested by the knockback code, but nothing sets it.
- Written but never read, as far as the labelled source shows: ProjCount (only ever decremented or
  set to 1), SplitPrgBank, RoomChrBank1, WeaponScreenY, ProjAux, ProjScreenYLo/Hi.
- SceneStep and SceneVarCD/CE/CF are reused per mode; the docs give the meaning per routine.
- End of DemoInputScript: the reader may run into the zero bytes after the script.
- Player state $0C (PlayerStateC_PickUp): cycling weapons with controller 2 looks like a test aid.

RAM with more than one use
- Object slot 0 is scratch for title, story and ending screens. PlayerAuxCounter, EventTimer,
  ObjVelY, ContactDamage, Temp15/Temp16 and SpriteListPtr also have second uses.
- PlayerFacing is a signed speed in the swim stage (negative = right).
- The same type number means different things per slot range: slots below $60 use object or enemy
  types, $60-$AF projectile types, $B0 and up item types.

Quirks of the original, read from the code and not tested at runtime (documented, not changed)
- DlgFinish_Scene12: the final BNE is never taken, so the bomb dialogue also sets KeyItemFlag
  (the only quirk in this list that was seen at runtime).
- CutS1_DrawFigure_Blink loads A instead of Y; Y happens to hold the right value.
- CutScene_SetSprite0 clears SceneVarCE although CutS0_InitPart1 loads 1 before it.
- StartMenu_Confirm's cursor shift and ObjType13_WalkFrame's frame 2 have no effect.
- ObjType1B_Swoop's step of 3 is overwritten before use.
- DlgScreen_SelectByEvent: BEQ after BCS is dead.
- SetupSplitLayerRoom: the sprite-0 line for entrance $30 cannot be reached.
- SpawnedList: written at $C2-$C6 (overlaps SpawnCursor), checked at $C1-$C5.
- RoomExitRules: two exits return the carry of an SBC; the second CMP #$37 never matches;
  entrance $35 needs X to be exactly $20.
- ObjType09_Dive_Angry: BMI after LDA #$02 is never taken, so the step is always 5.
- PlayerAnimAttack_Finished: the frame chosen for projectile 5 is overwritten at once.
- LoadPaletteSet copies 12 bytes from 9-byte blocks; the last three land behind PalBuffer
  ($03B9-$03BB). LoadBgPalette copies 13 bytes from 12-byte sets.
- GetRoomPaletteSet: room $21 gets set 0. Bank 2 $AABD reads the Rand thunk byte; bank 3 $A77F
  and bank 6 $827F lack ",X"; dead compare $C592 and dead load $DC63 in the fixed bank.
