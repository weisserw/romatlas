# Redirect r1-a findings (round 1, input checkpoint r1-disassembly, map sha256 b6286e65...)

Marks: **static** = read from ROM bytes; **natural** = pads only from traces/menu.snap or traces/r1a-2p-first-atbat.snap (itself
pads only from menu.snap: exhibition, 2P, New York v California); **artificial** = RAM patched, exact patch given.
Scripts run as `analysis/redirect/r1-a/go.sh NAME` with the daemon up (analysis/tools/up.sh); outputs are in `out/`.
No map change is proposed. Commentary corrections with addresses and text: `corrections.txt` (C-01..C-47).

## 1. Main state 28/29 (LastScene)
- Static: no STA/STX/INC/DEC $047B can produce 28. INC runs only in even init states below 28. The three `sta (zp),y` in the program are
  bracket code writing the $0500 page. Indexed stores based near it have masked or short indices (reasoned per site, not scripted).
- New: 29 IS written, `A9 1D 8D 7B 04` at 7:$F0C8 in SpeedGame_Run. Natural speed-mode games show $047B alternate 23/29, but it is
  replaced before the dispatcher runs again, so the scene is not entered.
- Artificial ($047B=28 from menu.snap; CHR shadow pokes $23-$26): the layout is garbled because its data and the shipped graphics do not
  match, not because an earlier state is missing. The code selects CHR bank 18 and metatile set 7. Bank 19 with set 7 gives a partly
  coherent picture: a framed board above a row of uniformed children with an adult, the same cast as the VICTORY picture.
  Seam test (layout_fit.py) over 11 sets x 32 banks: best 0.61-0.68 of chance, against 0.39-0.55 for every layout in use. Unused layouts
  10, 13 and 16 fail in the same way (best 0.72, 0.59, 0.65).
- Meaning: an abandoned ending-type picture (two animated figures, 23 seconds, then the password screen). Its final purpose is a guess.
- Captures: r1-a-state28-chr-sweep.png, r1-a-state28-sprites.png.

## 2. Pause: disabled in every state
Static: 7:$CCBB-$CD01 only sets Paused ($2F) to `x AND PauseAllowed,state`; all 30 entries at 7:$CD02 are zero; the only other writer clears it.
Natural check in one state: SELECT in an at-bat left $2F=0 and the state at 3; START went to state 15 (m4.out).

## 3. Computer pinch hitter, 5:$A666
Operands confirmed in raw bytes: `LDY $04EE` (fielding side), `CMP $04FD,Y` (PitcherSlot) against BatterSlot $0515. It is the opposing
pitcher's slot. The next test, HalfInning >= 6, always passes because 5:$A641 has already required it. Effect: slot equal, no runner
required; slot different, a runner is required. Starter pitcher slots are 3,7,5,8,5,3,3,8,8,8,8,8,8,8,6,4 by team, so the slip matters whenever
the two teams' slots differ. Static only; no A/B game was run.

## 4. Player flags and undecoded bytes (static, rosters.py)
| Flag | Players | What sets them apart (average of all 240 in brackets) |
|---|---|---|
| $04 | 10 | 9 starters, 4 of them pitchers |
| $08 slow | 9, all starters | speed 4.4 (7.2), power 8.4 (5.6) |
| $10 runner | 11, all bench | speed 12.3 (7.2) |
| $20 weak bat | 32, 30 starters | contact 4.7 (5.8), power 3.1 (5.6) |
| $40 hitter | 33, all bench | power 7.1 (5.6) |
| $80 can pitch | 48 | - |
The names in use fit. Bits 0-1: only being taken out counts (natural: outgoing Amos and Tommy became 1, incoming Andy and Reed stayed 0).
Arizona slot 5 starts at 2 and so can never return. Roster byte 7 is always $FF, 13 and 15 always 0; pitching bytes 4 and 5 always 0. Byte 14
is 2 in slots 0, 2, 3 and 4 and 0 elsewhere, with two exceptions, so it depends on the slot and has no reader. Pitching byte 7 is only 0 or 2: recovery
class 1 is never used. Korea's slot 2 (PARK) has clutch rating 7, outside 0-4.

## 5. Simulated game restart, 7:$F0ED
Static: reached for a tie after 18 innings, or with chance 5/8 (Random < 5) after each completed inning from the sixth on while the game goes on;
that means the score is tied. Natural: one speed-mode game restarted twice from half 11 (0-0 and 1-1), then ended 0-1. The code replays most
games that reach extra innings. Why is unknown; shorter simulated games is a guess.

## 6. Routines without a caller and data without a reader (static, refs.py, out/refs.txt)
- Every JSR/JMP operand, branch, word and word-minus-one in the ROM was searched for each target. The only references that decode as such are
  the five JSR/JMP to 7:$CB14, all from the dead group 1:$A32A-$A41B. Each plausible word hit (list in refs.txt) was viewed in context: all are
  branches (`D0 D8`), overlapping operands (`20 B2 E2 AD`) or tile/coordinate data. The only indirect jump is InlineJumpTable, whose tables are
  covered by the word search. No counterevidence to code or data status was found; all 20 decode coherently to RTS/JMP.
