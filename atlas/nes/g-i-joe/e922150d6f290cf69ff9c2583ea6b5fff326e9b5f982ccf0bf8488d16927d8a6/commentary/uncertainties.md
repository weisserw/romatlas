# Commentary uncertainties

State after round 3 (map pass-003). Settled items are listed at the end.

- The commentary phases did not run the game. "Observed" facts are cited from analysis/. Runs cited as r1-a used patched RAM: they show what the code does in that state, not that normal play reaches it.
- Names of soldiers, machines and object parts are descriptions of behaviour. Boss names follow the game's own credits texts, matched to stages by order.
- Sound names say where the game plays a sound; nobody listened to them. The stage songs are named by the stage music table of OverlayStageSetup (Mission1-6 for the first and third stages, SecondStage, FourthStage, FifthStage by place in the mission). Song $03 and the effects $81, $8A, $8C, $8F, $95, $96, $99, $9B, $9C, $A1, $A2, $A4 and $A5 have no interpreted role.
- Three errors of the original program were confirmed in r1-a runs. 7:$B2DE (Vulture_Update) jumps into the Cobra Bugg code when facing right; the extra sprite lands outside the picture, so nothing is seen. 7:$B6D5 reads a sound variable ($000A) as the missile's hit points. 7:$A0FC adds a carry to ObjY instead of ObjYHi; its effect was not observed.
- 9:$AD90 and 9:$B0D9 are init entries and also branch targets for states that are never set. 13:$BFDF, a branch target in the same way, is filler (L-1).
- Objects $09, $0C, $0E, $1F, $43 and $46 are in no stage list (analysis/tools/obj.py), and no SpawnObject call with these constants was found; they may be unused.
- No purpose is known for 2:$888C (UnusedTilePairs), stream $4E62 (twelve bytes like a scene record), 5:$B408, 7:$BFFD (three bytes), the palette sets at 0:$910B, the three-byte rests behind the map records of stages 6-8 (4:$8A64, $8A73, $8A82), 12:$8694 (three bytes, perhaps a tile animation list), 8:$BEDC (eight bytes) and 8:$BF58 (16 bytes, perhaps older attack times). Nothing found reads them.
- Four leftover blocks are copies of the bytes a fixed distance before them (1:$BEF9, 3:$A1AC, 4:$8A44, stream $4F52). That they are build leftovers is an inference.
- The screen index tables of stages 2, 10, 14, 17 and 23 have more rows than width x height of the map record, and the object index tables of stages 2, 10, 17 and 23 have matching rows. Word 3 of stage 23 (3:$A249) was seen read only in the r1-a trace, which did not filter dummy reads.
- The five special passwords: number 3 and number 4 differ only in Quest, which 3 leaves as it is and 4 sets to 0; the purpose of number 3 is unclear.
- 13 sound pieces (UnusedSound_01 to _13) have no reference. Two of them call Effect92_Impact_Part1. What they were for is unknown.
- Nothing calls the 15-byte routine at stream $2551 (probably an older end of OverlayHawkTalk) or refers to the single $60 at $28AB.

Oddities of the original program. They are read from the code and were not tried, unless a run is named:

