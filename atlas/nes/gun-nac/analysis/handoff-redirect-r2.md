# Handoff: redirect round 2

Status: complete, not interrupted. Input: checkpoint pass-002 and commentary round 2 (game.asm sha256 79c59452...ea9b).
ROM, state, map and commentary source are unchanged (hashes compared with redirect/r2/input-hashes.txt at the end).
Accepted bytes 262160 of 262160, unknown 0, proposed beyond that 0. Evidence paths are relative to analysis/redirect/r2/.

**Map changes: none.** No code/data kind, boundary or bank view is affected, so no disassembly round is needed.
Everything below is a comment, a name or one symbol and can be applied by the final acceptance commentary pass.
**That pass should also check the routines this sample did not read** (section 3): errors were frequent.

## 1. Answers

| Question | Answer | Evidence |
|---|---|---|
| Zero-page read in the NMI exit (the instruction is at F:$F025, after `tsx` at $F022) | It reads zero page at the value of the stack pointer. Samples gave X from $E1 to $F9. The value was zero in 219 of 278 samples from power on and in all 200 of stage 1 (inputs only), and in 134 of 200 and 146 of 199 in stages 4 and 8 (snapshots made with patches); otherwise 1, 2, 6, 8 or $FF. The only effect is one more small input to the random seed. Intent is not provable: page one at the same index would give the byte just pulled, not the saved program address, so that comment is unsupported | nmi.log, nmi.py |
| E:$DADE, E:$DABC, E:$DACD | No reader. The message drawer starts only at offsets 0, $21 and $4E and stops at each zero; $DABC and $DACD are offsets $67 and $78. No operand, pointer word or split immediate names them. In character bank $1C they spell a star/moon/fire/water/wood/gold/earth/sun kanji by stage, then "no hoshi" (planet of) and "naibu" (interior): a left-over Japanese stage title. The meaning is a reading of the tiles | chr1c.png, chr16.py |
| Character banks $63 and $64 | Selected. 2:$91DD-$91E7 loads $64, $61, $61, $63 for bomb types 0 to 3 and the R3 shadow changes to match (one artificial run per type) | bomb.log, bomb.png |
| 23 unpictured types | 14 pictured with the sprite banks of a place that creates them, 2 with assumed banks, 1 unclear, 6 without a picture (section 4) | sp*.png, boss2.png, where.txt |

## 2. Corrections, ready to apply

`corrections.json` holds the same list for a script. `corrections.py` confirmed that every old text occurs exactly once in the source
(line breaks and comment marks folded). Renames apply to the whole file. Addresses without digits name the routine.

### Collision, objects, status text
- C01 `E:D6C6`: "Y is the number of frames it flashes and cannot be hurt again, and A caps the damage of one hit so that strong weapons do not kill a boss at once." -> "A is the number of frames it flashes and cannot be hurt again, and Y caps the damage of one hit so that strong weapons do not kill a boss at once."
- C02 `E:D6C1`: "Damage check that ignores hits above a given list position. No caller was found." -> "Damage check in which only the first DrawRows boxes of this object's own hit box list can be hurt. No caller was found. The second form of the last boss sets DrawRows but calls the next routine, which overwrites it."
- C03 `E:D6E0`: "The test returns the position in the box list. A hit on a box at or beyond DrawRows is absorbed without damage." -> "The test returns the offset in this object's own box list. A hit on a box at or beyond DrawRows is absorbed without damage."
- C04 `E:C64D`: "A mirrored script reflects the heading: 17 minus the value." -> "A mirrored script reflects the heading: 16 minus the value."
- C05 `E:C64D`: "A mirrored script reflects the heading, 17 minus the value, and turns X" -> "A mirrored script reflects the heading, 16 minus the value, and turns X"
- C06 `E:C7EA`: "two-byte no-operation, one of the unofficial encodings" -> "one-byte no-operation, one of the unofficial encodings; the negated value stays one too low"
- C07 `E:DBA9`: "with a jingle unless an encounter is running." -> "with a jingle unless the boss of an encounter has already been defeated."
- C08 `E:DAE7`: "except in the middle of a boss encounter." -> "except once the boss of an encounter has been defeated."
- C09 `E:DADE`: "Nine bytes without a reader. After the first one they rise by four up to the last, which repeats. That looks like a table by rank, but it is a guess." -> "Nine bytes without a reader. Each is the first tile of a kanji in character bank $1C, by stage number: star, moon, fire, water, wood, gold, earth, sun, sun. With the two unused layouts above they fit a Japanese stage title that this version no longer shows."
- C69 `E:DADE`: rename UnusedStatusBytes -> UnusedStageKanjiTiles (see comment)

