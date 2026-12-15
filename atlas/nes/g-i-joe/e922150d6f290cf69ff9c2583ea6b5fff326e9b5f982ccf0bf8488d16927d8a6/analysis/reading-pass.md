# Reading pass

A routine counts as read only if its instructions were read, not just its notes.
"wrong" = the old text said something the code does not do. "tightened" = incomplete, ambiguous or loosely worded.

## Part A: banks 6, 7, 8 (2026-12-15)

| Bank | Routines read in full | With a wrong statement | Only tightened | Range read |
|---|---|---|---|---|
| 6 | 27 of 27 | 6 | 2 | $8DA7-$9FFF |
| 7 | 60 of 60 | 10 | 8 | $A000-$BFFF |
| 8 | 83 of 83 | 12 | 8 | $A000-$BF77 |

- The counts include the corrections of the round 3 redirect handoff for these banks. Each was checked against the code; all hold.
- Wrong, bank 6: Condor_Update, Condor_Fire, Raptor_Update, Bird_Update, RangeViper_Update, MetalHead_FireMissile.
- Wrong, bank 7: Overlord_Update, Overlord_FireMissile, Homing_Create, Homing_Update, RoadPig_Update, RoadPig_Hit, Beam_Update, Bugg_Hit, Bugg_FireMissile, Destro_Update.
- Wrong, bank 8: SeaRay_Hit, Commander_Update, Commander_DrawMachine (was Commander_DrawThrone), Commander_Hit, Item_Init, HatchSoldier_Update, Flipper_Init, Stingray_Update, Missile_Init, Flyer_Update, GunCarrier_Update, Fang_Update.
- Wrong data headers, not in the counts: 6:ObjectDescriptorTable, 7:BeamTiles, 7:BeamPauses, 8:StingrayTurnFrames, 8:GunshipMuzzleX, 8:GunshipMuzzleY.
- Not read: bank 6 $8000-$8DA6 (data) apart from the object descriptors. Data notes of the three banks were compared with bytes only where a routine reading them was in question. 8:$BF78-$BFFF is filler.
- Nothing was run; the pass is static. The order of Sea Ray's bombs (8:$A355) stays open: no code that sets StageVar was found.

### Bank 6

- 6:$8000 (wrong). Old: bytes 1, 2 of a descriptor = width and height of the box (BoxW, BoxH). New: they are subtracted from the list position at the spawn, half of the box in most descriptors; BoxW and BoxH come from bytes 12, 13.
- 6:$8DC2 (wrong). Old: $FD debris, $FE explosion, $FF flash at the nozzle. New: $FD debris, $FE explosion, $FF small explosion on the sinking body.
- 6:$8FDD (wrong). Old: Condor_NozzleFlash | State $FF: follows the standing aircraft at the offset in ObjVelXHi/YHi. New: Condor_BodyBlast | State $FF: small explosion on the sinking body, created by CondorBodyDebris (bank 12). It follows the aircraft at the random offset in ObjVelXHi/YHi.
- 6:$8FEC (wrong). Old: Condor_FlashY | Below line $90 the flash would lie over the status area and is not drawn. New: Condor_BlastY | Not drawn from line $90 on, the line at which the drifting bombs stop too. The reason is not known; the status bar starts only at $C0.
- 6:$9003 (tightened). Old: Condor_FlashAge | Freed after 12 frames. New: Condor_BlastAge | Freed after 12 frames.
- 6:$9012 (tightened). Old: Condor_FlashReturn New: Condor_BlastReturn
- 6:$9048 (wrong). Old: Speed: 2.5 pixels per frame down, X from the table by gun. New: The drifting bomb always sinks 2 pixels per frame; the Y speed 2.5 is stored but not used. X speed from the table by gun.
- 6:$9136 (tightened). Old: Raptor_Update | Raptor flies in on a sine path. New: Raptor_Update | Raptor flies to and fro on a sine path.
- 6:$92E8 (wrong). Old: Solid ground: New: Solid ground or a breakable block:
- 6:$9321 (wrong). Old: The dive goes on through the hole. New: The dive ends here too: state 5 has been set above.
- 6:$969A (wrong). Old: a half sine, so the bird is at the player at phase $80 and back at $100. New: a half sine, 0 at the start, greatest at phase $80, back to 0 at $100. The greatest distance is |dx| + |dy|, so the bird flies beyond the player unless he is straight across or below.
- 6:$9852 (wrong). Old: Landed: 60 frames for the first action. New: Landed. The 60 frames stored here are overwritten by RangeViper_Choose.
- 6:$98AF (wrong). Old: slower forward (0.75), but MoveObject also adds his own X speed. New: slower forward (0.75). MoveObject adds only the vertical speed, because his X speed is always 0.
- 6:$9942 (tightened). Old: (nothing said) New: If the next action is walking, its time also starts with 60; that value meets the test below in the same frame, and a second explosive is thrown at once.
- 6:$9E68 (tightened). Old: (nothing said) New: It has no hit test of its own; only the fragments hurt.
- 6:$9ED0 (tightened). Old: state $F1 = lies and burns down through six frames. New: state $F1 = lies and burns down through frames 0-6.
- 6:$9F91 (wrong). Old: Start position ProbeX/ProbeY is left from the last floor or wall probe. New: It starts at his own position (WorkX/WorkY).
- 6:@Condor (tightened). Old: @Condor STAND=0 LEAVE=1 PASS=2 CRASH=3 DEBRIS=FD EXPLOSION=FE FLASH=FF New: @Condor STAND=0 LEAVE=1 PASS=2 CRASH=3 DEBRIS=FD EXPLOSION=FE BODY_BLAST=FF

### Bank 7

