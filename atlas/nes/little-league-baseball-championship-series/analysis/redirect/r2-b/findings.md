# Redirect r2-b findings (round 2, input: r1-disassembly map, sha256 b6286e65..., round-2 commentary)

Marks: **static** = read from bytes; **natural** = pads only from power on, traces/menu.snap or traces/r1a-2p-first-atbat.snap; **artificial** = RAM patched, patch given.
Run: `analysis/tools/up.sh`, then `bg.sh NAME`; output in `out/NAME.out`. Labels come from analysis/scratch/sym/g.lbl (ca65 -g of commentary/source). Scripts that
`load` a daemon snapshot need its maker first: conf, crash = qa; match0 = qf; watch = qg3; on3 = qd; held = qt. emulator.reset in qe clears them all. match0 and on3 are also kept as traces/r2b-series-all-human.snap and traces/r2b-2p-runner-on-third.snap.
No map change is proposed.

## 1. Accuracy sample
130 of 130 entries checked, verdicts in sample.txt: 0 wrong, 3 imprecise (1:DrawRowPosition, 4:TeamFlagTiles, 4:SplitDecimal).
| Bank | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Entries | 15 | 15 | 15 | 15 | 15 | 15 | 20 | 20 |
| Wrong | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Imprecise | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
No bank reached two wrong entries, so no further comments were drawn. With 0 of 130 the 95 % upper bound of the overall rate is about 2.3 %; per bank (0 of 15 or 20) it is only
about 14 to 18 %. The checks were by reading, by the same kind of reader as the commentary.

## 2. Questions
**a. 2:$BBE5, natural (qa, qa2).** Yes. MapStep went 1 -> $FF in the frame of the double press. The next frame the jump table gives $C280 (a true instruction boundary, CLC inside
SendMapStrip); it copies the staging buffer to $2007 during display and returns. Main state stays 13 and MapStep $FF for the 360 frames watched; the main loop, NMI and
frame counter go on, the stack is level, the picture is destroyed. A, B, Start, Select, Up on both pads and a second double B change nothing: a soft lock, ended only by reset.
Controls: pad 2 one frame later with both still held returned to the mode menu; separate taps gave MapStep 0 with both choices taken back. Capture r2-b-map-softlock.png.

**b. 4:$AB98, natural (qb, qb2).** Yes, and it is the ordinary case, not a rare one. After two pitches California's SID (slot 3, energy 144 of 152) was replaced by LAMONT (slot 9) from the bench:
SavedStamina of slot 0 went 8 -> 144, slot 3 kept 152. Bringing SID back gave him 152, and slot 0 then got LAMONT's 104. Static: the slot is PrevInningScore >> 4, so slot 0
below 16 runs. A trade inside the lineup saves correctly (static). A pinch hitter for the pitcher uses place 18 for either side (static).

**c. BounceSpin, static plus natural and artificial (qc, qt).** Never nonzero at 6:$B5EB. Ten stores exist. 1:$AAEE is always followed by 1:$AC37 (= 0) in the same contact; 6:$ADA4 (= 2) by
6:$ADC3, where A is the 0 returned by SetAnimation; four others store 0 and the two at 6:$B644/$B64A only run when it was nonzero. Natural swing: stored 0, cleared. RandomIndex
$34 := 17 (artificial): 12 stored, cleared, 0 at the bounce. Natural throw: 2, then 0. LaunchBall, called between, does not read it.

**d. 0:$B2BE, runner natural, computer defence artificial ($04EC := $80) (qd).** Yes, two rolls. Pitch 1: first roll 3 against 3, no; second roll 1 against 3, pitchout, and the pitch was thrown with
aim, mid, late = 2. Pitch 2: rolls 3 and 4, no pitchout. So the chance is about 1-(1-p)^2: 3 in 8 becomes about 61 % if rolls are independent (Random walks a fixed table).

**e. 0:$ACF2, natural (qe).** Yes. Power on, first demo teams 4 and 3; Start at a chosen frame returned to the title; the next demo had TeamId 12 and 12. Expected odds about 1 in 16: side 0 is always
an even number, side 1 must draw the same number with the low bit clear. Capture r2-b-demo-same-team.png.

**f. 5:$9DC3, natural (qf).** All sixteen teams entered for people, pad 1 switches the first side (California) to COM, A. The sides are exchanged and the "2" label under SPAIN is replaced by "1"
at X $C0, Y $D0 instead of $B0, $C0. It is readable and complete, shown for one second. The code loads LabelY+1 as X, so a slip is likely; intention cannot be proved. Capture r2-b-label-shift.png.

**g. Simulated walk, natural (qg, qg2, qg3).** The walked batter never reaches base. `sta ObjState+9` = $FF in ResetSimulatedRunners is unconditional (static). One walk was caught in seven simulated games (the same one in qg and qg2), with a runner on second: BB count +1, object 9 set by InitRunnersForPlay, removed by ResetSimulatedRunners, no new
runner. New: the runner on second was then on *home* (BasesOccupied $04 -> $01), heading for first. The cause also acts at strikeouts: in five natural strikeouts with a
man on first and fewer than three outs he stood on second for the next batter ($02 -> $04). PlaceRunnerOnBase advances ObjToBase, and only FinishPlay settles it. A runner on third must then
restart from home without scoring, and a computer substitution must give a base too (both static). Affects SPEED MODE results only.

## 3. Other points and milestones
- **Field shift display, natural (qm).** Down twice opens the panel, twice more enters it; Left raises, Right lowers with wrap; INF D.P., OUT SHORT shown. Settings 1/1 move the four infielders
  by (20,26) (-12,10) (-20,26) (12,10) and the outfielders by (100,50) (0,56) (-100,50) against the same swing without them. Capture r2-b-shift-squeeze.png.
- **Squeeze, natural (qm).** Runner on third breaks with Down+B, batter bunts: run scores, batter safe at first, 1-0; no sacrifice counted because he was not out.
- **100-run ending, artificial (qh; Score $048B := [99,0], runner on third, same squeeze).** GameOver at 100 in the top of the first, scoreboard, title. The scoreboard shows "00": the hundreds are never drawn there.
  Capture r2-b-100-runs.png.
- 5:$A75C: settled by bytes, the value read is 0.
- 4:$ACF3, static: the menu offers only men on base, and ObjLineupPos names the same place before and after the change, so a runner always matches. The computer's path was not traced.

## 4. Classification
No counterevidence. Every address reached by a wild path ($C280, $B9E8 table reads) falls on a boundary the map already has, and PrevInningScore, LabelY and SpeedClassByContact read past their neighbours
only as data.