### Sound driver
- C10 `B:8209`: "Lets the pitch slide on by a fixed step after the note, until it leaves the range of playable notes." -> "While a note sounds, moves its pitch by a fixed number of semitones every frame, until it leaves the range of playable notes."
- C11 `B:83CE`: "Sets the slide after each note: zero for none, bit 7 for upward." -> "Sets the semitone slide that runs during each note: zero for none, bit 7 for upward."
- C12 `B (constant)`: "slide the pitch on after the note" -> "slide the pitch by semitones every frame"
- C13 `B:83A9`: "Adds to the noise period and keeps its mode bit, or only toggles the mode." -> "Adds to the noise period. With bit 7 of the parameter clear the mode bit is kept, with bit 7 set it is toggled as well. A parameter of $00 or $80 stores zero instead."
- C14 `B:8378`: "Jumps unless the same sound was started again while it was still playing." -> "Jumps if the same sound was started again while it was still playing."
- C15 `B:8AD5`: "envelope, vibrato or release, channel flags with noise period, and fixed volume. The first is a plain tone at full volume." -> "envelope (sample number on the sample channel), vibrato or semitone slide, channel flags with noise period, and a fixed note. With a fixed note of zero the note follows in the stream."
- C16 `B:8449`: "From $DD: length alone," -> "From $DE: length alone,"
- C17 `B:8681`: "$83 and $84 do the first two only once the note has been released." -> "$83 and $84 do the first two only while the note is held, and are skipped once it has been released."
- C18 `B:86C3`: "Bit 6 of the setting reverses its direction when a carry occurs, and bit 7 means" -> "Bit 6 of the setting limits the low byte at $00 or $FF instead of carrying into the high byte, and bit 7 means"
- C19 `B:8793`: "For channels that use both tone and noise, rotates the noise register value to vary the sound on every frame." -> "For channels that use noise, adds a step to the noise period on every frame and keeps the mode bit. MusicCmdSetTargetPitch sets the step; zero leaves the period alone."
- C20 `B:83A5`: "Changes the stored target period, which noise channels use as a pattern." -> "Changes the low byte of the stored target period, which noise channels use as the step added on every frame."
- C21 `B:895D`: "Code placed after a zero count can end another sound's channel before the rest of the header is used. No sound in this game does so." -> "Code placed after a zero count can unlock a channel that still plays this same sound, if its second loop counter is $FF, before the rest of the header is used. No sound in this game does so."
- C22 `B:8980`: "A channel with the lock flag keeps its present sound." -> "A channel with the lock flag keeps its present sound, and the remaining entries of the new one are dropped."
- C66 `B:8378`: rename MusicCmdJumpUnlessRestarted -> MusicCmdJumpIfRestarted (it jumps when the flag is set)
- C67 `B:895D`: rename SoundInlineStopChannels -> SoundInlineUnlockChannel (it clears the flags that lock a channel)

### Stage engine
- C23 `0:80DA`: "It also lets a nearly full VRAM queue drain first." -> "If more than 48 bytes are queued it only waits for one transfer and returns."
- C24 `0:82FD`: "The second half starts here with the base map." -> delete
- C25 `0:83xx @spawnList`: "The same spawn list as before keeps its present delay; another one starts from zero." -> "A zero pointer keeps the present spawn list and its delay; any other one starts with a delay of zero."
- C26 `0:83xx @storeRowPointer`: "A zero pointer repeats the rows of the block before it." -> "A zero pointer goes on with the rows that follow those of the block before it."
- C27 `0:8619`: "The code's top two bits choose which list supplies its parameter, or none." -> "Bits 6 and 5 of the code choose which list supplies its parameter, or none."
- C28 `0:8C0x EncounterWaitClear`: "optionally waits until all bullets and ordinary enemies have gone, so that nothing is left on screen when the boss arrives." -> "optionally waits until ordinary enemies, spawners, items, explosions and objects that have not started yet have gone. Bullets do not hold it up."
- C29 `0:8DBD`: "Carry set if this encounter changes the music and no second one follows." -> "Carry set if this encounter changes or restores the music and no second one follows."
- C30 `0:89DC..89E5 (EncounterStartScreenClear)`: symbol CountEncounterTimer -> ScreenClearNow (the two immediates ($B0, $8D) are the state of an object of bank 2 at 2:8DB0; the label of bank 0 has the same address by chance. Bytes stay equal)