- 12:$8116-$812D: the driver's number is loaded for the 3-point recovery but overwritten at once, so a player who finishes a stage in a vehicle gets no recovery. Confirmed in an r1-a run.
- 13:$B850: the drifting bomb accelerates about 15 times faster to the left than to the right (ADC #$10 with a high-byte decrement). Confirmed in an r3-a run: to the right +16/256 per frame, at most 4 pixels per frame; to the left -239/256, 3.8 pixels per frame after three steps. The left shot was planted in the run; the Condor fires such a shot only from gun 3, and that was not seen.
- 10:FlashLookup uses the random number in A, not the flash step, as table index and reads beyond the 11 entries.
- 9:$A58E tests bit 7 of TestFlag after a vertical distance test that only sets bit 6, so the hook soldier throws his rope even when the player is below him. Confirmed in an r1-a run.
- 7:$AB53 on: in throw step 0 the tests use the slot number left in A, so extra pictures may be drawn over the first.
- 6:$9A29, 6:$9DF8 and 7:$B220 change ObjYHi with the wrong branch or direction for a carry. The effect needs an object near a page boundary.
- 8:$B02D branches into data for states that are never set.
- 12:$904F: when the tempo sum wraps twice, the second subtraction runs with carry clear and takes 151 instead of 150.
- Several additions and subtractions without CLC or SEC give one-unit differences. They are noted at the instruction only where they matter.
- 10:StatusCursor indexes MemberHp with the party slot instead of the member number. The result is replaced a few lines later.
- 12:CondorBodyAttributes ($87FC) writes one attribute byte instead of two full rows. In a patched run nothing wrong was seen (L-18). That two full rows were intended is an inference.
- Rock'n Roll's portrait has 40 metatiles but only 32 attribute bytes (11:$A536). Metatiles 32-39 take the first tile numbers as attributes, so one block (column 6, row 8) gets palette 3 instead of 2 (L-19). Whether the artist wanted this is unknown.
- 14:FadeStepBackground darkens 24 of the 25 colours, so FadeOut leaves the last sprite colour as it is.
- 10:$9D90 (Scene5Explosion) branches into another scene's code. It looks like a wrong target, but the branch is never taken.
- 9:$AADF: while time * speed is still below 256, a stone that flies to the left gets the offset -256 instead of 0 and is off the screen. Confirmed in an r3-a run: the four left stones are off the screen for the first 2, 2, 4 and 8 frames.
- 6:Bird_State4: when Raptor is beaten the bird rises by half a pixel per frame, because DrawFacing still holds $80. Confirmed in an r3-a run. Whether it should fall is unknown.
- 6:$9942: when the Range-Viper walks after a throw, the new time is again 60 and a second explosive is thrown in the same frame.
- 7:$A502: the claw sets its own ObjVarB to $80. The machine, whose ObjVarB holds the side, looks intended.
- 8:$A45F: grenades and flames of the Commander have states $10 and $11 and pass the test for state 3 or higher, so his countdown runs faster while one of them exists.
- 8:$A742: the Commander's flames select a hit record, but no hit test follows, so they hurt nobody.
- 8:$A355: the order of Sea Ray's bombs depends on StageVar, but no code was found that sets it in this fight.
- 9:$A794: if no slot is free for the blade, the DEC after it runs with X = $FF and changes ObjVarC of slot 15 instead of the soldier's state. Read from the code, not seen in a run.
- 9:$A74B: if the soldier turns in the frame in which his waiting time ends, the timer is 0 and he waits 256 more frames. Read from the code, not seen in a run.
- 10:$99DD: the start delay of the opening of mission 4 is 33 frames, because the palette overwrites the 30 in StageVar. Whether that was intended is not known.
- 13:$A175: EjectFromVehicle replaces the state that the three Leave routines store for the driver, so their jump or upward speed has no effect. A jump out of the vehicle looks intended. Read from the code, not seen in a run.
- 13:$A166: Select is cleared from PlayerPad, so a Select that is still held toggles the gun once and back in the next frame. Read from the code, not seen in a run.
- 12:NotePeriods: the last value is $081A, one bit too large for the timer. Whether a slip for another note was made is unknown.
- 12:EffectStage10: that the three sprite columns continue the shaft walls in front of the lift platform is an inference.

Settled in round 2:

- There are 41 sound effects ($80-$A8). The table words for $A9 and $AA are filler.
- The unused tails of eleven banks equal the CHR ROM bytes at the same bank offset (L-12): filler, including the former UnusedBank4A/B and 13:$BA2D.
- BulletShot entries 12-15 and Destro entries 20-23 belong to the data after the tables; Destro entry 19 is null.
- The HURRY UP picture appears between part 4 and part 3, so mission 6 never shows it and five time entries are enough.
- Scene drawing: SpriteY is the number of block rows, not the last row. The layout sizes of the scenes agree.

Settled in round 3:

- L-16: the interrupt tables at 15:$F34F and $F387 have 28 entries each.
- L-17: 13:$B002 is the table of player shots.
- L-18: the band of scroll mode 1 is the body of the Cobra Condor, not a tunnel. The faulty attribute writes are not visible.
- L-19: the effect of the missing attribute bytes is known, see above.
- L-20: 11:$B165 holds six object lists.
- The extra words in the screen index tables of stages 10 and 14 are read.
- The overlays are separated into code, tables and texts.

Settled after round 3 (redirect runs r3-a, RAM-patched, so they show what the code does and not that normal play reaches it):

- L-25: Raptor's bird rises, from Y 16.5 to -88 in 210 frames.
- 13:$B850 and 9:$AADF behave as commented, see above.
