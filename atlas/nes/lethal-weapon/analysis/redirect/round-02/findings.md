# Redirect round 2 findings

Input checkpoint: round-02 (262160/262160 bytes classified, 588 regions). No map, state, commentary, notes, toolkit or ROM edit.
Tools: tools/redirect2_meta.py, redirect2_script.py (static), redirect2_exp.py a|a2|b|c|d, redirect2_checks.py (main daemon).
"Controller only" means that the emulator's `artificial` flag stayed false; other runs list their patches as `P` lines.

## 1. DrawMetasprite loses a page crossing: CONFIRMED, and reached in play
- Mechanism: with rows skipped at the bottom, offset + MetaspritePtrLo can carry. The next ADC (table base low byte, zero)
  absorbs that carry, so the pointer is 256 too low and 1 too high: 255 low in all. The attribute pointer follows it.
- Own count from the tables: 14 of 239 pictures have such a crossing; one of them ($E4) is in no animation list. Three are in
  player animations: $13 (anim $16), $24 (anim $1C), $34 (anim $13). static-metasprites.log.
- Rows are skipped only when screen Y = 471 - depth - height is 256 or more, so the height must be below 256 (inside a pit).
  Enemies refuse cells without floor, bosses stop before them, and no object picture is among the 14. That leaves the player.
  Anims $16 (ground shot) and $13 (walk with crate) belong to ground states; a fall changes the picture.
  Only anim $1C is left: Riggs falling or jumping with the gun out.
- Test (exp-clip.log): a model of the routine, once with the right pointer and once with the lost carry, compared with $0200.
  Controller only, stage 1-1 camera 3376, Riggs with gun: at screen Y 274-286 OAM equals the lost-carry model, not the right one
  (right 5F 60 / 57 58 / 01 02, got only 1D 1E). At Y 258-270 both models agree and match. Control: bare hands (picture $10)
  matches the right tiles throughout. Same result at the start of stage 2-3 (stage number patched).
- Visible effect: almost none. The rows drawn at Y 248-255 and 240-247 are below the picture. Only the head row at Y 234 and 238
  is lost, for two frames, in the last few visible lines.

## 2. New: dying in a pit on the last life can hang the game (controller only)
- FallIntoPit with both partners down sets state 9 and advances GameState, but does not set ActorFrameTimer to 50 as other defeats
  do. PlayerDefeated ($D383) then advances GameState AGAIN in every frame in which it runs with timer 0.
- Usually this happens during the fade (state 11), which jumps to state 12 and cuts the fade short.
- If the timer is first 0 in the frame in which GameState is already 12, it becomes 13. The table has 13 entries (0-12), so the
  handler is read from the next tables: low byte $C4, high byte $75, a jump to $75C4, where there is no program.
- Condition: picture timer 5 before the frame of the pit bottom, and an even FrameCounter before it: one of 20 phase combinations.
  exp-pitdeath-shot.log covers all 20 (healths and stage patched): one hang, exactly the predicted one; the prediction was made
  from the code after the first runs had shown the fade to last eight frames.
- Controller only (exp-pitdeath-natural.log): from nb0, four falls in stage 1-1, the last with one shot in the air. Sixteen
  timings; the one with timer 5 and even counter goes B...B C D and the CPU is stopped 120 frames later at $0662.
- A plain walk off the edge from ordinary ground, with no jump or attack, always gave timer 3 (24 runs, exp-pitdeath.log), which
  is harmless. A shot in the air restarts the timer; any other change of phase would serve as well.
- What runs after the jump is open bus or empty RAM; the emulator's result there is not a claim about real hardware.
- An ordinary last defeat is safe but has no fade: timer 0 lasts two frames, so states run 9, B, C, 0 (exp-checks.log, part 3).

## 3. Commentary spot check
Read against the code: PlayerMoveX/MoveDepth, all player states, FindFreeObject to UpdateExplosion, shooters, aircraft, brawlers,
runner, hostage, bosses, bomb, scenery, all script handlers and RunLevelScript, CheckHits, score and gauges, BuildMenuScreen,
BuildStage, both NMIs, BuildColumn and BuildGroundColumn, DrawSprites, StepFade, ReadPads, Reset, and the sound driver. The large
majority of statements hold. Errors found (list with replacements in handoff.md):
- UpdateEnvelope, UpdateEffectEnvelope: stage 2 never reaches @sustain through the dispatch. After the second LSR, stages 2 and 3
  both give A = 0 and carry set, so both take @release. `jmp @sustain` ($8692) was never fetched in any run; its neighbours were.
  @sustain runs only by falling through from the instant decay, in the tick that enters stage 2.
- BlastHeightOffset, BlastXNibble: entry 0 is never read. A scenery blast makes six moves, using entries 6 to 1 (exp-checks 1).
- TurnIntoExplosion: does not hurt whatever it touches. CheckHits picks targets by owner: a player's explosion did not hit the
  player, the same one with owner 1 did (exp-checks 2: it became a spark; health stayed because the owner's record held damage 0). It also turns into a spark at the first hit, so it has one victim.
- Reset waits for two vertical blanks, not three frames (X = 1, loop while DEX is not negative).
- GameNmi updates two or three status bar items a frame, not one or two: both gauges always, another item in three frames of four.
- PlayerMoveDepth tests one side and the centre, not both feet.
- StepBoss inline note: exactly 24 pixels below also stops the movement.

## 4. Other avenues tried
- Can a level script stall? A record runs only at the exact camera position, one record a frame. In all 1042 records, equal
  positions occur only at camera 0 or under a scroll lock; waiting records are always under a lock; no pickup record releases a
  fight's lock (static-script.log). No stall.
- Script handlers that use X after SpawnEnemy would change the player if all four slots were full (X = 0): bosses, bombs, captor.
  Each such record follows a wait for clear or an unlock, except hostage scene 2-68, which follows two brawlers and needs two
  slots, so four in total. Never full. No fault.
- PIT and depth limits: with at most nine floor rows, a wall always stops the player before DEPTH_LIMIT (192) is reached.
- The negative-note loop in UpdateChannelSound: instruments use attack pitches 0, 14 and 24, so offsets 0, +7 and +12. Only a note
  above 115 could turn negative, and the period table ends at 88 entries. Present data cannot enter it.