- 7:$D65F (.reduce_fatigue) is unreachable: every branch before it leads past it. RestPitcher therefore clears fatigue instead of lowering it.
- 7:$CAE3 (dead) is the only reader of 2:$B801 (label tiles): together an abandoned label routine.
- 5:$ACB0 is text in QueueStringList format (first address $2042), not a VRAM packet.
- 1:$A967 is live: password characters (natural). 5:$A6C7, 6:$972C, 6:$A7AD, 6:$ADE2, 4:$9620, 1:$93EE, 0:$AE00, 5:$A3B2 have no reference.
- An address computed at run time from other values cannot be excluded by a search; nothing in the code read here does so.

## 7. Milestones
| Milestone | Result | How |
|---|---|---|
| Bunt | bunt single, hit and at-bat credited | natural, m2 |
| Steal of second and third | both completed | natural, m2 |
| Pinch hitter | Andy for Tommy, batter slot 1 to 9 | natural, m4 |
| Pinch runner | Reed for Amos, speed updated, then stole second | natural, m4 |
| Human-played game | two pads, 6 innings, 115 pitches, 0-1, scoreboard, title | natural, g6 |
| Ten-run lead | visitors 10-0 after bottom 1; home 0-10 at once in bottom 1 | natural, g10, g11 |
| Password | series password typed from a fresh menu accepted, game 1 done; wrong last character rejected; Q accepted for 9 | natural, pw1-pw4 |
| Tournament win | 15 games in SPEED MODE, Canada champion, flag, trophy, pledge, title | natural, tour.py |
Both pads were scripted here, the defence did not try to win, and the tournament used the game's own simulation for every game, so no person-against-computer
championship was played. 100-run ending not tried.

## 8. New original-game bugs
- **Runner without speed.** 7:$D555 gives a walked or hit batter ObjAim but not ObjAbility ($059B+9), and UpdateRunner takes the speed from ObjAbility.
  Before anyone has batted a ball it is 0: a lead-off hit batter who tried to steal stood still between bases and the play had not ended after
  900 frames with the catcher holding the ball (natural, m1). Setting $05A5=208 (artificial control, one byte) made the same inputs end in 396 frames
  with the steal completed. Later in a game the runner has the speed of the last batter who hit a ball (static).
- **Clutch pitcher loses half his speed.** 7:$D136: rating 0 and a random step of 0 gives -256. Artificial ($0535=0, $0487=1, $34=0..11, second
  strike thrown with pads): 4 of 12 trials left PressureBias $FF00 and the next pitch ran 2.76 lines a frame instead of about 5.6. Fourteen pitchers, among them the
  starters of Japan, Chinese Taipei, Hawaii and Italy, have rating 0, so it can happen naturally; not observed naturally.
- Fatigue cleared outright (item 6), pinch-hitter test (item 3), computer throw planner charges a direct throw the relay time (6:$9E64: index
  (last base - target) and 3 is 3, $87; static, intent unknown).

## 9. Accuracy sample
Read: RAM/constants, banks 0 (sequencer, computer batter), 1, 2, 3 (code), 4, 5, 6, 7 code. Not read: the song data (bank 0) and the sprite and picture data lists of bank 5. Checked against raw bytes only where marked raw in corrections or above; otherwise against the instructions in reading-after.asm.
47 corrections; about 30 are wrong statements, the rest missing facts or numbers printed as addresses. No byte or class is affected.
Checked and found right (about 60 names). Bank 0: CmdOctave, ComPlanSteal, ComPlanBunt, ComPlanSwing, PitchoutChance, ComCheckPickoff, StartDemoGame. Bank 1: EncodePassword and
DecodePassword (natural), Password_Edit, TimeStep_Blink, DrawOrderLabel, DrawBatObject. Bank 2: code read, no contradiction found. Bank 3: PowerAnalysis GrowRatings,
DrawPowerTeamFlag. Bank 4: InitTeamPlayers, LoadBatter, SubstOffense, DrawBatterPanel. Bank 5: TeamNeighbours, ConsiderPitcherChange, ConsiderPinchRunner, SetBatterPressure,
Series_RecordResult, StageFieldRow. Bank 6: ReleasePitch, SteerPitch, CheckHitByPitch, ComputePitchPower, RunnerAwaitSteal (natural), DetectRundown, FindOpenBase, FielderOnBase, ThrowingBall,
CoverSpeed, MeetRelay, HoldTimePower, ThrowLoft, LaunchBall, ApplyGravity, ClassifyBallPosition, MoveBall, CheckWall, CheckBeyondFence, DeclareHomeRun. Bank 7: InlineJumpTable, Divide8,
SetSplitScreen, ReadPadOnce, ScoreRun (natural), CheckPlayFinished, EstimateFlyCatch, ClassifyBattedBall, InfieldGroupOffset, InitThrowPlay, MoveObject, InsertByRow, EmitSprite, LoadAnimation,
CheckBatterBox, StealRunnerMask, CheckBallOnBase, Random.
The error rate is highest in one-line summaries of carry results and of table column order, so other such lines deserve suspicion.

## 10. Slips in this pass
- The first two-pad snapshot was exported to the workspace root by mistake; it was my own file and was deleted. The kept one is traces/r1a-2p-first-atbat.snap.
- One daemon was lost when its client was killed by a timeout; the experiment was rerun in full. In g6.py the bunt branch never fired (it compares three counts with two), so
  that game has no bunts; the milestone table does not claim any.
- A framebuffer is empty after a snapshot import until one frame has run; run one frame before grabbing.