### Ship, bombs, enemies (banks 2 to 5)
- C31 `2:82xx UpdateObjects`: "the twenty general slots are walked forward or backward on alternate frames so that sprite overload affects them evenly." -> "the twenty general slots are walked forward, and after a sprite overflow the direction changes every two frames so that the overload affects them evenly."
- C32 `2:85EA`: "Three-burst cluster that scrolls with the ground." -> "Cluster of eight bursts that scrolls with the ground."
- C33 `3 (PlayerShip)`: "The timer lets the thruster show the change." -> "The timer lets the new speed number show above the ship."
- C34 `3 (PlayerShip)`: "With too few left the lowest level is used." -> "With too few left the second level is used."
- C35 `3 (PlayerShip)`: "If there are too few, the last ones are spent at the lowest level." -> "If there are too few, the last ones are all spent."
- C36 `3 (ShipDeparture)`: "The ship waits here until the pieces shed by StartShipDeparture have gone." -> "The ship waits here for five frames."
- C37 `3 (ShipDeparture)`: "The smoke pieces are gone: glide to the height" -> "Once the pieces shed by StartShipDeparture are gone, glide to the height"
- C38 `3 (LaserBeam)`: "mirrored on the left." -> "mirrored on the right."
- C39 `3:B5xx`: "scatters small bursts for half a second and then" -> "scatters small bursts for two seconds and then"
- C40 `3 (GiantRabbitBoss)`: "Third step: half a second of small bursts" -> "Third step: two seconds of small bursts"
- C41 `5 (WoodenFigure)`: "Defeated: half a second of bursts, then the large explosion." -> "Defeated: two seconds of bursts, then the large explosion."
- C42 `5 (BeckoningCatBoss)`: "The mouth opens and closes five times before the coins appear." -> "The mouth opens and closes twice before the coins appear."
- C43 `5:BDAF`: "Keeps both velocities between -4 and 3 pixels per frame." -> "Keeps both velocities between -3 and 3 pixels per frame."
- C44 `4 CurvingRock_Init`: "Spinning rock on a looping course:" -> "Spinning burning ring on a looping course:"

### Bank 6
- C45 `6:AA54`: "Each record holds a routine, five arguments and an offset" -> "Each record holds a routine, four arguments and an offset"
- C46 `6:B5xx`: "in three steps, drawing two rows at a time." -> "in three steps, drawing two columns at a time."
- C47 `6:B5EA`: "Draws one row of ten blocks at the given height." -> "Draws one column of ten blocks at the given horizontal position."
- C48 `6:B5FD`: "Rows of the opened ground; three overlapping rows start ten bytes apart." -> "Columns of the opened ground, ten blocks each."
- C68 `6:B5FD`: rename OpenedGroundRows -> OpenedGroundColumns (drawn with DrawCols=1, DrawRows=10)

### Bank 7
- C49 `7 (VehicleBoss)`: "during half a second of bursts." -> "during two seconds of bursts."
- C50 `7 (ReboundingBoss)`: "bursts of two sizes for half a second" -> "bursts of two sizes for two seconds"
- C51 `7 (TwinArmBoss)`: "and 40 frames of bursts before" -> "and 160 frames of bursts before"
- C52 `7:A7F5`: "Every few frames sends in an aimed shot" -> "At an interval of 64 to 120 frames, by rank, sends in an aimed shot"
- C53 `7:A8F8`: "Two far calls into the last boss fight's scene code, then wait for the turrets." -> "One far call selects a palette effect and one fades the music out; then wait for the turrets."
- C54 `7 (@bigExplosion)`: "a large explosion, a pause of 75 frames and then sparks." -> "a large explosion, a pause of 45 frames and then sparks for about 120 frames."
- C55 `7 (@secondFormDefeated)`: "Defeated: 30 frames of random medium and large bursts, then" -> "Defeated: about 240 frames of random small and medium bursts, then"
- C56 `7:AB75`: "in the three by three block around the boss" -> "in a block of three columns and four rows around the boss"
- C57 `7:AF21`: "and finally turns into sparks." -> "and finally turns into bullets that fly sideways."
- C58 `7:ACE5`: "The first eight wait until only a few are left before they become dangerous." -> "The first eight fire pairs until fewer than five are left, and then fans of five at longer intervals."
- C59 `7:ADFx`: "The first eight wait until fewer than five" -> "The first eight fire pairs until fewer than five"
- C60 `7:ADFx`: "then change to more health and denser fire." -> "then get their health back and fire fans of five less often."
- C61 `7 ConvertCellToPosition`: "into its nametable address and attribute shift, then" -> "into its nametable and attribute table addresses, then"

### Bank F
- C62 `F:E0D9`: "In attract mode it also rolls a random weapon, weapon level and bomb so the demo looks different each time." -> "In attract mode it also rolls a random weapon and weapon level so the demo looks different each time."
- C63 `F:E0EF`: "Purchases are kept on a continue, but the score is reset in both cases." -> "Score, weapon, ship speed, bomb type and money start again on a continue too. Only the turbo rank, the shop flags and the bombs left for later areas are kept."
- C64 `F:E0EF`: "weapon level, bomb type and weapon." -> "weapon level, bomb type and weapon. The bomb type is lost again at the end of this routine."
- C65 `F:F022`: "The stack pointer is used as an index into the zero page, so this adds the variable at that place. The saved program address was probably meant, which lies in page one." -> "The stack pointer is used as an index into the zero page, so this adds the variable at that place, often zero. It only stirs the seed a little more. Whether page one was meant is unknown."

