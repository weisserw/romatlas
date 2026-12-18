# Fact check, part A (banks 3, 4, 5)

Status: complete. Frontier: end of bank 5 ($BFFF). Nothing left in this part.

Method: each routine was read instruction by instruction in a compact rendering (commentary/tools/view.py BANK START END).
Edits are in analysis/factcheck/part-a-edits/, applied to commentary/notes with commentary/tools/factedit.py FILE, then
apply.py --write and review.py. The notes as they were are in analysis/factcheck/notes-before/. Do not apply an edit file twice.

## Checked
| Range | Global code labels | State |
| --- | --- | --- |
| 3:A000-BFFF | 63 | complete, with tables |
| 4:A000-BFFF | 63 | complete, with tables |
| 5:A000-BFFF | 57 | complete, with tables |

No new emulator run was made: everything here rests on the code, and statements on appearance come from earlier pictures.

## Listed corrections C33-C44
All verified and applied, none rejected. Three are worded differently:
- C36: the count is five, with four frames drawn before the code goes on.
- C39: two seconds holds for the hands boss only. The octopus boss enters StartBossExplosion with its script position in ObjWaitTimer, so 20 to 156 frames.
- C42: twice is right; the eight frames for each picture were added.

## Shared facts for the later parts
- **E:D422 VelocityFromAngle, comments still wrong.** Bit 7 of the packed speed multiplies by 8, bit 6 by 5 and bit 5 by 2, because Temp3 has already
  been shifted when `bvc` tests it. The header ("8, 2 and 5") and the comment at D442 ("by 2 for bit 6 and by 5 for bit 5") have the last two swapped.
  Pixels per frame = 0.469 x factors x low five bits: $03 1.41, $21 0.94, $22 1.88, $41 2.34, $23 2.81, $81 3.75, $42 4.69, $26 5.63.
- Angles: 32 steps, 0 right, 8 down, 16 left, 24 up; one step is 11.25 degrees. AngleToOffset has 0 pointing down.
- WaitTimer counts calls. After a `FrameCounter and #$03` test a value of 30 lasts 120 frames. YieldCountdown behaves the same way but goes on one frame later.
- AdvanceAnimation: a frame lasts 256 / A calls, so $40 is 4 frames and $20 is 8.
- SpawnDebrisRandom has no interval of its own; the caller's frame test sets the pace.
- CheckHitDamageFlash: A is the number of frames of flash and immunity, Y the damage cap. DrawCols holds the normal palette in bits 0-1 and the flash palette
  in bits 2-3, not a damage value. Carry is set only on the frame of the hit, so code after `bcc @return` does not run during the flash.
- A small shot takes 2 points of health; on novice, CheckHitDamage defeats with any hit.
- SpreadOffsets by start: $00 narrow, $20 steps of 2, $21 four shots at 2 and 4 to each side, $30 steps of 4 (eight make a ring), $38 steps of 3, $39 a pair at 3, $4C five at 0, 6 and 12.
- FireSpread with a count of zero wraps and fires until no slot is free.
- COL_HAZARD is in the masks of ship and bombs, not of the flame weapon. The comment on the constant (tools/apply.py) was corrected.
- EncounterAlive counts every linked object, also controllers: 3 at the start of the giant rabbit fight.
- AccelerateTowardTarget pulls toward ObjTargetX/Y only. Check who writes them: several "hovers" or "sways around the player" were plain departures.
- Bank 2, for a later part: LaserWearFrames ("how long a laser can press on a target") counts updates on every second frame, and the count also runs
  while a beam simply stays at full length with nothing in the way. Zero means no wear. KillRankBonus is read with indexes up to 17 and has 17 entries.
- CountBombTime uses up its first unit at once, so a duration N lasts (N - 1) x 60 frames and one more.

## Faults of the game described in comments (from code, not run)
- 5:BFD6 `cmp $05` where the other axis has `cmp #$05`.
- 5:BCDF a cat boss burst with no coin gathered fires until all slots are full.
- 4:AAEF the random column of GroundHopper is stored in a field that nothing in its code reads.

## Doubtful
- Which side SpawnsSinceKill 17 belongs to: the table may have been meant to have 18 entries. No effect, since the next byte is also 1.
- 4:B4E5 HatchCannon is called a flame from handoff section 4 (flame or nozzle). Its collision class fits that.
- The four names changed for behaviour are descriptive: FanBurster (fires a fan, not a ring), FallingRocket (never returns), CurvingRing (picture), HatchCannonPauses.
  Also renamed: three DartingMiniboss tables, BeamerOpenTimes, OrbitBossHurt, and some local labels.
- analysis/handoff-redirect-r2.md and older records keep the old names on purpose.