- 7:$A184 (wrong). Old: Hit flash as for the other bosses, not while destroyed or for missiles. New: Hit flash as for the other bosses, in every state except the missiles.
- 7:$A253 (wrong). Old: State 1 of the puff = explosion only. New: ObjState 1; the code of a puff never reads it.
- 7:$A3DA (tightened). Old: Any other hit: the boss flashes for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$A3F2 (wrong). Old: The caller has set X. New: State $10 sets X itself in every frame: position of the machine (slot 0) + 55.
- 7:$A502 (tightened). Old: (nothing said) New: The $80 goes to the claw's own ObjVarB, though ObjVarB of the machine looks intended.
- 7:$A6E3 (tightened). Old: (Boss parade.) New: (deleted)
- 7:$A960 (wrong). Old: Homing_Create | Creates object $30 at the machine's muzzle, flying to the left. New: Homing_Create | Creates object $30 at the machine's muzzle. It faces left, but has no speed at first.
- 7:$A986 (wrong). Old: Straight on for the first 20 frames, then it steers. New: It stands still for the first 20 frames; the first steering gives it speed.
- 7:$A996 (wrong). Old: every nine frames the direction turns by 16/256 of a circle towards the player. New: it stands still for 20 frames, then every nine frames the direction turns by 16/256 of a circle towards the player.
- 7:$A9BE (wrong). Old: Next of three pictures every four frames. New: Counts ObjVarC 0-2 every four frames, but the value is not used: the picture comes from FrameCount.
- 7:$AA3F (wrong). Old: 1 walks towards the player; New: 1 walks to the left;
- 7:$AC96 (wrong). Old: a mere contact (HitSource 0) does nothing. New: a mere contact (HitSource 0) does not flash, though it hurts the player.
- 7:$ACB1 (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$AE16 (wrong). Old: SceneVarEE = level 0-7, grows with every beam and shortens the warning. New: SceneVarEE = level 0-7, grows with every second beam and shortens the warning.
- 7:$AE8A (wrong). Old: Beam_Start | StageVar = line, StageVar+1 = length for the raster split. New: Beam_Start | StageVar = line of the band, StageVar+1 = its X scroll.
- 7:$AEB7 (tightened). Old: Generator destroyed during the warning (type $FF): New: Generator destroyed during the warning (type $80 during the explosion, then $FF):
- 7:$B005 (wrong). Old: the first four also by column & 3. New: 0-3 for columns 0-3, 4-7 for columns 28-31, and 4 and 5 in turn between them.
- 7:$B01B (wrong). Old: BeamPauses | Frames between the start of a beam and the next choice, per level 0-7 (all 75). New: BeamPauses | Frames between the end of a beam and the next choice, per level 0-7 (all 75).
- 7:$B1BB (tightened). Old: (nothing said) New: While he rises no probe is made here; the mask is left from an earlier probe.
- 7:$B255 (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$B29C (tightened). Old: (nothing said) New: It has no hit test of its own, so touching it does not hurt.
- 7:$B5D1 (wrong). Old: slot 0 in state 3, driving to the right; New: slot 0 in state 3, driving to the left;
- 7:$B61D (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$B65C (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$B6B3 (wrong). Old: Bugg_FireMissile | Creates object $28 in state 1 above the hatch. New: Bugg_FireMissile | Creates object $28 in state 1 at the hatch.
- 7:$B9D9 (wrong). Old: X = $132 - layer position, so he moves with the pod, until the layer has reached 0. New: X = $132 - layer position, so he moves with the pod, until the low byte of the layer position is 0 (position $100).
- 7:$B9FA (wrong). Old: The layer has reached 0: New: The low byte of the layer position is 0:
- 7:$BA3E (tightened). Old: Destro_State5 | Bit 0 of ObjFacing is parked while the direction bit is in use (ROR ... ROL). New: Destro_State5 | Bit 0 of ObjFacing = direction of flight (1 = left), bit 7 = side he looks to. ROR brings the direction into bit 7 for MoveForward, ROL puts it back.
- 7:$BAC6 (tightened). Old: sinks with 8/256 per frame to Y = $51. New: sinks, 8/256 faster in every frame, to Y = $51.
- 7:$BE96 (tightened). Old: Muzzle position, and the direction of the figure. New: Position of the figure, 50 pixels right of the pod, and its direction, for DrawSprites of the caller.
- 7:$BF88 (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.
- 7:$BFBB (tightened). Old: Any other hit: flash for three frames. New: Every weapon hit: flash for three frames; body contact does not.

### Bank 8

- 8:$A355 (tightened). Old: (nothing said) New: No code was found that sets StageVar in this fight, so the order seems to be always from the left.
- 8:$A3E0 (wrong). Old: The gun becomes a puff object of its own. New: The gun becomes a large explosion (type $80).
- 8:$A458 (wrong). Old: 0 appears on the throne; 1 jumps away; 2 lands; 3 hovers and throws grenades; New: 0 a snake at the middle of the picture turns into the Commander; 1 he jumps to the upper left into his flying machine; 2 stands there for ten frames; 3 hovers in it and throws grenades;
- 8:$A45F (tightened). Old: (nothing said) New: Grenades and flames (states $10, $11) pass this test too, so while one exists the countdown and the floor speed run more than once per frame.
- 8:$A58B (wrong). Old: Commander_JumpThrone New: Commander_JumpMachine
- 8:$A591 (wrong). Old: ten frames on the floor. New: ten frames standing at the machine.
- 8:$A69C (wrong). Old: ObjVarA, set to 60 by the last hit, counts the fall; then state 6, only drawn. New: ObjVarA is 0 when the fall starts and would need 256 frames. He leaves the screen earlier, so state 6 is not reached this way, only in the parade.
- 8:$A742 (wrong). Old: Commander_FlamesDraw | Third hit record; box 32 x 8, drawn every second frame. New: Commander_FlamesDraw | Box 32 x 8, drawn every second frame. The third hit record is selected, but no hit test follows: the flames hurt nobody.
- 8:$A7A6 (wrong). Old: Commander_DrawThrone | Metasprite 11 at (32, 32). New: Commander_DrawMachine | Metasprite 11, the empty flying machine, at (32, 32).
- 8:$A7B7 (wrong). Old: 0 = armour, which only makes the noise of an armoured target; New: 0 = armour, which only shows an impact puff (contact still hurts the player);
- 8:$A93A (wrong). Old: Items from destroyed enemies are created in state 1 with ObjVarB = $80. New: Items from destroyed enemies are created in state 1 with ObjVarB = $FF.
- 8:$AA48 (tightened). Old: 2 points class, effect from ItemEffectHandlers. New: score class 2 (50 points), effect from ItemEffectHandlers.
- 8:$AC15 (wrong). Old: 3 stands and fires every 20 frames. New: 3 stands and fires: first 20 frames after the landing, then every 120.
- 8:$ACC6 (wrong). Old: After the landing 100 frames for the next state. New: After the landing the counter starts at 100.
- 8:$AD11 (wrong). Old: soldier who jumps over with a somersault when the player comes near. New: soldier who jumps up with a somersault when the player comes near.
- 8:$AD22 (tightened). Old: (nothing said) New: He has no hit test before he stands.
- 8:$ADAC (tightened). Old: 30 or 40 frames. New: 30 frames after the landing, 41 after a shot (40, and state 3 counts once more in the same frame).
- 8:$AF3C (tightened). Old: 90 frames after the landing, 120 between shots. New: 90 frames after the landing, 121 between shots.
- 8:$AF56 (tightened). Old: afterwards 120 frames of pause. New: afterwards 121 frames of pause.
- 8:$AF6E (tightened). Old: back to standing for 120 frames. New: back to standing for 121 frames.
- 8:$AFE9 (tightened). Old: a dive is allowed again (ObjVarB = 0). New: a leap is allowed again (ObjVarB = 0).
- 8:$AFFB (tightened). Old: A dive needs ObjVarB = 0 and the player within 24 pixels in X. New: A leap needs ObjVarB = 0 and the player within 24 pixels in X.
- 8:$B030 (wrong). Old: Stingray_Leap | First part: hump frames from StingrayTurnFrames while ObjVarC is not $FF. New: Stingray_Leap | The hump frames of StingrayTurnFrames are drawn at the start line while ObjVarC is not $FF; the ray itself leaps at the same time.
- 8:$B0D2 (tightened). Old: ObjVarB = 1 forbids another dive until the next turn. New: ObjVarB = 1 forbids another leap until the next turn.
- 8:$B0E0 (wrong). Old: StingrayTurnFrames | Frames of the hump just before it leaps out. New: StingrayTurnFrames | Frames of the hump while it leaps out, and again after it has fallen back.
- 8:$B2F6 (tightened). Old: it appears there 120 frames later. New: it appears there 117 to 119 frames later (ObjVarA starts with the number of the pass, 1-3).
- 8:$B3EB (wrong). Old: homing missile, from a stage list or from Cobra Bugg. New: homing missile, created by Cobra Bugg. It is in no stage list.
- 8:$B5A4 (wrong). Old: Blinks with the player's own CHR bank, because it does not take one of the object CHR slots. New: Drawn through the player's own tile window (PlayerChrBank), in the frames in which the blinking player is not drawn.
- 8:$B5D5 (tightened). Old: (nothing said) New: The Y speed stored here is not used by that type.
- 8:$B994 (wrong). Old: GunshipMuzzleX | Muzzle X per aiming position (index Work0D). New: GunshipMuzzleX | Muzzle X per shot number 0-4.
- 8:$B999 (wrong). Old: GunshipMuzzleY | Muzzle Y per aiming position. New: GunshipMuzzleY | Muzzle Y per shot number 0-4.
- 8:$B9D2 (wrong). Old: the layer starts two screens away and moves left. New: the layer position starts at $200 and falls, so the vehicle enters at the left border and moves right.
- 8:$BC3B (tightened). Old: On the ledge: New: On a floor:
- 8:$BC5F (tightened). Old: one pixel per frame for 90 frames (60 after a shot), then a shot. New: one pixel per frame for 90 frames (61 after a shot), then a shot.
- 8:$BCC1 (tightened). Old: Back to walking for 60 frames. New: Back to walking for 61 frames.
- 8:$BD0B (wrong). Old: SceneVarEE = level 0-7, rises with every attack. New: SceneVarEE = level 0-7, rises with every second attack.
- 8:$BD19 (tightened). Old: Not while it attacks. New: Not while it attacks, except through a falling bomb, which has the same type and counts too.
- 8:$BF17 (tightened). Old: Fang_Hit | Bombs only stop shots. New: Fang_Hit | Bombs only stop shots and hurt on contact; their 3 hit points are not used.

### Other banks and RAM (from the handoff or following from the banks above; these banks were not read in full)

- 9:$AAA1 (wrong). Old: Digger_Stones | Time ObjVarA (0-96) * StoneSpeedX / 256 horizontally; New: Digger_Stones | Horizontally time ObjVarA (0-96) * 2 * speed / 256, where the speed is bits 0-6 of StoneSpeedX;
- 10:$8A16 (wrong). Old: the third print goes to the first page again without the third name in later quests. New: the third name is left out in later quests (Quest not 0). Then the common text is printed once more on the first page.
- 10:$8A21 (tightened). Old: The leader's name is written to both pages ($2271 and $2A71). New: (deleted)
- 10:$8A3C (tightened). Old: (nothing said) New: It is written to both pages ($2271 and $2A71).
- 10:$8D98 (wrong). Old: six members, a blank one, a row of filler characters (read when a choice is taken back). New: six members, an empty entry ($FF only), and 14 blanks (tile $01) that erase a name when a choice is taken back.
- 12:$8869 (wrong). Old: It is the gun the Condor fires in this frame. New: It is the number of the gun to fire + 1; 0 = no shot.
- 12:$8940 (wrong). Old: every second frame a piece of debris, object $20, at a random position, and the body sinks by one line. New: every second frame a small explosion (object $20, state $FF) at a random position, and the body sinks by one line.
- 12:$8949 (wrong). Old: A Condor object with ObjState $FF is a piece of debris at a random place. New: A Condor object with ObjState $FF is a small explosion at a random place.
- 12:$89C0 (tightened). Old: automatic scroll to the end of the map. New: automatic scroll; the last page repeats (page 16 goes back to 15).
- 12:$95F0 (wrong). Old: SplitVar19 tells the interrupt code that it changed. New: SplitVar19, the X scroll of the top band, advances by 1.
- 14:$C6AD (wrong). Old: CheckRowY | SpriteTile flag byte F7: bit 6 = row above or below the screen, bit 7 = column off screen. The status bar starts at line $C0, so nothing is drawn there. New: CheckRowY | LayoutLo holds flags: bit 6 = row above the screen, bit 7 = column off screen. A row at line $C0 or below ends the list, because the status bar starts there.
- 14:$DDCD (wrong). Old: SpawnListInit | The position in the list is the lower right corner: the width and height of the descriptor (bytes 1 and 2) are subtracted from it; byte 14 is the hit points, byte 16 in the third quest (Quest = 2). New: SpawnListInit | Bytes 1 and 2 of the descriptor are subtracted from the position in the list. They are half the box in most descriptors, so the list gives the centre. Byte 14 is the hit points, byte 16 in the third quest (Quest = 2).
- ram:$C2 (wrong). Old: BossTimer | wait counter before a boss starts; used only by objects New: BossTimer | frames left of the hit flash of a boss (3 at each weapon hit); then palette set 0 comes back

## Part B: banks 9, 10, 11 and the data of banks 6-8 (2026-12-15)

| Bank | Routines read in full | With a wrong statement | Only tightened | Range read |
|---|---|---|---|---|
| 9 | 78 of 78 | 13 | 9 | $A000-$BFEF |
| 10 | 85 of 85 | 9 | 5 | $8000-$9FFF |
| 11 | 6 of 6 | 2 | 0 | $A001-$A1BB (the rest is data) |

- Wrong, bank 9: FlameSoldier_Update, CableSoldier_FireHoming, HookSoldier_Update, BladeSoldier_Update, Lancer_Hit, Shadow_Init, Shadow_Update, ShieldSoldier_Update, LaserSoldier_Init, Golobulus_Update, Gripper_Update, Gripper_Draw, Gripper_Hit.
- Wrong, bank 10: StatusScreen, BombWindow, SetWindowSplit, UploadPortrait, ShowProfiles, RunMenu, Opening4, Closing5, Scene5Explosion.
- Wrong, bank 11: ActorWalkWrap, CutsceneFrame.
- Wrong data headers, not in the counts: 10:StatusHpText, 10:StatusSavedVars, and in bank 6 one generated line in all 70 descriptors (see below).
- Found in bank 8 while its tables were checked: BuzzBoar_Update has the directions wrong, which Part A missed. Bank 8 therefore has 13 wrong routines, not 12. A further wrong note is in Fang_Update, already counted.
- Data notes, banks 9 and 10: every table was compared with its bytes and its reader. Bank 11: 205 object lists and the sizes of 27 object index tables were checked by script against the bytes, the portrait tables by their counts.
- Data notes, bank 6 $8000-$8DA6: descriptors, palette sets and metasprites were compared with the bytes and with LoadObjectPalette and DrawSprites. The sprite counts and lengths of all 687 metasprites in banks 5 and 6 were recounted by script; none is wrong.
- Data notes, banks 7 and 8: all 33 and 34 data blocks were compared with the bytes and the reader. None has a wrong header beyond those of Part A; one was tightened. The CHR filler in the PRG banks equals the CHR ROM bytes.
- Not checked: whether the pictures named in the metasprite and portrait notes look as described. Nothing was run; the pass is static.

### Bank 9

- 9:$A133 (wrong). Old: at the last sprite when he faces left New: one step beyond the last sprite when he faces left
- 9:$A192 (tightened). Old: States: 0 waits; New: States: 0 waits 120 frames for a shot (119 after a shot);
- 9:$A1ED (tightened). Old: State 1: 20 frames New: State 1: 21 frames
- 9:$A354 (wrong). Old: Creates the homing shot below the body. New: Creates the homing shot beside the hanging body.
- 9:$A3ED (tightened). Old: 2 right of the position, mirrored 7. New: position + 2, or + 7 when he faces left.
- 9:$A44F (tightened). Old: Argument = facing. New: Argument = facing; it has no effect, because the drawing and the muzzle always use fixed directions.
- 9:$A5D1 (wrong). Old: when the first probe point hits a platform (bit 2 of CollideMask) New: when its box touches a platform (bit 2 of CollideMask) while the upper metatile is free
- 9:$A5E7 (tightened). Old: Offset 6, mirrored: width - 6. New: Offset 6, facing left: width - 6.
- 9:$A619 (wrong). Old: CollideFirst = 1: the upper probe points are free and the first hit is the hook's end. New: CollideFirst = 1: the upper metatile of the hook's box is free. The platform must then be in the lower one, so the hook holds when its top has passed the platform.
- 9:$A6B6 (tightened). Old: 120-149 frames New: 120-150 frames
- 9:$A6C8 (tightened). Old: (nothing said) New: While he rises no probe is made here, and the mask is left from an earlier probe. In the air he has no hit test and is not removed off screen.
- 9:$A74B (tightened). Old: (nothing said) New: If he turns to the player in the same frame in which the time ends, he stays in state 1 with the timer at 0, which means 256 more frames. This happens when he meets a wall or an edge with the player behind him.
- 9:$A794 (wrong). Old: No free slot: back to state 1. New: If no slot is free, SpawnObject returns X = $FF, so the DEC below hits ObjVarC of slot 15 instead of his state: he waits 130 frames without a blade.
- 9:$A7E8 (wrong). Old: state 1 of the soldier waits New: state 3 of the soldier waits
- 9:$AA08 (tightened). Old: Landed: back to running. New: Landed, or hit a ceiling: back to running.
- 9:$AD5C (wrong). Old: means the shield was hit New: means the lance was hit: it hurts on contact and cannot be destroyed
- 9:$AD90 (wrong). Old: repeat his actions 8 and 16 frames later New: repeat his actions 9 and 17 frames later
- 9:$AD90 (tightened). Old: (nothing said) New: The images have 0 hit points, so one weapon hit destroys an image.
- 9:$AE10 (wrong). Old: the images read the bits that are 8 or 16 frames old (bytes +2 and +4) New: the images read the lowest bits of bytes +2 and +4. They get lower slots than the original and run before it in each frame, so these actions are 9 and 17 frames old
- 9:$AE57 (wrong). Old: 8 frames ago New: 9 frames ago
- 9:$AE61 (wrong). Old: 16 frames ago New: 17 frames ago
- 9:$AF30 (tightened). Old: Landed: back to running. New: Landed, or hit a ceiling: back to running.
- 9:$B1DD (wrong). Old: On landing he dies if HitPower, left from the last hit test, has bit 7 set. New: ProbeFloor leaves the probe direction in HitPower: bit 7 set = he moved up. So he bursts when his head meets a ceiling.
- 9:$B208 (wrong). Old: Landed alive: back to running. New: Floor below him: back to running.
- 9:$B2D7 (wrong). Old: a fast thin shot New: a thin shot (2 pixels per frame)
- 9:$B3CC (tightened). Old: 0 off for 120 frames; New: 0 off for 120 frames, though a hit box of 16 pixels stays;
- 9:$B766 (tightened). Old: (later 60), state 1 stops and fires one straight shot. New: (later 61), state 1 stops and fires one straight shot. While he is off the screen he does nothing.
- 9:$B796 (tightened). Old: State 1: 20 frames New: State 1: 21 frames
- 9:$B7B3 (tightened). Old: for 60 frames New: for 61 frames (the 60 is counted up once more below)
- 9:$B829 (wrong). Old: the body collapses in four pictures of 40 frames each; 2 the last picture stays. New: the body collapses in three pictures of 40 frames each; 2 the fourth picture stays.
- 9:$BA5E (tightened). Old: else the grey version New: else without one and with the metasprite 11 numbers higher
- 9:$BB48 (tightened). Old: new target 100-149 New: new target 100-150
- 9:$BD2D (tightened). Old: Length per link 130-179. New: Length per link 130-179 sixteenths of a pixel.
- 9:$BCF7 (wrong). Old: 7 and 8 swing round once and twice; New: 7 swings round by half a turn; 8 turns the hand link twice;
- 9:$BEAF (wrong). Old: 1 drawn in, 2 hand open (can take hold) New: 1 closed hand, 2 open hand (state 2 only; it can take hold)
- 9:$BF0C (tightened). Old: Carry clear when the difference is below 2. New: Carry clear when ObjVarA is at most 2 below or 1 above ObjVarB.
- 9:$BFBD (wrong). Old: nothing can hurt the gripper. New: the links and the closed hand hurt on contact. From state 4 on nothing happens. The gripper cannot be destroyed.
- 9:$BFCC (wrong). Old: The closed hand only makes the noise of armour. New: Links and closed hand: weapons make an impact puff, contact hurts the player.

### Bank 10

- 10:$80D8 (tightened). Old: of the three members in the party New: of the members in the party (PartySize: 3, later 2)
- 10:$8146 (wrong). Old: Keeps the sound pointers and palette in PageBuffer New: Keeps the display state (StatusSavedVars) and the palette in PageBuffer
- 10:$8146 (wrong). Old: Returns with the stage palette and the sound restored New: Returns with the display state and the palette of the stage restored
- 10:$8159 (wrong). Old: StatusSaveSound New: StatusSaveDisplay
- 10:$8159 (wrong). Old: the sound variables to keep New: the zero page variables to keep
- 10:$8402 (wrong). Old: StatusRestoreSound New: StatusRestoreDisplay
- 10:$8260 (wrong). Old: First row: only the picture. Y = offset New: Never reached: ReadSceneRowMasked has already raised WorkY, so it is at least 1 here. Y = offset
- 10:$82FB (wrong). Old: punch on the left, weapon rating on the right. New: punch in the upper tile row, weapon rating in the lower one, both beside the portrait.
- 10:$85E8 (wrong). Old: Labels of the fields, each ended by $FF: hit points, then weapon, jump, punch, weapon power. New: The word STAMINA, label of the hit point bar, ended by $FF.
- 10:$8608 (wrong). Old: Zero page addresses relative to SndPtrLo of the sound variables that the screen saves, ended by 0. New: Zero page addresses of the display state that the screen saves, ended by 0: ChrBank+0 to +2, ScrollX, ScrollY, CtrlShadow, MaskShadow, IrqMode and MapPaletteLo/Hi.
- 10:$863E (wrong). Old: in the lower half of the stage picture New: in the upper half of the stage picture (lines 42 to 107 at full height)
- 10:$8671 (wrong). Old: of the status split to New: of the picture being shown (entry ScrollSet) to
- 10:$86B3 (wrong). Old: while the NMI still has to write it New: until the raster interrupt below the picture has written it
- 10:$8740 (wrong). Old: The sprite palette and the window's own palette and CHR bank. New: Copies the faded sprite palette to DigitText+2, where nothing reads it, and loads the window's own sprite colours.
- 10:$87EF (wrong). Old: Both OAM pages use the normal order of the sprites again (step $C4); music on. New: OamStep $C4 again: the shuffled sprite order used in the stages. Music on.
- 10:$8804 (tightened). Old: through the NMI queue: two tile rows and the attributes. New: through VramFlags: two tile rows (written by the NMI) and the attributes (written by the raster interrupt below the picture).
- 10:$88AB (wrong). Old: first line, line within the tile row, and the name table address shown below the window. New: the blank lines below the window (CutParam8), the lines from there to the next split (DigitText), and the name table address of the picture below (CutParam5/6).
- 10:$8C85 (wrong). Old: lets the NMI copy it to the hidden page. New: lets the raster interrupt IrqSelectUpload copy it to the hidden page. It always copies 16 rows; after the second part (14 rows) the last two fall into the attribute table, which is written afterwards.
- 10:$8CB7 (wrong). Old: Let the NMI copy 16 rows New: Let the interrupt copy 16 rows
- 10:$8E10 (tightened). Old: level / 4 + 1 and level & 3, or a special pair New: the digit level / 4 + 1 and a letter A-D for level & 3, or a special pair
- 10:$8E87 (wrong). Old: The second ScreenOffReset clears the memory used above; picture data stay in video RAM. New: The second ScreenOffReset only resets the scroll copies; the picture stays in video RAM.
- 10:$8E90 (wrong). Old: ScreenOffReset has cleared the palette, so the portrait record is loaded again after the overlay. New: The portrait record is loaded again after the overlay: its CHR banks are copied next, and it sets the palette pointer.
- 10:$8F7F (wrong). Old: Work0E: the same limit for the title picture; it is set back to $FF while a button is held. New: Work0E: a second limit of the same kind, set back to $FF while a button is held. Both callers start with 0, which switches it off.
- 10:$8FA7 (tightened). Old: Any held button gives 480 frames more. New: Any held button sets the limit to 480 frames, also in the continue menu, which starts without one.
- 10:$8FD6 (wrong). Old: Title screen only: two large sprites of the logo. New: Continue menu of mission 6 only (Work0F = 1): the two large sprites that the map picture of this mission shows too.
- 10:$8FF3 (wrong). Old: Second half of the logo. New: Second large sprite.
- 10:$99DD (wrong). Old: Waits 30 frames at the start and then scrolls. New: Waits StageVar frames at the start and then scrolls. SetupScene4 sets StageVar to 30, but then keeps the palette there, so the value is the backdrop colour $21: 33 frames.
- 10:$9C82 (tightened). Old: 20 game frames each New: 20 game frames each (the first 40, because ObjVarB starts at -20)
- 10:$9D4F (wrong). Old: it starts after 256 frames (ObjVarA = 0). New: ObjVarA = 0 would mean 256 frames, but Scene5Aircraft raises ObjState of slot 1 when its speed is down to $10, after about 96 frames, and that starts the explosion.
- 10:$9D76 (wrong). Old: waits ObjVarA frames, then sets SceneVarEF New: waits until Scene5Aircraft raises its state (or ObjVarA frames), then sets SceneVarEF
- 10:$9C3E (tightened). Old: At speed $10 the second object starts. New: At speed $10 the second object starts: the capsule in the opening, the explosion in the closing scene.

### Bank 11

- 11:$A001 (wrong). Old: Keeps the walk counter in $28-$2B, shows frames 1-4, and sets the facing from the buttons. Without left or right the standing pose ($14) is used. New: WalkAnim holds the walking step (bits 0-1) and a timer (bits 3-7): a new step starts at $28 + step and lasts six frames. Shows frames 1-4 and sets the facing from the buttons. Without left or right the frame stays 0, and on the ground WalkAnim is reset to $14.
- 11:$A149 (wrong). Old: copies the sprites to both OAM pages (raster modes can show two sets) and starts a new sprite list. New: copies the finished sprite list and the scroll values to the sets that the NMI shows, and starts a new sprite list.
- 11:$A1BC (tightened). Old: Per member: scene record pointer, CHR bank. New: Per member: pointer to the scene record (in this bank), CHR bank of the first sprite slot.

### Other banks (found from the readers and data above; bank 14 was not read in full)

- 6:$8098-$877B (wrong, generated line in all descriptors). Old: code bank, box width and height. New: code bank, offset subtracted from the spawn position.
- 11, empty object lists (tightened, generated header). Old: Screen every empty screen. New: Used by every empty screen.
- 8:$A023 (wrong). Old: 0 right, 1 left, 2 down, 3 up New: 0 right, 1 down, 2 left, 3 up
- 8:$BD9D (wrong). Old: Back to swinging for FangSwingTimes of the new level. New: Back to swinging for FangSwingTimes of the old level; the new level is worked out after that, so for this swing it only changes the speed.
- 8:$BB94 (tightened). Old: Shot angle per gun position. New: Shot angle per aiming position 0-4 (ObjFacing of the gun).
- 14:$DDB3 (wrong). Old: If an object with the same id exists, or no slot is free, the init routine is left through a double return. New: If an object with the same id exists, the init routine is left through a double return. If no slot is free, it returns with carry set and X = $FF, and the init routine goes on.

## Part C: banks 12 and 13 (2026-12-15)

| Bank | Routines read in full | With a wrong statement | Only tightened | Range read |
|---|---|---|---|---|
| 12 | 70 of 70 | 13 | 6 | $8000-$9FFF (code to $9D82, the rest is data) |
| 13 | 75 of 75 | 12 | 7 | $A166-$BFFF ($A000-$A165 and $BFDF-$BFFF are data) |

- Wrong, bank 12: Svc12_2_SilenceMusic, Svc12_5_MovePlatformSplit, PlayGame, RunDemoStage, BeginStageFrame, EffectLightning (with its branch EffectStage10), UpdateCondorBody, MovePlatformSplit, UploadPlatform, SoundDriver, StepChannel, MoveHorizontal, ApplyPush.
- Wrong, bank 13: EjectFromVehicle, PlayerFlyer, FlyerVertical, PlayerWalker, DrawChanged, PlayerCrawler, CrawlerGround, CrawlerAir, MuzzlePoint, ShotGrenade, Carrier_Init, Carrier_Hit.
- Only tightened, bank 12: GoNextPart, DrawHudNow, BuildHudRow, StepNote, SilenceMusic, UpdateMelee. Bank 13: UpdateCamera, FireWeapon, PShotGun, ApplyShotStep, Carrier_Update, Ambusher_Init, Ambusher_Update.
- Wrong data headers, not in the counts: 12:CondorBodyTiles1, 12:NotePeriods, 12:MeleeDurations. None in bank 13.
- Data notes: the blocks of both banks (62 and 50 with a data header) were compared with their reading routines, the tables also with their bytes. 69 blocks (exit areas, melee sequences, motion lists with their totals, player frame lists) were recounted by script (analysis/scratch/datac.py); none is wrong. Both fillers of bank 13 equal the CHR ROM bytes at the same bank offset.
- Band of stage 10: the raster band at line $90 was described as a status bar. It is the platform of the lift; the status bar is at line $C0 as everywhere. The names were changed with it (list at the end).
- Not checked: whether the pictures look as described. That the three sprite columns of stage 10 continue the shaft walls is an inference. Nothing was run; the pass is static.

### Bank 12

- 12:$8006 (wrong). Old: Service 2: silence all channels, stop the music tempo. New: Service 2: cut the sound of all channels. The streams go on; see SilenceMusic.
- 12:$800F (wrong). Old: Service 5: split position of the stage 10 status bar. New: Service 5: split lines of the lift platform in stage 10.
- 12:$802D (wrong). Old: Mission opening, then team selection (services 4 and 5 of bank 10). Skipped according to ProgressFlags. New: Story of the mission (service 4 of bank 10), skipped when bit 1 of ProgressFlags is set; then always the team selection (service 5).
- 12:$8039 (tightened). Old: Opening may have been skipped; clear the one-time flags. New: The story may have been skipped; clear the one-time flags.
- 12:$81E0 (tightened). Old: A member was defeated or the time ran out. Music is stopped. New: A member was defeated or the time ran out. Music is stopped. Only bit 7 of StageFlags: try the next member; only bit 6: time over; both: the game is over at once, even if other members are left.
- 12:$823A (wrong). Old: Stage loop without player input, spawning or status bar, used for each boss of the ending's parade. New: Stage loop for each boss of the ending's parade: no pause, no entering objects, no player shots and no update of the status bar. UpdatePlayer still runs and reads the pad, but the player is not drawn.
- 12:$832D (wrong). Old: ScrollSet / DoubleBufSet tell the interrupt code which of two value sets is complete. The values are first copied to the set that is shown, then the index is set back to 2 (copy finished). New: ScrollSet / DoubleBufSet tell the interrupt code which of two value sets is complete. The index is 0 while the values are copied, so an interrupt in between still uses the set they come from; then it is set to 2, the finished copy.
- 12:$8478 (wrong). Old: Two flash programs: steps 0-8 and 9-15. In the second half of stage 0 other colours are used (bit 7). New: Two flash programs: steps 0-8 and 9-15. In the second half of stage 0 only the backdrop colour flashes (bit 7).
- 12:$854C (wrong). Old: Stage 10: animated bank 1 and three extra sprites that hide the cut beside the status bar. New: Stage 10: animated bank 1 and three sprite columns at X = 8, 240 and 248. They move with the background and lie over the ends of the lift platform, which is a raster band over the full width (IrqPlatform). Probably they make the shaft walls continue in front of it.
- 12:$8789 (wrong). Old: Scroll mode 1, arena of the Cobra Condor (stage 0). The long body of the aircraft is background: four tile rows that the raster handler IrqCondorBody shows as a separate band with its own scroll position. Sprites (Condor_Update, bank 6) add the rest. StageScript steps: 0 sets up position and split mode, 1 writes an attribute row (in the same frame), 2 the aircraft flies its path, 3 it is beaten: the body sinks and debris falls, 4 the four rows are erased, 5 and later the stage scrolls on. The path is a lying figure eight from the sine table. BossBodyVar holds line and scroll value of the band; split mode 7 needs two sets of them (DoubleBufSet). New: Scroll mode 1, arena of the Cobra Condor (stage 0). The long body of the aircraft is background: four tile rows that the raster handler IrqCondorBody shows as a separate band with its own scroll position. Sprites (Condor_Update, bank 6) add the rest. StageScript steps: 0 sets up position and split mode, 1 writes an attribute row (in the same frame), 2 the aircraft flies its path, 3 it is beaten: the body sinks with small explosions, 4 the four rows are erased, 5 and later the stage scrolls on. The path is a lying figure eight from the sine table. BossBodyVar holds line and scroll value of the band; split mode 7 needs two sets of them (DoubleBufSet).
- 12:$882B (tightened). Old: (no note) New: The scroll value computed in step 0 is replaced by $FF for one frame. Because the next one differs from it, step 2 builds a tile column at once.
- 12:$8869 (tightened). Old: StageVar+1 = 1 at angle $20, 2 at angle $10, otherwise 0. It is the gun the Condor fires in this frame. New: StageVar+1 = 1 at angle $20, 2 at angle $10, otherwise 0. It is the number of the gun to fire + 1; 0 = no shot.
- 12:$8940 (tightened). Old: Step 3 (after the boss is beaten): every second frame a piece of debris, object $20, at a random position, and the body sinks by one line. New: Step 3 (after the boss is beaten): every second frame a small explosion (object $20, state $FF) at a random position, and the body sinks by one line. Without a free object slot it does not sink in that frame.
- 12:$8949 (wrong). Old: Every second frame. A Condor object with ObjState $FF is a piece of debris at a random place. New: Every second frame. A Condor object with ObjState $FF is a small explosion at a random place.
- 12:$89C0 (tightened). Old: Step 5: automatic scroll to the end of the map. New: Step 5: automatic scroll; the last page repeats (page 16 goes back to 15).
- 12:$89D8 (wrong). Old: First tile of the new column by angle position (16 entries); the next three tables give the other rows. New: Upper tile of the new column for each column of the body: index (scroll + 40) / 8, limited to 15. The next three tables give the rows below.
- 12:$8A18 (wrong). Old: Stage 10 (split mode 22): the status bar is displayed at a fixed height while the stage scrolls vertically. Computes the split lines and the video address at which the picture continues after the bar. New: Stage 10 (split mode 22): the platform of the lift is a raster band at the fixed line $90, while the shaft behind it scrolls vertically. Computes the split lines and the video address at which the picture continues below the platform.
- 12:$8A96 (wrong). Old: Writes one part per call of the decoration under the status bar in stage 10: part 0 = attribute row, parts 1-3 = tile rows. Called from the lower split. New: Writes one part per call of the lift platform of stage 10. It is stored behind the four rows of the status bar: part 0 = attribute row, parts 1-3 = tile rows. Called from the lower split.
- 12:$8A9E (tightened). Old: Row 0: second attribute row of the bar (eight zero bytes). Rows 1-3: 32 tiles each. New: Part 0: the attribute row behind that of the status bar (eight zero bytes). Parts 1-3: 32 tiles each, name table rows 4-6 of the same quarter.
- 12:$8B85 (tightened). Old: Three rows of 32 tiles. HudExtraRowData copies eight tiles per pass with fixed offsets 0-7. New: The lift platform: three rows of 32 tiles. PlatformRowData copies eight tiles per pass with fixed offsets 0-7.
- 12:$8CB3 (tightened). Old: Builds and writes all four rows of the status bar while rendering is off. New: Builds and writes all four rows of the status bar while rendering is off; in stage 10 also the lift platform.
- 12:$8D5F (tightened). Old: Two points per tile: full $33, half $34, empty $44; the odd last maximum point uses $46/$54. New: Two points per tile: full $33, half $34, empty $44; an odd last maximum point uses $54 (full) or $46 (empty).
- 12:$8DB1 (tightened). Old: Row 1: weapon level of the active member and bombs planted / needed. New: Row 1: weapon level of the active member, only while the gun is in hand, and bombs planted / needed.
- 12:$8DDF (tightened). Old: Level is shown as points / 4 + 1 plus a tile for the quarter steps; 12 is the maximum and has its own sign. New: The level is shown as the digit points / 4 + 1 and a letter A-D for points modulo 4; 12 points are the maximum and have their own sign.
- 12:$9035 (wrong). Old: Sound driver tick, once per NMI. Does nothing while a sound is being started or when the previous fetch was not completed. Music channels step each time SndTempoSum overflows 150 ($96); SndTempo is added every frame and the loop repeats while the sum is still high, so fast songs may step twice. The effect channel steps every frame. Streams lie in CHR ROM. Each channel asks for the next eight bytes by storing address and bank; the NMI copies them into SndFetch before the next tick. New: Sound driver tick, once per NMI. Does nothing while a sound is being started or when the previous fetch was not completed. SndTempo is added to SndTempoSum every frame. When the byte overflows, the music channels make one step and 150 ($96) is subtracted; the loop repeats while the sum is still 256 or more, so fast songs may step twice. The effect channel steps every frame. Streams lie in CHR ROM. Each channel asks for the next eight bytes by storing address and bank; the NMI copies them into SndFetch before the next tick.
- 12:$904F (tightened). Old: Music speed is SndTempo / 150 steps per frame. After an overflow 150 is subtracted; a result below $6A (106 = 256 - 150) means that the sum wrapped twice, and one more step is made (with carry clear, so 151 is subtracted then). New: Music speed is SndTempo / 150 steps per frame. After an overflow 150 is subtracted; a result below $6A (106 = 256 - 150) means that the sum was still 256 or more, and one more step is made (with carry clear, so 151 is subtracted then).
- 12:$9172 (wrong). Old: Pulse channels: switch the hardware sweep off ($08) before a new note; pulse 2 only while no effect uses it. New: Pulse channels: switch the hardware sweep off ($08) before a new note; for the music on pulse 2 only while no effect is playing, on whichever channel.
- 12:$922A (tightened). Old: Control commands after the note: $FC return, $FD loop twice, $FE loop n times, $FF call. New: Control commands after the note: $FC return, $FD loop twice, $FE loop n times, $FF call. Each time the byte behind the command in the fetched block is tested next, even when the command has moved the stream position.
- 12:$92D9 (tightened). Old: Tempo sum $FF and all envelopes in the cut state. New: Cuts all envelopes, so every channel is silent until its next note. Nothing stops the streams; the tempo sum $FF even causes a music step in the next frame. Called only at the start of the program.
- 12:$9397 (wrong). Old: APU timer values, low byte first: 72 semitones from C2 to B7 as the pulse channels sound them (the triangle is an octave lower), then one more value, A1. New: APU timer values, low byte first: 72 semitones from C2 to B7 as the pulse channels sound them (the triangle is an octave lower), then a value $081A. Its bit 11 does not reach the 11-bit timer, so it would sound as C8.
- 12:$95F0 (wrong). Old: Background scroll position SplitVar16/17 advances by 4; SplitVar19 tells the interrupt code that it changed. New: Background scroll position SplitVar16/17 advances by 4; SplitVar19, the X scroll of the top band, advances by 1.
- 12:$97B8 (wrong). Old: Members hold on to a wall of terrain type 3 when its top metatile is within three pixels of a 16-pixel line. New: Members hold on to a wall of terrain type 3: the metatile beside the head must be of that type, and the head within three pixels below a 16-pixel line of the world.
- 12:$97C4 (tightened). Old: Only within three pixels below a 16-pixel line of the world. New: World Y of the head modulo 16 must be 0, 1 or 2.
- 12:$9B30 (tightened). Old: Changing the stance during the attack cancels it. New: (note removed)
- 12:$9BA5 (tightened). Old: End of the list: the attack is over, only bit 5 stays. New: End of the blow ($80 or $FF): the attack is over, only bit 5 stays.
- 12:$9C9C (wrong). Old: Frame time per member, in the upper three bits ($A0 = 5 frames, $40 = 2 frames). New: Frame time per member, in the upper three bits: $A0 = 6 frames per picture, $40 = 3. The first picture of a blow has one frame less.

### Bank 13

- 13:$A166 (wrong). Old: The vehicle is lost or left (or the changed form has run out): the driver becomes the active member again with 120 frames of invulnerability. Select is cleared from PlayerPad so that it does not act twice. Music returns to the stage music unless the form was KIND_CHANGED. New: The vehicle is lost or left (or the changed form has run out): the driver becomes the active member again with 120 frames of invulnerability. Select is cleared from PlayerPad, so a Select that is still held counts as a new press again in the next frame: PlayerMember toggles the gun in this frame and back in the next. Music returns to the stage music unless the form was KIND_CHANGED.
- 13:$A175 (tightened). Old: (no note) New: The state stored by the Leave routines is replaced by PST_GROUND here. Without a floor the ledge test of MoveVerticalPlayer then starts the fall with speed 0, so their upward speed and JumpTimer have no effect.
- 13:$A18E (wrong). Old: KIND_FLYER. Select, or losing all armour, leaves the vehicle: it stays behind as object type 0 in state $40 with its speed, and the driver jumps out. New: KIND_FLYER. Select, or losing all armour, leaves the vehicle: it stays behind as object type 0 in state $40 with its vertical speed, and the driver drops out of it.
- 13:$A19F (wrong). Old: Object type 0 takes over position, speed and facing in state $40 (abandoned). New: Object type 0 takes over position, vertical speed and facing in state $40 (abandoned).
- 13:$A1C4 (wrong). Old: The player falls out with vertical speed 0. New: State DROP and upward speed 1 for the driver; EjectFromVehicle and the ledge test replace both.
- 13:$A1D0 (wrong). Old: The driver jumps out with -1 pixel per frame, 8 pixels higher and 4 to the right. New: The driver starts 8 pixels higher and 4 further right.
- 13:$A2CA (tightened). Old: A accelerates upwards ($28/256), gravity is $14/256; speed limits about 2 pixels. Landing sets PST_GROUND and AttackStep 20. New: A accelerates upwards ($28/256), gravity is $14/256; speed limits about 2 pixels. Landing sets PST_GROUND and AttackStep 20, which no vehicle code reads.
- 13:$A33F (wrong). Old: Picture of the driver: frame 6 while JumpTimer runs, then 7. New: Chooses picture 6 while JumpTimer runs, then 7, as for a member. DrawFlyer does not use it.
- 13:$A3DE (wrong). Old: The driver starts 8 pixels further down and to the right, with upward speed 1. New: The driver starts 8 pixels further down and to the right. State and upward speed are replaced as in LeaveFlyer.
- 13:$A4F8 (wrong). Old: The pictures are stored facing left. New: The pictures are stored facing right, like those of the members.
- 13:$A527 (wrong). Old: Object type 2 in state $10. The driver leaves with a jump (state JUMP, 20 frames). New: Object type 2 in state $10.
- 13:$A542 (wrong). Old: The driver jumps out, 8 pixels higher. New: The driver starts 8 pixels higher. State JUMP, 20 frames and upward speed 1 are stored, but EjectFromVehicle and the ledge test replace them: he drops.
- 13:$A587 (wrong). Old: On the ground it drives in four directions (climbing walls of open background); A jumps if there is room above, and Down + A or a missing floor lets it fall. New: While it touches a surface (PST_GROUND) it drives in four directions, also on walls and ceilings. A: without a floor below it lets go and falls; on a floor it jumps if there is room above, and Down + A drops through a platform.
- 13:$A767 (wrong). Old: Jumping or falling: horizontal control, then the same rising and falling rules as for members. New: Jumping or falling: horizontal control, then rising and falling with the speeds of the members. Unlike them it sticks to walls and, while rising, to the ceiling.
- 13:$A7DC (wrong). Old: Frame 5 in the air; then the ceiling test. New: Picture 5 is stored, but DrawCrawler does not use it. Then the ceiling test.
- 13:$A7F4 (tightened). Old: It also sticks to the ceiling. New: It also sticks to the ceiling; while rising, platforms and terrain type 5 hold it too.
- 13:$A806 (tightened). Old: (no note) New: Only state FALL falls. With any other state the routine ends by drawing the crawler.
- 13:$A8B1 (tightened). Old: Turns player movement into camera movement. The player may move inside the window CamEdgeLeft/Right/Top/Bottom; beyond it the player is held and CameraDX/CameraDY get the difference, limited at the map ends. Then the automatic scroll modes are handled. New: Turns player movement into camera movement. The player may move inside the window CamEdgeLeft/Right/Top/Bottom; beyond it the player is held and CameraDX/CameraDY get the difference, limited at the map ends. Then the automatic scroll modes are handled. While ControlMode is not 0 nothing of this happens, so automatic scrolling stops too.
- 13:$A8DE (tightened). Old: Right of the window: hold the player at the edge and move the camera by the difference. MapRowStride is twice the number of screens per row, so (page + 1) * 2 reaching it means that the camera has passed the last screen; the overshoot Temp10 (low byte) goes back from the camera to the player. New: Right of the window: hold the player at the edge and move the camera by the difference. MapRowStride is twice the number of screens per row, so (page + 1) * 2 reaching it means that the camera has reached the last screen; the overshoot Temp10 (low byte) goes back from the camera to the player.
- 13:$AAB1 (tightened). Old: Mode 12: a lift going down. It stays at line $90 of the screen (the top of the player at $70, see ProbeFloorDir) while the camera moves down by $90/256 pixel per frame, so the scenery moves up. If the player is squeezed at the top of the screen the member is lost. New: Mode 12: a lift going down. It stays at line $90 of the screen (the top of the player at $70, see ProbeFloorDir) while the camera moves down by $90/256 pixel per frame, so the scenery moves up. It stops when bit 5 of ScrollLocks is set. If the player is squeezed at the top of the screen the member is lost.
- 13:$AC95 (tightened). Old: Creates the shots for one press according to PlayerKind. Nothing in state PST_CARRIED or while changed. New: Creates the shots of one volley according to PlayerKind. Nothing in state PST_CARRIED or while changed.
- 13:$AE50 (wrong). Old: X = 2: crouching, 1: looking up (see the caller). New: X = PlayerState: 2 crouching, 1 looking up.
- 13:$B01A (tightened). Old: Straight or spreading gun shot: step along the motion list GunPaths, stop at walls. Kinds 5 and 3 have animated sprites, the rest small bullets. New: Straight or spreading gun shot: step along the motion list GunPaths, stop at walls. Kinds 5 and 3 have animated sprites, kind 4 a small bullet with two pictures, kind 0 one fixed picture for horizontal and one for vertical shots.
- 13:$B0BC (tightened). Old: All other guns: the small bullet, two pictures in turn. New: Kind 4: the small bullet, two pictures in turn.
- 13:$B501 (tightened). Old: Adds the step according to the direction bits (swap for vertical, negate for left and up); removes the shot at the left edge. New: Adds the step according to the direction bits (swap for vertical, negate for left and up); removes the shot when X is below 8, at the left edge or after a wrap at the right edge.
- 13:$B6B6 (wrong). Old: Four fragments move apart; ShotVelXHi is the radius, 3 pixels more per frame, up to 15. New: Four fragments move apart; ShotVelXHi is the radius, 3 pixels more per frame: 0, 3, 6, 9 and 12.
- 13:$BB96 (wrong). Old: Object 8: carrier that rides on the second layer and throws an enemy onto the track. Created only when it enters at the right side or is in view at the start of the stage. New: Object 8: carrier that rides on the second layer and throws bombs onto the track. Created only when it enters at the right side or is in view at the start of the stage.
- 13:$BBB2 (tightened). Old: States 0 waiting 240 frames, 1 throwing animation, 8 thrown object rising into the distance, 9 falling onto the track, $0A explosion. New: States 0 waiting 240 frames, 1 throwing animation, 8 thrown bomb rising into the distance, 9 falling onto the track, $0A explosion.
- 13:$BC17 (tightened). Old: With frame 3 the thrown object is created; its horizontal speed is a fraction of the distance to the player. New: With frame 3 the thrown object is created; its horizontal speed is the distance to the player / 8, in 1/64 pixel per frame.
- 13:$BCDD (tightened). Old: Top reached: the object returns above the screen (Y = -64) at the stored X and falls. New: Top reached: the object returns above the screen (Y = -64) 4 pixels left of the stored X and falls.
- 13:$BDB5 (wrong). Old: The falling bomb (state 9) can be destroyed, the rest only stops shots. New: Only the falling bomb (state 9) and the explosion have a hit test. The bomb can be destroyed; the explosion only stops shots, but hurts on contact. The carrier and the rising bomb cannot be hit.
- 13:$BE88 (tightened). Old: Object $40: jumping soldier that lies in wait. New: Object $40: soldier who lies in wait and leaps down.
- 13:$BE8E (tightened). Old: States 0 wait until the player is within 60 pixels, 1 jump out, 2 pause of 60 frames, 3 throw (a grenade object in state $10 is created in frame 14), then back to 2. New: States 0 wait until the player is within 60 pixels, 1 leap forward (no upward speed, so he falls at once), 2 pause of 60 frames, 3 throw (a grenade object in state $10 is created in frame 14), then back to 2.

### Other banks and RAM (found from the routines above; banks 14 and 15 were not read in full)

- 15:$FD8C (wrong). Old: Mode 22: stage 10, where the status bar is inserted at a moving line. Latches the buffer that is ready. New: Mode 22: stage 10, where the platform of the lift is a band at line $90. Latches the buffer that is ready.
- 15:$FDB7 (wrong). Old: Mode 22: every sprite bank except $3F (item tiles) is replaced by $3E during the bar, then the picture continues after blank lines. New: Mode 22: shows the lift platform, name table rows 4-6 of the quarter PlatformPage, for 21 lines. Every sprite bank except $3F (item tiles) is replaced by the empty bank $3E meanwhile, so other sprites do not appear over it. After blank lines the picture continues.
- CHR stream 1E24:034E (wrong). Old: Climbing scroll mode and status bar at the top; the player drops into the picture with speed 3. New: Going down on the lift: scroll mode 12, and the platform as a raster band; the player drops into the picture with speed 3.
- RAM $4010 (tightened). Old: cleared: samples are never used New: cleared when an effect starts: samples are never used. The volume of a music channel that an effect replaces is written here too
- RAM $722 (wrong). Old: second half of the status bar address in mode 22 New: high address byte of the name table quarter that holds the finished lift platform (stage 10)
- RAM $723 (wrong). Old: extra graphics rows below the status bar (stage 10); bit 7 = done New: part of the lift platform to upload next (stage 10): 0 attributes, 1-3 tile rows; bit 7 = done
- RAM $72E (wrong). Old: bit 0 keep ammunition and bomb progress (continuing, or a fixed password), bit 1 skip the mission opening New: bit 0 keep ammunition and bomb progress (continuing, or a fixed password), bit 1 skip the story of the mission
- constant PST_DROP $05 (tightened). Old: walked off a ledge, dropped through a platform, or left a vehicle New: walked off a ledge or dropped through a platform

### Renamed (because of the stage 10 band, except the first one and SCROLL_CLIMB)

- 12:$8072 PlayStageMusic -> ShowMissionOpening
- 12:$800F Svc12_5_MoveHudSplit -> Svc12_5_MovePlatformSplit
- 12:$8A18 MoveHudSplit -> MovePlatformSplit
- 12:$8A7C HudSplitAddress -> PlatformSplitAddress
- 12:$8A96 UploadHudExtra -> UploadPlatform
- 12:$8A9C HudExtraStart -> PlatformStart
- 12:$8ACB HudExtraRowData -> PlatformRowData
- 12:$8AE1 HudExtraTiles -> PlatformTiles
- 12:$8B19 HudExtraNext -> PlatformNext
- 12:$8B2A HudExtraStore -> PlatformStore
- 12:$8B2E DrawHudExtraNow -> DrawPlatformNow
- 12:$8B34 HudExtraNowStart -> PlatformNowStart
- 12:$8B49 HudExtraNowAttr -> PlatformNowAttr
- 12:$8B52 HudExtraNowRow -> PlatformNowRow
- 12:$8B66 HudExtraNowTile -> PlatformNowTile
- 12:$8B70 HudExtraNowNext -> PlatformNowNext
- 12:$8B81 HudExtraNowStore -> PlatformNowStore
- 12:$8B85 HudExtraTileRows -> PlatformTileRows
- 12:$8CD4 DrawHudExtraLoop -> DrawPlatformLoop
- 15:$FD8C HudTopSetup -> PlatformSplitSetup
- 15:$FDB7 IrqHudTop -> IrqPlatform
- 15:$FDCB HudTopDelay -> PlatformSplitDelay
- 15:$FDDC HudTopBanks -> PlatformSplitBanks
- 15:$FDEB HudTopNextBank -> PlatformSplitNextBank
- 15:$FDF6 HudTopBlank -> PlatformSplitBlank
- 15:$FE02 HudTopDelay2 -> PlatformSplitDelay2
- 15:$FE0C HudTopResume -> PlatformSplitResume
- 15:$FE2C HudTopDone -> PlatformSplitDone
- 15:$FE32 IrqHudTopSprites -> IrqPlatformSprites
- RAM $722 HudPageAlt -> PlatformPage
- RAM $723 HudExtraRow -> PlatformRow
- constants MOVE_HUD_SPLIT -> MOVE_PLATFORM_SPLIT, SPLIT_HUD_TOP -> SPLIT_PLATFORM
- constant SCROLL_CLIMB -> SCROLL_LIFT (the lift goes down)
- 5: sprites Stage10Aircraft -> Stage10Edges (the three columns over the platform ends)

## Part D: banks 14 and 15, the RAM overlays (2026-12-15)

| Bank | Routines read in full | With a wrong statement | Only tightened | Range read |
|---|---|---|---|---|
| 14 | 142 of 142 | 12 | 9 | $C000-$DFFF |
| 15 | 134 of 134 | 28 | 6 | $E000-$FFFF |
| overlays | 24 of 24 overlays | 3 | 0 | CHR stream $0010-$32B8 (all overlay code and its tables) |

- Wrong, bank 14: BeginSprites, DrawSprites, DrawSpriteList, ScrollLayerAuto, ScrollAltMap, StageScriptSwing, BuildCameraColumn, BuildPartColumn, BuildColumnTiles, ProbeColumn, DrawScene, MoveVertical.
- Wrong, bank 15: HurtPlayer, StartStageScreen, UpdateBigExplosion, Nmi, SetFrameScroll, IrqWindowTop, IrqWindowOpen, IrqWindowHud, SelectAttributes, CondorBodySetup, IrqCondorBody, IrqArenaSplit, ThreeBandSetupA, IrqThreeBandA, ThreeBandSetupB, IrqThreeBandB, IrqLiftSplit, GroundSplitSetup, IrqGroundSplit, FixedFloorSetup, IrqFixedFloor, TwinArenaSetup, IrqTwinArena, IrqTileSwap, IrqTwoLayer, IrqThreeLayer, IrqCaveScene, IrqDuneScene. Most of the raster ones only had line numbers or heights that were 1 to 3 lines off.
- Wrong, overlays: OverlayStory (0010), OverlayShowPassword (2579), OverlayPasswordInput (1133, the note on its result in chr.txt).
- Only tightened, bank 14: ScreenOn, Multiply8, DrawOneSprite, RowPartlyAbove, BuildRowTiles, ReadSceneRowMasked, LoadFromChrStream, FireStraightShot, AimAtPlayer. Bank 15: HitTestList, HitTestBox, DespawnOrSkipOffScreen, SpawnEnteringObjects, IrqStatusBottom, PictureSplitSetup.
- Wrong data headers, not in the counts: 15:StartPlayerColors, 15:BossFlashPalettes, 15:InternalHeader, 0:UnusedPaletteSet, and one generated line for the stage palettes of banks 0 and 2 (five headers). Also the generated text on the metasprite format of bank 5 and the header of the CHR stream (two statements). None in bank 14 and none inside the overlays.
- Routines of banks 14 and 15 that Parts A-C had already corrected (14:$C6AD, 14:$DDB3, 14:$DDCD, 15:$FD8C, 15:$FDB7) were read again and hold. They are not counted as wrong here.
- Data notes: all blocks of banks 14 and 15 (8 and 22 with a data header) and the tables and texts of the overlays were compared with bytes and readers, partly by script (analysis/scratch/partd/datad.py); so were the remaining notes of banks 0-5, chr.txt and ram.txt. Blocks named by script in banks 0-5 were checked for size, pointers and leftovers, not byte by byte.
- Raster lines follow one rule: with latch L set in vertical blanking the IRQ comes in line L - 1; scroll writes act from line L + 1 on, mask and CHR bank writes during line L; a later latch N gives the next IRQ N + 1 lines later. This is derived from the code and the usual MMC3 behaviour; it was not measured.
- Not checked: whether the pictures look as described, and the exact line of a raster effect in an emulator. Nothing was run; the pass is static.

### Bank 14

- 14:$C227 (tightened). Old: then waits a frame. New: then requests a frame with WaitFrame; the NMI of that frame writes the mask.
- 14:$C4D5 (tightened). Old: Round for bit 0; the same four instructions follow for bits 1-7. New: Round for bit 0; the same round follows for bits 1-7.
- 14:$C526 (wrong). Old: When OamStep is 4 the list is filled upwards from entry 0. Otherwise the start moves by $4C every frame and each following sprite New: When OamStep is 4 the list is filled upwards from entry 0; OamStart = 1 is never met, so a 65th sprite would overwrite the first. Otherwise the list starts $4C bytes behind the place where the previous frame stopped, and each following sprite
- 14:$C574 (tightened). Old: OamStart = index of the last entry before the list would meet its own start again: start + 60, because the entries step back by 60 (add $C4). New: OamStart = index of the 64th and last entry, start + 60, because the entries step back by 60 (add $C4).
- 14:$C5A4 (tightened). Old: Full test: the index has come round to OamStart (OamWrapped counts), and then to 0. New: Full test: OamWrapped counts when the index reaches OamStart, the last entry; from then on the list is full as soon as the index is 0. Until then the first sprites are overwritten.
- 14:$C620 (wrong). Old: odd = draw tile (code >> 1) and step 8 pixels New: odd = draw the 8 x 16 tile pair code - 1 (the set bit 0 selects the pattern table at $1000) and step 8 pixels
- 14:$C634 (wrong). Old: Common part of the four entry points. In: Temp10 = metasprite number. New: Common part of the six entry points above. In: Temp10 = metasprite number, LayoutHi = attribute bits to change.
- 14:$C6C7 (tightened). Old: It would have accepted sprites that are partly above the screen. New: It would not have hidden rows that start 1 to 64 lines above the screen.
- 14:$C704 (wrong). Old: The list is full when the index has returned to its start. New: Same test for a full list as in DrawOneSprite: OamStart was reached, then index 0.
- 14:$C75A (wrong). Old: The carry from the test is clear after ROL, so this gives code AND $FE (8 x 16 tile number) + tile window. New: ROL brings the shifted-out bit 0 back, so this gives the odd code + tile window. Bit 0 of an 8 x 16 sprite selects the pattern table at $1000.
- 14:$C87D (tightened). Old: the second layer moves by AutoScrollHi pixels per frame in addition to the normal scroll, and its attributes are updated too. New: the main layer scrolls with the camera, the second layer moves by AutoScrollHi pixels per frame whatever the camera does. Its attributes are updated too.
- 14:$C8C8 (wrong). Old: The new column lies 256 + 8 pixels to the right of the layer position, or 8 pixels when moving left. New: The new column lies 256 pixels to the right of the layer position, or 8 pixels when moving left.
- 14:$C9E8 (wrong). Old: number of tiles of the column, number of half metatiles to build, attribute blocks to update (0 = none). New: number of tiles to upload, end index for BuildColumnTiles, number of metatiles whose attributes are updated (0 = none).
- 14:$CA41 (wrong). Old: drawn row by row, opens, and then swings. New: drawn row by row, rises, and then swings.
- 14:$CA41 (tightened). Old: raises the split line (SplitVar13) until 16 lines remain; New: raises the part: its split line SplitVar13 goes up to line 16;
- 14:$CCEE (wrong). Old: Build 27 half metatiles and ask New: Build the 26 tiles (end index 27, because entry 0 is spare) and ask
- 14:$CD01 (wrong). Old: Work0F = number of metatile halves to generate. New: Work0F = end index for BuildColumnTiles, number of tiles to build + 1. Modes 2 and 11 pass 12 for 14 rows, so entries 13 and 14 are old ones (vertical scrolling is locked in both stages); those rows lie behind the status bar.
- 14:$CE5F (wrong). Old: In: A = number of half metatiles, Y = first index, New: In: Y = first index, A = number of entries from there on: the tiles wanted + 1, because the first tile is entry Y + 1 (entry Y is a spare one, see ColumnHalf). Also
- 14:$CE69 (tightened). Old: (nothing said) New: The window column computed here is not used: FindMetatileDraw loads A anew.
- 14:$D0AA (tightened). Old: Works like BuildColumnTiles, but along X. New: Works like BuildColumnTiles, but along X. It can write two bytes behind ColumnTiles, $0706 and SpawnArg0.
- 14:$D0C8 (tightened). Old: (no note) New: TestFlag for BreakableTest as in BuildColumnTiles: bit 0 set = the metatiles are new. The start value is the other way round, because rows are built at camera + 200 or + 0 and columns at camera + 256 or + 8.
- 14:$D364 (wrong). Old: wall clinging and ledge tests need them. New: the wall test for clinging reads CollideFirst. Nothing reads CollideLast.
- 14:$D9D0 (wrong). Old: Rendering must be off. PrepareSceneDraw must run first. New: Switches rendering off itself. PrepareSceneDraw must run first.
- 14:$DA5C (tightened). Old: (first nine columns only). New: (first nine columns only). The store at SceneTiles still runs and leaves meaningless values in the attribute buffer.
- 14:$DC20 (tightened). Old: TileDefLo/Hi = length low byte and pages (a low byte of 0 means 256). New: TileDefHi = number of blocks; the first has TileDefLo bytes (0 means 256), the others 256.
- 14:$DCDD (tightened). Old: Nothing happens if New: ShotState gets the slot number of the object; that shot type never reads it. Nothing happens if
- 14:$DEA7 (tightened). Old: (see DistanceXToPlayer and DistanceYToPlayer). New: (see DistanceXToPlayer and DistanceYToPlayer). Afterwards TestFlag tells only the side in Y.
- 14:$DFF8 (wrong). Old: The instruction at its start spans New: Its fifth instruction spans

### Bank 15

- 15:$E13C (tightened). Old: Out: HitFound; the handler has already run. New: Out: HitFound; the handler has already run. A box that is completely off the screen leaves HitFound as it was (see HitTestBox), so an old hit can end the list too early.
- 15:$E1B4 (tightened). Old: The box is first clipped to the visible 256 x 192 area. New: The box is first clipped to the visible 256 x 192 area. If no part of it lies in the 256 x 256 pixels from the top left corner of the screen on, the test ends at once, before HitFound is cleared.
- 15:$E40C (wrong). Old: and, unless the source is terrain, a knock-back away from the object. New: and a knock-back away from the object, except for damage by terrain and while he holds on to a wall.
- 15:$E7F2 (tightened). Old: Removes a far object. If the object stays New: Removes a far object and returns normally with carry set; the caller has to test that itself. If the object stays
- 15:$E8CA (wrong). Old: 13 colours for the background, then six bytes from offset 12 on for two enemy groups. New: 13 colours for the background.
- 15:$E8D2 (wrong). Old: Two enemy colour groups. New: Enemy colours, groups 6 and 7: bytes 13-17 of the map palette. The copy starts one byte too early, at byte 12, which goes to the last colour of group 5 and is replaced below. The last colour of group 7 is not copied and stays black.
- 15:$E8E1 (wrong). Old: Player colours: first the default, then those of the member. New: Group 5 gets the same three colours in every stage, group 4 those of the member.
- 15:$EA02 (wrong). Old: and the object may leave an item container. New: and the object may leave an item.
- 15:$EB1B (tightened). Old: Strip of 32 pixels left of the screen. New: Left strip: from new camera X - $20 to old camera X - $21.
- 15:$EE7B (wrong). Old: Colours put into PalettePlayer at stage start. New: Colours of sprite group 5 at stage start: white, crimson, black.
- 15:$EE7E (tightened). Old: per player kind for LoadPaletteSet. New: for LoadPaletteSet, one per team member; all change sprite group 4.
- 15:$EEB6 (wrong). Old: and group 5 (shots, effects) to its usual red and blue. New: and group 5 (shots, effects) to pale blue, blue and black.
- 15:$EF46 (wrong). Old: bit 5 = switch rendering off and do nothing else; New: bit 5 = switch rendering off, no uploads;
- 15:$EF46 (wrong). Old: raster split setup. Then bank registers, sound driver, frame counters and joypads. New: raster split setup, CHR bank registers. In all three cases the sound driver, frame counters and joypads follow.
- 15:$F21A (wrong). Old: $14 uses SplitVar19 if it is not 0. New: $14 shows SplitVar19.
- 15:$F4C0 (tightened). Old: CutParam8 = $FF marks them as done. New: CutParam8 = $FF marks them as done. At the end the sprites are switched on again, the background stays off.
- 15:$F555 (wrong). Old: the window contents start 9 lines later. New: the window contents start 10 lines later.
- 15:$F59B (wrong). Old: the height is CutParam7. New: the height is CutParam7 + 1 lines.
- 15:$F63D (wrong). Old: Its height, $88 - CutParam7 lines, New: Its height, $89 - CutParam7 lines,
- 15:$F719 (wrong). Old: sets the border colour address and ends New: sets the PPU address back to $0000 (by way of $3F00) and ends
- 15:$F914 (wrong). Old: Band at line $47 or lower: it is cut short at the bottom, New: Distance $47 or more, that is the band starts at line $78 or lower: it is cut at the bottom by the stage,
- 15:$F97E (wrong). Old: No blank gap when the band reaches line $47: skip its step. New: No blank gap when the band reaches down to the stage: skip its step.
- 15:$FA19 (wrong). Old: blank line, the moving part with scroll SplitVar0F and mask SplitVar17, blank line, floor, status bar. New: two blank lines, the moving part with scroll SplitVar0F and mask SplitVar17, five blank lines, the floor without sprites, status bar.
- 15:$FAAD (wrong). Old: lines 32-158. New: lines 33-159.
- 15:$FAB7 (wrong). Old: First line: layer scroll SplitVar16 for 126 lines, then scroll 0 for about 32 lines, New: First step: layer scroll SplitVar16 for 127 lines, then scroll 0 for the rest of the stage picture,
- 15:$FAEC (wrong). Old: from line 127 for 48 lines. New: from line 128 for 48 lines.
- 15:$FAF6 (wrong). Old: The same with bands of 47 and 15 lines. New: The same with bands of 48 and 16 lines.
- 15:$FB3E (wrong). Old: First line: layer scroll SplitVar16 for 15 lines, then scroll 0 for SplitVar17 lines. The delay loop places the write outside the visible part of the line. New: First step: layer scroll SplitVar16 for 16 lines, then scroll 0 for SplitVar17 + 1 lines. The delay loop at the end comes after the scroll writes and changes nothing on the screen; probably a leftover.
- 15:$FB7D (wrong). Old: ground from line 158 scrolls. New: ground from line 159 scrolls.
- 15:$FB87 (wrong). Old: for the last 32 lines above the status bar. New: for the last 33 lines above the status bar.
- 15:$FBA6 (wrong). Old: fixed floor from line 159 with New: fixed floor from line 160 with
- 15:$FBA9 (wrong). Old: for the last 31 lines, New: for the last 32 lines,
- 15:$FBD4 (wrong). Old: like mode 9, with double-buffered parameters. New: like mode 9; the copies for this frame go to SplitVar1A and SplitVar16.
- 15:$FBE7 (wrong). Old: Same steps as IrqArenaSplit, other CHR bank and the stage scroll for the floor. New: Same steps as IrqArenaSplit with these differences: the moving part keeps its CHR bank, the five lines before the floor are not switched off, and the floor has CHR bank $60, the scroll of the shown value set, and sprites.
- 15:$FC79 (wrong). Old: for the last 14 lines before the status bar. New: for the last 16 lines before the status bar.
- 15:$FCA5 (wrong). Old: from line 47 scroll SplitVar11, from line 95 scroll SplitVar0D. New: from line 48 scroll SplitVar11, from line 97 scroll SplitVar0D.
- 15:$FCDB (tightened). Old: Modes 19: New: Mode 19:
- 15:$FD0B (wrong). Old: from line 47 scroll SplitVar11 New: from line 48 scroll SplitVar11
- 15:$FEED (wrong). Old: are shown again every 16 or 17 lines, which repeats a floor pattern. New: are shown again every 17 lines, five times, which repeats a floor pattern. Sprites are off from there on.
- 15:$FF72 (wrong). Old: Switches to bank $4C, then repeats a 16-line strip of the nametable ($2300, then $2340) down the screen. New: Switches to bank $4C; 79 lines later it shows the name table from $2300 (tile row 24) for 17 lines, then six times the strip from $2340 (row 26), started again every 17 lines.
- 15:$FFE0 (wrong). Old: followed by the cartridge header block used by the publisher's tools. New: followed by ten bytes in the form of the usual NES cartridge header (checksums, sizes, maker and title length). The game does not read them.

### Overlays and the CHR stream

- CHR stream 0010:0433 (wrong). Old: IrqStep bit 7 tells that the raster handler has finished the picture. New: IrqStep bit 7 tells that the raster handlers have already used the two parameters in this frame.
- CHR stream 2579:032D (wrong). Old: 8 x 2 letters of 8 x 16 pixels built from 16 columns at row 8; New: eight letters of 16 x 16 pixels built from 16 columns at row 8;
- CHR ROM 3A800 (wrong). Old: (see LoadFromChrStream and StreamToRam in bank 14) New: (see LoadFromChrStream and ChrStreamRead in bank 14)
- CHR ROM 3A800 (wrong). Old: or (boss names) before New: or (staff credits) before
- CHR ROM 3A810 (tightened). Old: In mission 5 this is skipped, because Hawk New: In mission 5 this is skipped, probably because Hawk
- CHR ROM 3B933 (wrong). Old: Result in Work30: 0 accepted, $FF left with B. New: Result in Work30: 0-4 accepted (the number of a fixed password, 0 for a normal one), $FF left with B.

### Other banks and RAM

- 12:$87B9 (tightened). Old: BossBodyVar (line of the body) New: BossBodyVar (position of the body; its band starts at line 49 + this value)
- 0:$910B (wrong). Old: The palette loader copies 19 bytes from $90F8, so it stops just before them. New: The palette loader reads only 18 bytes from $90F8 on and does not reach them.
- 0/2: Stage palettes of 13 bytes (wrong). Old: the loader still copies six more, which are the bytes that follow. New: the loader still reads five more for the enemy groups, which are the bytes that follow.
- 5/6: metasprite frames (wrong). Old: odd = draw tile code >> 1 and step 8 pixels right; New: odd = draw the 8 x 16 tile pair code - 1 and step 8 pixels right;
- RAM $3D (wrong). Old: collision mask of the last metatile probed New: collision mask of the last metatile of a column probe; nothing reads it
- RAM $4E (wrong). Old: 1 a player shot, New: 1 a shot (of the player on an object, or of an enemy on the player),
- RAM $61 (tightened). Old: (per-mode step counter) New: (per-mode step counter); $FF once the last split of the mode has run (status bar, story text, character select)
- RAM $62 (wrong). Old: 1-3 = request, bit 7 = the NMI interfered or completed it New: 1 or 3 = access running, bit 7 = the NMI interfered, repeat it. The NMI also knows a state 2 that no code sets
- RAM $67 (wrong). Old: nonzero once OamIndex came back to OamStart: the sprite list is full New: nonzero once OamIndex reached OamStart; the sprite list is then full as soon as OamIndex is 0
- RAM $71 (tightened). Old: nonzero when the last hit test called a handler New: nonzero when the last hit test called a handler; not cleared by a test of a box off the screen
- RAM $AA (tightened). Old: row (0-15) of BreakableMap under the top screen edge New: row of BreakableMap under the top screen edge, modulo 16
- RAM $AF (wrong). Old: first sprite index of the frame New: index of the last free entry of the frame (start + 60); 1 when OamStep is 4
- RAM $C4 (wrong). Old: player code stores it positive, ScrollByCamera negates it so objects can add it New: right is positive; ScrollByCamera negates it so that objects can add it
- RAM $400 (wrong). Old: $80 = item container burst, New: $80 = large explosion,
- RAM $530 (wrong). Old: 0 flying, else exploding New: 0 flying, else exploding; type 2 holds the slot number of the object that fired, which nothing reads
- RAM $740 (tightened). Old: PaletteBuffer+16 New: PaletteBuffer+16: sprite group 5
- RAM $742 (tightened). Old: PaletteBuffer+18 New: PaletteBuffer+18: last colour of group 5, then the enemy groups 6 and 7
- RAM $790 (tightened). Old: Condor body: line and scroll value of its band, New: Condor body: position of its band, which starts at line 49 + this value, and its scroll value,

## Total over Parts A-D

| Part | Banks | Routines read in full | With a wrong statement |
|---|---|---|---|
| A | 6, 7, 8 | 170 of 170 | 29 (28 in Part A, BuzzBoar_Update found in Part B) |
| B | 9, 10, 11 | 169 of 169 | 24 |
| C | 12, 13 | 145 of 145 | 25 |
| D | 14, 15 | 276 of 276 | 40 |
| Sum | 6-15 | 760 of 760 | 118 |

- In addition 24 of 24 RAM overlays were read, 3 with a wrong statement.
- All routines with a header in the PRG ROM are covered. Banks 0-5 hold data only.
- Not counted: routines of banks not yet read that were corrected from outside (three in bank 14, two in bank 15), and data headers.