### Also
- commentary/uncertainties.md: banks $63/$64 are confirmed; the pictured types and the meaning of E:$DADE change as in section 1.
- Optional names: the list at E:$DABC (offset $67) UnusedTitleNoHoshi, at E:$DACD (offset $78) UnusedTitleNaibu; SetTimerAndYieldResume does not yield,
  SetTimerAndState would fit; CurvingRock could become CurvingRing; in FallingRock_Init `@rightHalf` is reached for the left half.
- Faults of the game worth a comment: the second form of the last boss sets DrawRows = 2 without effect; the demo's random bomb type is always overwritten with 0.

## 3. Fresh-eyes check

- Sample: about 230 headed routines (estimate) in banks 0, 2, 3, 5, 6, 7, B, E and F, weighted to the sound driver, map and overlay decoding, collision and bosses.
  It was widened from 20 because errors appeared early.
- Result: 60-odd wrong statements, about one for every four routines. The sound driver is worst. Typical causes: swapped registers,
  durations that ignore a "every fourth frame" test, inverted conditions, and a guess written as fact.
- The instructions, labels of data, operands and kinds were right everywhere except one symbol in EncounterStartScreenClear (same bytes, wrong name).
- Not read: bank 4; most other enemies of banks 3, 5, 6 and 7; title, shop and ending in bank 0; the story in bank 1; parts of bank 2; main text helpers in bank F.

## 4. Pictures of the remaining types

All are artificial spawns (patches in spawn.py and boss.py). They show appearance, not natural reachability.
Correction to round 1: timeline.py took the fourth operand of a spawner record as its type; it is the first (0:$8735). where.py has the right reading.

| Type | Picture | Banks used |
|---|---|---|
| 30 SideDiver | winged blue craft that banks | 04/67 as in the stage 0 timeline; stage 2 uses 10/67 |
| 31 RingBurster | round eye that opens | same |
| 32 SideStrafer | slim blue craft | same |
| 33 RisingShooter | yellow craft with claws | same |
| 39 DivingBomber | red rocket firework | stage 2, 10/11 |
| 5C HatchCannon | flame or nozzle pointing down, only its open shape seen | stage 2, 10/11 |
| 60 CurvingRock | blue burning ring | stage 2, 10/11 |
| 65 SplittingShell | small blue-white flame; its boss is a seated yellow giant | stage 2 boss, 10/12 |
| 6C LobbedShot | small green star or splash | stage 3, 1D/1E |
| 75 SleepingChaser | small red and white octopus | stage 3, 1D/1E |
| 8B SplitterMissile | orange seed; the spiral kind is a green ball | stage 4, 28/29 |
| B1, B2 HaltingFanner, SwoopingGunner | turning framed orb, yellow and blue | stage 7, 13/67 |
| B4 GroundJumper | flaming sun | stage 7, 13/67 |
| 59 BlinkingShot | small flame | no creator found; assumed 10/11 |
| C8 AimedArrow | small red and white dart | no creator found; assumed 58/59 |
| CC EdgeShot | present, but not told apart from the background | stage 8, 58/59 |
| CE, CF | none: two tries did not reach the second form. With the turrets left in place the first form stayed closed; with them removed by patch the game stopped advancing | boss8*.log |
| 2C-2F | spawners, nothing to draw | - |

## 5. Rejection review

| Claim not settled | Decisive evidence | Why no further test |
|---|---|---|
| Section 5 of handoff-redirect-r1.md (routines without caller, tables without reader, turret ranks, Up+Start, four sounds) | premises unchanged: same bytes, same kinds, no new reader found in this pass's scan of operands and words | reused as it stands |
| E:$DADE, $DABC, $DACD have a reader | all three start offsets are constants; no address names them | their kind, Data, does not depend on it |
| The NMI read was a programming slip | opcode, index and observed values | intent cannot be read from the image, and the effect is harmless |
| Creators of types 59 and C8 | no timeline, map list or immediate names them | a computed type is not excluded; kinds do not depend on it |
| Pictures of CE, CF and CC | boss8 logs | needs a played last boss fight; only a description in a comment would change |

No useful research avenue remains that could change the map. The one useful piece of work left is editorial: apply section 2 and check the unread routines.
Failed attempts kept: bomb-already-active.log, nmi-wrong-address.log, sp2-stuck-in-shop.*, sp2b.log (time limit), sp2c/sp3b/sp3c (start position wrong),
boss8-turrets-not-cleared.log, boss8-waits-for-counter.log. Toolkit: no new finding.