## Changes, one line each (old => new)
Local label changes and added explanations are included.
- 3:A04C ; Select steps through four ship speeds. The timer lets the thruster show the change. => ; Select steps through four ship speeds. The timer lets the new speed number show above the ship.
- 3:A0EB ; Holding left or right gradually leans the ship over; with no sideways input the lean returns to the centre value $80. => ; Holding left or right gradually leans the ship over. With no direction held the lean returns to the centre value $80; moving straight up or down leaves it as it is.
- 3:A17F ; Lasers fire while B is held and need a short release time; the others repeat at the turbo rate. => ; Lasers fire while B is held and need a short release time. The basic weapon repeats at the turbo rate, the other special weapons every eight frames.
- 3:A1C6 ; While a bomb occupies the weapon slots, the ship can fire only a single plain shot. => ; While a bomb occupies the weapon slots, the ship can fire only plain single shots straight up, with at most four in the air.
- 3:A2C4 ; The present bomb level decides how many bombs are used at once. With too few left the lowest level is used. => ; The present bomb level decides how many bombs are used at once. With too few left the second level is used.
- 3:A2D0 ; Stronger bombs cost more than one from the stock. If there are too few, the last ones are spent at the lowest level. => ; Stronger bombs cost more than one from the stock. If there are too few, the last ones are all spent.
- 3:A325 KillRankBonus | Rank added for a kill, by number of enemies released since the last one. Fast kills count most. The reader is in bank 2 and does not make sure that this bank is mapped. => KillRankBonus | Rank added for a kill, by number of enemies released since the last one. Fast kills count most. The reader lets 17 through as well; that takes the 1 at the start of the next table, the same bonus as for still later kills. The reader is in bank 2 and does not make sure that this bank is mapped.
- 3:A39F (nothing) => ; Losing a ship also halves the money.
- 3:A3A5 ; Losing a ship also halves the money. => ; Forty animation steps of about three frames each; only the first eight show the explosion, the rest is a pause.
- 3:A4B6 StartBeamFade | Fades a full-height light beam out over three frames. => StartBeamFade | Fades a full-height light beam out in three pictures, within about five frames.
- 3:A4E3 ShipDeparture_Init | Ship leaving after a stage is cleared. It steers to a set height and accelerates off the top with its engines lit; in stage 7 it also centres itself first and keeps its wings. => ShipDeparture_Init | Ship leaving after a stage is cleared. It moves to a set height near the bottom of the screen and accelerates off the top with its engines lit; in stage 7 it also centres itself first and keeps its wings.
- 3:A502 ; The ship waits here until the pieces shed by StartShipDeparture have gone. => ; The ship waits here for a count of five frames.
- 3:A51E ; The smoke pieces are gone: glide to the height from which the ship leaves, two pixels per frame. => ; Once the pieces shed by StartShipDeparture are gone, glide to the height from which the ship leaves, near the bottom of the screen, two pixels per frame.
- 3:A582 ; Fly off with growing speed. After stage 7 it goes on until something else ends the state; otherwise it vanishes near the top. => ; Fly off with growing speed. In stage 7 it goes on until it leaves the top of the screen; otherwise it vanishes at line 48.
- 3:A5E6 ; The ship shrinks to a point of light and the closing beam takes over. => ; The ship is replaced by a beam over the whole height of the screen, which fades out.
- 3:A673 BombRing_Init | Type F: one or more rings of flame that circle the ship and follow it. => BombRing_Init | Type F: one or two rings of flame that circle the place where the bomb burst, at a distance of 60 pixels. The centre does not follow the ship.
- 3:A6AD BombRingUpdate | Turns the ring around the ship, drawing and arming each flame in one pass. The bomb ends after its duration. => BombRingUpdate | Turns the ring around its centre, drawing and arming each flame in one pass. The bomb ends after its duration.
- 3:A6EA ; The strongest setting draws two overlapping rings, 32 pixels either side of the ship. => ; The strongest setting draws two overlapping rings, 32 pixels either side of the centre.
- 3:A746 BombRingDurations-2 | In units of 60 frames, like the durations of the other bombs. => BombRingDurations-2 | In units of 60 frames, like the durations of the other bombs. The first unit passes at once, so the ring lasts one unit less.
- 3:A74B BombPillars_Init | Type B: tall pillars that sweep from side to side across the screen. => BombPillars_Init | Type B: one tall pillar, or two at higher strength, sweeping from side to side across the screen.
- 3:A788 BombPillarsUpdate | Plays the sound and waits until both pillars are gone before giving the weapon back. => BombPillarsUpdate | Plays the sound and waits until the pillars are gone before giving the weapon back.
- 3:A7A8 BombPillar_Init | One pillar. It grows out of the ship's position until it spans the screen, then sweeps and turns back at the edges until time runs out. => BombPillar_Init | One pillar. It grows out of the place where the bomb burst until it spans the screen, then sweeps and turns back at the edges. Once the time is up it ends at the next edge.
- 3:A7C4 BombPillarGrow | Stretches the pillar upward until it spans the screen. => BombPillarGrow | Stretches the pillar by 16 pixels per frame, upward and downward, until it spans the screen.
- 3:A803 BombPillarSweep | Sweeps the pillar sideways, turning at the edges, until its time is over. => BombPillarSweep | Sweeps the pillar sideways by two pixels per frame, turning at the edges. After the bomb's time is over it is removed at the next edge instead.
- 3:A9F4 ; The carry is normally clear here, so the lower sprite uses the tile two below the upper one. => ; The spark is two sprites side by side. The carry is normally clear here, so the left one uses the tile two below the right one.
- 3:AB3D CountBombTime | Counts the bomb's duration in units of 60 frames and sets ObjVar1 when it ends. => CountBombTime | Counts the bomb's duration in units of 60 frames and sets ObjVar1 when it ends. The first unit is used up on the first call.
- 3:AB52 InitBombPart | Places part of a bomb at the ship's bomb position with the bomb's strength. => InitBombPart | Places part of a bomb at the bomb's own position with the bomb's strength.
- 3:AB74 ShotGroupUpdate | Runs the three small shots that share this slot: their data are spaced one object stride apart inside the large-shot fields. => ShotGroupUpdate | Runs the four small shots that share this slot: their data are spaced one object stride apart inside the large-shot fields.
- 3:ACAD ; Only a missile launched in a narrow range of angles plays the sound, so a volley is heard once. => ; Only a missile launched in a narrow range of angles plays the sound, so a volley does not start it once for every missile.
- 3:AD43 HomingMissileChase | Steers toward the target as long as the same type still occupies that slot. => HomingMissileChase | Steers toward the target as long as the same type still occupies that slot, for at most 255 frames. Then it flies straight on.
- 3:AD60 (nothing) => ; At each turn interval the heading moves one step the shorter way round. With a negative step (level 3) it jumps to the exact direction at once.
- 3:ADB6 DrawHomingMissile | Uses up one hit for each contact, then draws the missile with its blinking flame. => DrawHomingMissile | Draws the missile, switching between two palettes every frame. The damage flag is never cleared, so after the first hit the count of allowed hits runs down by one per frame and then the missile is gone.
- 3:AE6B LaserBeamUpdate | Keeps the beam in front of the ship and adjusts its length: it grows while the way is free and is cut back when it strikes something. => LaserBeamUpdate | Keeps the beam in front of the ship and adjusts its length: it grows while the way is free and is cut back when it strikes something. The first beam also plays the sounds, a strong one at the start and a hum from 40 frames later on.
- 3:AEDE ; From level 4 the side beams also get a small flickering muzzle sprite, mirrored on the left. => ; From level 4 the side beams also get a small flickering muzzle sprite, mirrored on the right.
- 3:AF2F (nothing) => ; With nothing in the way it grows 16 pixels per update to its full length.
- 3:AF36 ; Striking something stops the beam at that point; with nothing in the way it grows 16 pixels per update to its full length. => ; Each update of this kind takes 16 pixels off. Once the beam is down to its shortest length its wear is forgotten and the full length limit comes back.
- 3:AF63 ; The beam also wears itself out against the top of the screen. => ; The beam also wears out against the top of the screen, and it is cut to the distance between ship and top edge.
- 3:AFCD ; Segments of 16 pixels are drawn from the ship upward. The mirroring changes with each frame and each segment, so the beam flickers. => ; Segments of 16 pixels are drawn from the ship upward. The mirroring changes with each segment and every four frames, so the beam flickers.
- 3:B011 LaserTip_Init | Glowing tip of a laser. It reads its beam's fields from the slot before it. => LaserTip_Init | Glowing tip of a laser. It reads its beam's fields from the slot before it. Its hit box is registered on the frames on which the beam's is not.
- 3:B061 WearLaser | Shortens a beam's maximum length after it has pressed against a target or the screen edge for long enough. => WearLaser | Lowers a beam's length limit by 16 pixels each time it has been at full length, or against the top of the screen, for long enough. The wait is ObjWaitTimer updates, one on every second frame; zero means the beam never wears. The limit stays at 32 pixels or more.
- 3:B183 SideDiver_Init | Enemy that enters near the top at one side, swings across and fires at the player. Rank sets both the firing rate and the number of bullets. => SideDiver_Init | Enemy that enters at the top, swings out to one side and back across the screen, and fires fans at the player. Rank sets both the firing rate and the number of bullets.
- 3:B18D ; The start column, speed and target belong together: it enters on one side and swings to the other. => ; Start column, speed and target belong together: it moves outward first, while the pull toward the opposite edge turns it round after about 48 pixels.
- 3:B22C RingBurster_Init | Enemy that sinks to a stop, opens, and fires a ring of bullets. Rank raises the number of bullets from three to nine. It then leaves upward. => FanBurster_Init | Enemy that sinks to a stop, opens, and fires a fan of bullets downward. Rank raises the number of bullets from three to nine. It then leaves upward.
- 3:B287 ; Open in four frames, then fire once. => ; Open through four pictures of four frames each, then fire once.
- 3:B2A8 ; Angles are spread evenly around the direction in DrawRows, with count and spacing from the rank. => ; Angles are spread evenly around straight down, with count and spacing from the rank.
- 3:B2CF RingBursterTiles => FanBursterTiles
- 3:B2D3 RingBursterBulletCounts => FanBursterBulletCounts
- 3:B2DB RingBursterSpreads => FanBursterSpreads
- 3:B407 CrossingShooter_Init | Enemy that crosses the screen until it is in line with the player, then sways above that column and drops large bullets. => CrossingShooter_Init | Enemy that crosses the screen until it is in line with the player, then slows down and turns back to the side it came from, firing large aimed bullets.
- 3:B463 ; Then sway around it and drop shots. => ; From here it is pulled back toward the edge where it started, and shoots.
- 3:B526 HandsBoss_Init | Boss drawn as a woman in red who holds out both hands. She appears in a cloud of puffs and then goes through two phases: the hands open in turn and release spiral shots, and when both are destroyed the body itself can be damaged. => HandsBoss_Init | Boss drawn as a woman in red who holds out both hands. She appears in a cloud of puffs and then goes through two phases: the hands open by turns or together and release spiral shots, and when both are destroyed the body itself can be damaged.
- 3:B53F (nothing) => ; The cloud lasts 30 puffs, one every fourth frame, so two seconds.
- 3:B5F2 StartBossExplosion | Shared ending of two bosses: scatters small bursts for half a second and then becomes a large explosion. => StartBossExplosion | Shared ending of two bosses: scatters small bursts, one every fourth frame, and then becomes a large explosion. ObjWaitTimer counts the bursts. The boss with the hands sets 30, which takes two seconds; the octopus still has its script position there, so its bursts last between 20 and 156 frames.
- 3:B74E ; First variety: fly up for a second, falling back slowly, then chase the player on both axes. => ; First variety: drift up for a second, slowing almost to a stop, then chase the player on both axes.
- 3:B7F9 OctopusBoss_Init | Boss drawn as a red octopus that fades in and out while flying a fixed path. Between its appearances separate tentacles come up around the screen. They use the same type with a nonzero second parameter. => OctopusBoss_Init | Boss drawn as a red octopus that appears and vanishes in smoke while flying a fixed path. Between its appearances separate tentacles come up around the screen. They use the same type with a nonzero second parameter.
- 3:B849 OctopusBossUpdate | Main state: follows the path, fades in and out, sends out tentacles at the start of each cycle and fires only while visible. => OctopusBossUpdate | Main state: follows the path, switches between hidden and visible, sends out tentacles at the start of each cycle and fires only while visible. A cycle has eight steps of 64 frames.
- 3:B87D ; Frame values of 2 or more are solid, 1 is the half-faded phase and 0 is invisible. => ; Frame value 2 is the visible boss. With 0 and 1 it is hidden.
- 3:B896 ; Only the solid boss fires and can be hit. => ; Only the visible boss fires, a full ring of eight bullets, and can be hit.
- 3:B8D5 ; While half faded it leaves puffs of smoke around itself. => ; In the steps just before and after it is visible it leaves puffs of smoke around itself.
- 3:BA32 @fadeOut => @fadeIn
- 3:BA51 @copyFlashColors => @copyNormalColors
- 3:BA66 ; Third step: half a second of small bursts, then leave the encounter. => ; Third step: two seconds of small bursts, then leave the encounter.
- 3:BAC1 ; The animation speed itself comes from a table, so the eye stays closed much longer than it stays open. => ; The animation speed itself comes from a table, so the eye stays closed for 128 frames, opens for 64 and passes quickly through the steps between.
- 3:BB1E ; Beside the face a homing carrot leaves at an interval of its own, alternating between two heights. => ; Beside the face a homing carrot leaves at an interval of its own. Its height is one of two, eight pixels apart, depending on whether the frame number is odd.
- 3:BB5C ; The closed eye cannot be hurt, so a hit only makes it flash. => ; The closed eye cannot be hurt. Only a flash left over from the open phase still runs out.
- 4:A077 ; Shoot three fragments, but only on the way down and in the widest pose. => ; Shoot three fragments, but only on the way down and in the third pose.
- 4:A0C6 RisingRaiderFrameSpeeds | Animation speed for each wing position; the short first entry holds the folded pose. => RisingRaiderFrameSpeeds | Animation speed for each pose; the low entries make the first and third pose last.
- 4:A0E2 GroundItemBoxA_Init | Box in the ground that holds an item. Three hits open it: the map tiles are replaced by rubble and the box itself becomes the item. => GroundItemBoxA_Init | Box in the ground that holds an item. It has three points of health, so two small shots open it: the map tiles are replaced by rubble and the box itself becomes the item.
- 4:A129 TetheredShooter_Init | Enemy that drops in at a side, hovers and fires aimed shots. It is drawn as a blue burner with a long flame. A second part, flickering beside it, kills the ship on contact even though shots pass through. => TetheredShooter_Init | Enemy that swoops in from the side away from the ship, turns round above the lower part of the screen and leaves at the top again, firing aimed shots on the way back. It is drawn as a blue burner with a long flame. A second part, flickering beside it, hits the ship on contact even though shots pass through.
- 4:A14B ; It enters on the left or right half, the same one as the ship. => ; It enters in the half of the screen where the ship is not.
- 4:A199 @hover => @climbOut
- 4:A19C ; Hover: both axes swing around their target points. => ; Return: it is pulled up and back toward the edge on its own side, with shots at intervals.
- 4:A1C6 ; The same object draws its second part on every other frame. Touching that part costs the ship a life. => ; The same object draws its second part on every other frame. Touching that part counts as a hit on the ship.
- 4:A209 DivingBomber_Init | Enemy that dives from the top, slows to a stop and bursts into a fan of five homing shots. => DivingBomber_Init | Enemy that dives from the top, slows to a stop and bursts into an aimed fan of five homing matches.
- 4:A27D CrossingLayer_Init | Enemy that flies straight across the upper part of the screen and lays a trail of fluttering shots. => CrossingLayer_Init | Enemy that flies straight across the upper part of the screen and leaves a trail of tossed matches.
- 4:A366 ; The frame speeds are much lower for the open frame, which is how it stays open. => ; The closed and the fully open frame have the lowest speeds, which is how they last.
- 4:A3C7 DrawTurretTile | Draws the single map metatile at A:Y. => DrawTurretTile | Draws the single map metatile whose list is at A (low byte) and Y (high byte).
- 4:A3F1 SleepingChaser_Init | Enemy that scrolls in with the ground as if it were part of it. Near the top quarter of the screen it wakes, then chases the player and fires. => SleepingChaser_Init | Enemy that scrolls in with the ground as if it were part of it. At line 64 it wakes, then chases the player and fires.
- 4:A5F1 DriftingPodStepRanges | Two rows of sixteen: the direction of the next sideways move, by screen column. Both lead back toward the middle. => DriftingPodStepRanges | Sideways distance of the next move, about 20 pixels to the right or 24 to the left. The index is the screen column in units of 16 pixels plus a random 0 to 15, so moves lead back toward the middle near the edges and go either way in between.
- 4:A64B ; Choose a step: the table gives a range for the present column plus a random 0 to 15, and two more random bits vary it. The target is clamped at the screen edges. => ; Choose a step: the present column plus a random 0 to 15 selects the entry, and two more random bits vary the distance. The target is clamped at the screen edges.
- 4:A886 BurstingCarrot_Init | Large carrot standing on the ground. It lifts off, climbs briefly and breaks into a ring of eight needles. => BurstingCarrot_Init | Large carrot standing on the ground. It lifts off, climbs briefly and breaks into a wide fan of seven needles.
- 4:A8DB ; Seven needles, evenly spread, in the directions of a ring. => ; Seven needles, evenly spread over 135 degrees around straight down.
- 4:A9AF ; Without a parameter the rabbit enters at a random column; the copy of that column is for scrolling. => ; Without a parameter the rabbit enters at a random column. The copy of that column in the target field is not read here.
- 4:AAEA GroundHopper_Init | Ground enemy that rides with the map and then hops up, slowly falling back each time. It is drawn as a white jointed figure, perhaps a glove. => GroundHopper_Init | Ground enemy that rides with the map and then hops toward the far side of the screen, again and again. It is drawn as a white jointed figure, perhaps a glove.
- 4:AAEF ; Random entry is at one of two columns, near the left or the right quarter. => ; For a random entry a column near the left quarter or right of the middle is computed, but it goes only to the target field, which nothing here reads. The object keeps the X it already has.
- 4:ABCB DartingMinibossHealth | Four tables by difficulty. => DartingMinibossHealth | Four tables by difficulty: health, frames of roaming, frames of firing and frames between two shots.
- 4:ABCF DartingMinibossPatience => DartingMinibossRoamTimes
- 4:ABD3 DartingMinibossPauses => DartingMinibossFiringTimes
- 4:ABD7 DartingMinibossShotCounts => DartingMinibossShotIntervals
- 4:ABDB DartingMiniboss_Init | Large enemy that darts about near the player. After a few shots it changes pace, and if it is not beaten in time it leaves. In area 1 it is a yellow moon face and in area 8 a red ball. => DartingMiniboss_Init | Large enemy that flies at the player again and again. It roams unhurt, then fires a short burst with a turning angle, and only then can it be damaged. After about 96 seconds it no longer aims and flies off the screen. In area 1 it is a yellow moon face and in area 8 a red ball.
- 4:AC44 @pause => @startFiring
- 4:ACC3 ; Defeated: six bursts at intervals of fifteen frames, then the large explosion. => ; Defeated: fifteen bursts, one every six frames, then the large explosion.
- 4:ACF8 UpdateMinibossPatience | Every 64 frames shortens the miniboss's patience counter. At intervals it changes speed and aims again, so a long fight becomes more hectic. => UpdateMinibossPatience | Every 15 frames switches the miniboss between two speeds and aims it at the ship again. A second counter falls every 64 frames. Once that has reached zero there is no more aiming, so it flies on and leaves.
- 4:AE83 ; Start up to 64 pixels to either side of the ship. => ; Start at least 64 pixels to either side of the ship; the sum wraps around at the screen edge.
- 4:AF2F BossRabbitLauncher_Init | Rabbit launcher thrown out by the giant rabbit. It settles after its fuse time, releases a few carrots, then blinks and disappears. With few enemies left it works faster. => BossRabbitLauncher_Init | Rabbit launcher thrown out by the giant rabbit. It settles after its fuse time, releases a few carrots, then blinks and disappears. When only one eye of the giant rabbit is left it works faster.
- 4:AF60 ; Flight: the fall is braked until the fuse runs out, and it stays there. => ; Flight: gravity bends its path until the fuse runs out, and it stays there.
- 4:AF6B ; While both eyes of the giant rabbit are alive a rabbit releases five carrots instead of three, at half the interval. => ; The encounter counts the two eyes and the controller. With two of the three left, so one eye, a rabbit releases five carrots instead of three, at half the interval.
- 4:B213 ReturningRocketGravity => FallingRocketGravity
- 4:B21B ReturningRocket_Init | Enemy that drops fast, slows down and is pulled back up. It is drawn as a rocket firework. => FallingRocket_Init | Enemy that falls with growing speed until it leaves the screen. It is drawn as a rocket firework.
- 4:B414 ; Destroyed: draw the wreck one row lower. => ; Destroyed: the explosion starts 16 pixels lower, and the wreck is drawn into the map.
- 4:B4D9 HatchCannonOpenTimes => HatchCannonPauses
- 4:B4E5 HatchCannon_Init | Armoured ground hatch. It takes damage while open; while it turns over, shots only bounce off. => HatchCannon_Init | Hatch in the ground that sends out a flame from time to time. It can be damaged all the time. The flame lasts 64 frames, and it hits the ship while shots pass through it.
- 4:B50D @openPhase => @pausePhase
- 4:B51D ; Open: shots do damage. => ; Pause: nothing is drawn, so the hatch is only seen as part of the map, but shots do damage.
- 4:B52E ; Turning over: one more test for damage with the open shape, then a test that only stops shots. => ; Flame phase. The hatch is tested for damage first, with its own shape. Then the flame is tested with a class that meets only the ship and bombs.
- 4:B55B @drawTurning => @drawFlame
- 4:B588 DebrisThrower_Init | Ground machine that throws curving rocks toward the middle of the screen. => DebrisThrower_Init | Ground machine that throws curving burning rings toward the middle of the screen.
- 4:B5B9 ; Work cycle: the rotating top is drawn in four phases, and one more bit of the frame counter makes it shake. => ; Work cycle: the rotating top is drawn in four phases, and one bit of the frame counter switches its palette every frame.
- 4:B5DF ; The rock starts upward and toward the middle, and the turn value then bends its path down. => ; The ring starts upward and toward the middle, and the turn value then bends its path down.
- 4:B5F8 ; The base is checked separately. It has its own picture and flashes when it is hit. => ; The base is checked separately, with the hit box of its own picture number. After a hit it is immune for five frames, without a visible flash.
- 4:B619 ; While it flashes it loses bits of debris on every other frame. => ; On even frames a hit also knocks off a bit of debris.
- 4:B640 CurvingRockHealth => CurvingRingHealth
- 4:B648 CurvingRock_Init | Spinning rock on a looping course: a steady drift toward the player plus a circular motion of its own. => CurvingRing_Init | Spinning burning ring on a looping course: a steady drift toward the player plus a circular motion of its own.
- 4:B6BF AddRockDrift | Adds the constant drift to the circular velocity. => AddRingDrift | Adds the constant drift to the circular velocity.
- 4:B8EF PopUpBombThrower_Init | Creature that hides under the water, shows itself by bubbles, pops up facing the player and lobs bouncing shots. It can be hit only while it is up. It is drawn as a round striped buoy. => PopUpBombThrower_Init | Creature that hides under the water, shows itself by bubbles, pops up facing the player and lobs shots to that side. It can be hit only while it is up. It is drawn as a round striped buoy.
- 4:B9E4 LobbedShot_Init | Shot lobbed at a steep angle that falls back. => LobbedShot_Init | Shot lobbed to one side and slightly upward, that then falls.
- 4:BB95 ; Hidden until it is 48 lines below the top. => ; Until it is 48 lines below the top only bubbles show the place.
- 4:BC21 ; Hidden until the ship is at most about 32 lines below. => ; Wait until the ship is at most about 32 lines below.
- 4:BCD7 ; Hidden until the ship is at most about 48 lines below. => ; Wait until the ship is at most about 48 lines below, with bubbles at the place.
- 4:BD60 ; Ground start: hidden for a second. => ; Ground start: for a second only bubbles are seen.
- 5:A1CE ClosingPair_Init | Two halves that enter at opposite edges, wait for the player's height and close on each other. In stage 8 the joined pair becomes a chaser; elsewhere it falls on as one piece. => ClosingPair_Init | Two halves that enter at opposite edges, wait for the player's height and close on each other. In stage 8 the joined pair becomes a chaser; elsewhere it travels on as one piece, downward if it came from the top and upward if it came from the bottom.
- 5:A245 ; Without a free slot only one half appears: the right one, or by chance the left one, when it overwrites itself with the partner's values. => ; Without a free slot only one half appears: the right one, or by chance the left one, when it overwrites itself with the partner's values. The lone right half has no start frame of its own and waits until the frame counter is zero.
- 5:A304 ; In most stages the joined pair just keeps falling. => ; In most stages the joined pair just goes on in the direction it came with.
- 5:A334 ; In stage 8 it first flies at the ship for 20 frames and then keeps chasing it while shooting. => ; In stage 8 it first flies at the ship for 20 frames and then keeps chasing it. It shoots at intervals all the time.
- 5:A3AA ClosingPairStage8Attributes | Attributes of the left and the right half in stage 8, where the pictures are mirrored instead of different. => ClosingPairStage8Attributes | Attributes of the right half in stage 8, first for entry from below and then for entry from above. The left half gets the same with the sideways flip reversed.
- 5:A543 ; Bring back the scroll position and the stars, then leave. => ; Bring back the scroll position, wait two seconds, reset the star field and leave.
- 5:A56A ; The figure itself: draw the picture off screen while the palette is black. The scroll registers then follow the object's position. => ; The figure itself: draw the picture while the palette is black. The scroll registers then follow the object's position.
- 5:A619 ; Two missiles at a time, one from each side of the body, with different headings. => ; Two spiral missiles at a time, one from each side of the body. The first heads for the ship, the second a quarter turn away from that.
- 5:A7F4 ; Defeated: half a second of bursts, then the large explosion. The guardian does the rest. => ; Defeated: two seconds of bursts, then the large explosion. The guardian does the rest.
- 5:A81A ScrollWoodenFigureWithObject | Turns the object's position into a scroll position, which moves the picture of the boss in the opposite direction. => ScrollWoodenFigureWithObject | Turns the object's position into a scroll position. The two run in opposite directions, so that the picture of the boss moves with the object.
- 5:A838 DrawWoodenArmSegment | Queues a 3 by 2 tile piece of the arm at the current length. => DrawWoodenArmSegment | Queues a piece of the arm, three rows of two tiles, at the current length.
- 5:A915 SplitterMissile_Init | Missile with two behaviours. The plain one bends upward or downward toward the player's side; the other flies in a small spiral and breaks into three bullets when shot. => SplitterMissile_Init | Missile with two behaviours. The plain one bends upward or downward toward the player's side; the other curves at the start, flies on straight and breaks into three bullets when shot.
- 5:A96A @spiralKind / ; Spiral missile: its heading turns in steps during the first twelve frames. => @curvingKind / ; Curving missile: its heading turns by five steps, 56 degrees, during the first twelve frames.
- 5:A999 @animateSpiral => @animateCurving
- 5:AA24 ; Sixteen steps per cycle: drawn back and at rest up to step 4, trembling from 5 to 8, pushing out from step 9. => ; Sixteen steps per cycle: drawn back by three pixels a frame and at rest up to step 4, trembling from 5 to 8, pushing out by two pixels a frame from step 9, to 48 at most.
- 5:AB17 WallSpitter_Init | Emitter on the left or right that sends a stream of shots diagonally down across the screen. One type number serves both the emitter and its shots. => WallSpitter_Init | Emitter on the left or right that sends a stream of shots steeply down and toward the other side. One type number serves both the emitter and its shots.
- 5:AC40 ; Damage per hit changes between 6 and 7 on alternate frames. => ; The normal palette changes between 2 and 3 on alternate frames, so the nest shimmers. A hit flashes it with palette 1.
- 5:AF4D @storeFlipStep => @storePaletteStep / ; This step is applied to the attribute on every frame of the flight and switches between two palettes.
- 5:B04E ; Below half of its health the boss drops chasers more often. => ; Below half of its health the boss drops chasers more often. The flag set here chooses the shorter interval.
- 5:B128 OrbitBossSatellite_Init | Satellite that circles the boss in a widening loop. After losing half of its health it leaves the orbit and flies at the player. => OrbitBossSatellite_Init | Satellite that circles the boss on a path that changes slowly between round and flat. After losing half of its health it leaves the orbit and flies at the player.
- 5:B6A5 BeamerChargeTimes => BeamerOpenTimes
- 5:B6AD HoveringBeamer_Init | Invulnerable-looking enemy that hovers from point to point in the upper screen. At each stop it opens, fires a beam straight down and can be hurt only then. => HoveringBeamer_Init | Enemy that flies from point to point and cannot be hurt on the way. At each stop it opens and fires a beam straight down, and only then can it be destroyed.
- 5:B6E7 @brakeX => @gentlePullX
- 5:B6FC @brakeY => @gentlePullY
- 5:B71F ; The beam keeps the slot number of its sender. The enemy stays open while it charges. => ; The beam is given the slot number of its sender, but does not use it. After the shot the enemy stays open for a while.
- 5:B746 TestArrivedAtTarget | Carry set, and the object stopped, once it is exactly at its target and nearly at rest. => TestArrivedAtTarget | Carry set, and the object stopped, once it is exactly at its target and nearly at rest. On the vertical axis only the fraction is looked at when the speed is outside 0 to 1, which lets some faster passes through.
- 5:B92F HatchMachine_Init | Safe door in the ground that lets one chaser out, then slides open in four steps and throws a stream of objects until destroyed. => HatchMachine_Init | Safe door in the ground that lets one chaser out, then slides open in six steps and throws a stream of objects until destroyed.
- 5:B97E ; The scroll moves 16 pixels back to the left corner, from which the hatch tiles are drawn. => ; The object moves 16 pixels back to the left for the opening, then waits 16 frames.
- 5:B992 ; Slide open in steps of six frames. => ; Slide open by drawing six columns, one per frame.
- 5:B9D6 DrawHatchMachineFrame | Draws the next column of the opening hatch. => DrawHatchMachineFrame | Draws the next column of the opening hatch. The seventh call, after it has been destroyed, draws a column of the wreck.
- 5:BA06 HatchMachineColumns | Nametable offset of the column drawn in each of the seven steps. => HatchMachineColumns | Nametable offset of the column drawn in each of the seven steps, six for opening and one for the wreck.
- 5:BA9B HatchChaser_Init | Chaser from a hatch, also used alone on the ground, where it waits until it has scrolled into view. => HatchChaser_Init | Chaser from a hatch, also used alone on the ground, where it waits until it has scrolled down to line 64.
- 5:BBA2 BeckoningCatBoss_Init | Boss drawn as a beckoning cat in background tiles and moved by scrolling. It rises into view, hovers about, and gathers coins around its mouth before spitting them out. => BeckoningCatBoss_Init | Boss drawn as a beckoning cat in background tiles and moved by scrolling. It comes down into view, hovers about, and gathers coins around its mouth before spitting them out.
- 5:BBF8 ; Rise into view: object and scroll position move together, changing nametable when the scroll passes zero. => ; Sink into view from above, one line per frame for 128 frames: object and scroll position move together, changing nametable when the scroll passes zero.
- 5:BC4C @brakeX => @gentlePullX
- 5:BC61 @brakeY => @gentlePullY
- 5:BC74 ; The mouth opens and closes five times before the coins appear. => ; The mouth opens and closes twice before the coins appear, eight frames for each picture.
- 5:BCDF ; Every coin that reaches the mouth alive adds one shot to the burst that follows. => ; Every coin that reaches the mouth alive adds one shot to the burst that follows. If none does, the count of zero wraps round in FireSpread, and coins are fired until no slot is free. This is read from the code and was probably not intended.
- 5:BDAF LimitBossSpeed | Keeps both velocities between -4 and 3 pixels per frame. => LimitBossSpeed | Keeps both velocities between -3 and 3 pixels per frame.
- 5:BDDE ChooseBossTarget | Picks a random point in the upper middle of the screen. => ChooseBossTarget | Picks a random point in the middle of the screen: column 64 to 191, line 80 to 143.
- 5:BF1B CatBossCoin_Init | Coin that appears at the edge of the screen and homes in on the boss's mouth. Those spat out fly at the player instead. => CatBossCoin_Init | Coin that appears near the edge of the screen and homes in on the boss's mouth. Those spat out fly at the player instead.
- 5:BFC8 TestNearBoss | Compares the object's distance from the boss with a small limit on each axis; carry clear means it has arrived. => TestNearBoss | Compares the object's distance from the boss with a small limit on each axis; carry clear means it has arrived. Only the vertical limit is the number 5. The horizontal one is read from address 5, the scratch byte Temp1, which is probably a slip for the same number.
