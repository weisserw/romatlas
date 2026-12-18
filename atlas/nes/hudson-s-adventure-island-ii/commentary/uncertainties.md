# Commentary uncertainties

Addresses are BANK:CPU. Each item is also worded as uncertain or mechanical at its place in the source.

## Meaning not settled
- Object ids $28, $2E and $38 (stage $3B only): the pictures, also in motion, can be read in several ways. The motion is known: $28 creeps 8 to 16 pixels to and fro and arches its back like an inchworm, $2E wriggles up and down by 32 pixels, $38 hangs still, swells and shrinks. OBJ_PALE_CRAWLER, OBJ_ORANGE_WORM and OBJ_STRIPED_NEST are descriptions, not identities. The ROM gives nothing more; a manual or the authors would be needed.
- Object ids $00 and $A3-$A7: definitions without a located use, probably placeholders.
- 25 object names have medium confidence (for example squid, ostrich and big fish). notes/objects.txt marks every id with h, m or l.
- Sound names describe the place of the request. The sounds were not listened to and song titles are not known. SND_STAGE_4C_MUSIC only says where it is used. Sequences in bank 9 are named by the first sound that uses them.
- Object flag $20 is cleared with OBJFLAG_BELOW_SCREEN, but no located store into ObjFlags sets it and no code tests it alone. Round 3 checked every store again, with the inline objects and the title table.
- Reused RAM bytes (SceneVar0-7, TimerA/B, Work, Tmp) keep neutral names because their role changes per scene.
- PRG checksum: the header stores 43E7, but the plain byte sum of the PRG ROM without the two checksum bytes is 98C3. The CHR checksum (4E37) does match the plain sum of the CHR ROM, and the header check byte is right, so the convention is known and only the PRG value differs. The PRG may have been changed after the sum was made; one ROM cannot show it.

## Odd behaviour in the original code (described, not corrected)
- F:EFC4 SetVelocityFromAngle stores to Work0 but reads Tmp2 for exact right angles. StoreAimAngle in bank C avoids such angles.
- F:E97B: an $F8 command with an invalid operand would keep the sound driver in a loop. No such data was found.
- The eggplant countdown can wrap to $FFFF.
- D:A689 SkateboardSprite tests Left a second time; that branch cannot be taken.
- A: LoadTitlePalette copies 16 bytes from an 8-byte table.
- E: TestPlayerTile condition 5 reads probe points that no located caller requests.
- The egg of the second bonus area hatches the same key as that of the first one; only its class differs.
- The first row of EggRoundObjectIds has a 50 point egg instead of the life egg that the other seven rows contain.
- B7_Script_5F: opcode $3E acts as a one-byte opcode while the boss lives, as a two-byte opcode in the defeat script.
- Script jump operands are offsets from the script start and may land in a following record.

## No located reader or caller
Tables 2:8412, 2:85E2, 2:8B0A, 3:844E (fifth demo), 6:95B0, 6:9FFE, 7:8918, 8:8188, 8:9CA4, D:B0C2, D:B600, F:E4BF; layouts 06-0A and tile blocks 05-09 in bank 7; the 22 labels named Uncalled; opcodes $55 and $67-$7F. This means "none found by static reading", not "unreachable". STATE_DEBUG_MENU and the stage select have no located natural route: all stores to the state bytes were decoded twice, and each route needs a value that only the debug screens set or an uncalled entry. Round 3 also searched for operands and split pointers to the tables and routines above and found none.

## Limits of the review
- Routines outside the samples of the second and third read have been checked only by the author of the commentary. See editorial-audit.md for the error rate.
- The map labels B2_ObjDef_6B_LavaBallSlow and B7_Script_6B_LavaBallSlow are called ..._LavaBallLongPause in the source, because 6B is as fast as 4E. The map also still has the 42 spare entry labels that end in an address byte; the source numbers them.

## Questions for redirect
None.
