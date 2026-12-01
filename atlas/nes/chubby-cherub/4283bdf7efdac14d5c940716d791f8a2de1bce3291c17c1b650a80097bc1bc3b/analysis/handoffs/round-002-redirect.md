# Round 2 - redirect handoff (attempt r2-a1)

Status: phase COMPLETE (not terminal). Two ready leads for one disassembly/commentary cycle:
L-010 (provenance Static -> Observed, map refinement) and L-011 (commentary updates).
L-003/L-004 resolved. No map, ROM, source or binary change in this phase.

## Checkpoint and counts
- Input: pass-002 (maps/pass-002.json sha256 93eae6b1...34c3, byte_identical) + commentary
  game.asm sha256 0d9e3931...98ec (round-2 commentary complete).
- Classification 100%: Code 15837 = Observed 13577 + Static 2260; Data 16164; Padding 783; CHR 8192.
  Unknown complement: empty (0 bytes).
- Proposed (L-010, not accepted): 1300 Static code bytes -> Observed (artificial scenarios); Static
  would fall to 960 bytes in 82 runs (analysis/redirect/r2-a1/residual_static_after_l010.json).
- Attempt dir: analysis/redirect/r2-a1/ (scripts e1..e6, ptr_groups.py, static_cov.py,
  check_bounds.py, labels.py, residual.py + logs/JSON). Screenshots scratch/r2_*.png.
- Note: trace.clear at the start of E1 reset the live session's coverage aggregates; earlier
  coverage is preserved in r1-a1 / disasm-r2 files. static_observed_r2.json is authoritative for L-010.

## Findings
F1 SkyPaletteAux ($6D) has no reader. HourPaletteAux ($A786) is 16 zero bytes, so $6D is only ever
   written with 0 (StageRestart, SetSkyColor, DrawIntermission). Static audit: no zp/abs/indexed/
   indirect operand in the classified code can address $6D (zp,x bases: Snd* $BD+, PlayerVars $4F
   bounded to $5F, Temp4,x; abs,y bases ScoreDigits/HighScoreDigits/Temp0 bounded by cpy #6;
   (zp),y pointers are ROM/RAM tables, none built as $006D). Runtime (E1): Read-watch on [$6D,$6E)
   over 3 artificial hour roll-overs = 0 reads; control [$6C,$6E) saw ClockFrames reads.
F2 Bosses 1-3 (E2, SC-18): StageIndex 5/8/11 bosses enter/attack/stun like index 0; BossY =
   184/184/152 = BossYTable[1..3]. @start_entry $D642 runs at every boss start (bvc on bit6).
F3 Table extents (ptr_groups.log): every pointer group in $A1C7-$A63C and $B8BD-$C818 tiles its block
   exactly with uniform strides; last segment is one full record; value domains match (0-32 pages,
   0-15 layouts); PopupTileCounts+1 = string lengths. LastPageData = 8 records/group because
   PickRandomBox masks AND #7; boss stages share empty LastPageCells/LastPageData groups; bonus
   stages share empty ObjectPlacements. "Tails may include padding" is resolved: no padding.
F4 Bonus-B item overflow (E3, SC-19): ItemPageLists has 16 entries; StageIndex 16 reads $A1E7/$A1E8
   (=01 02) as pointer $0201 (PaletteBuffer+1); page values $12/$30 -> layout pointers $0000 and
   $9000, so bonus-B item records come from zero page / code bytes. Runs on every bonus-B entry.
F5 Part-10 setup (E5): RandomTriplet 5,0,1 and ObjectAux5F8[0,1,5]=$FF (PickRandomBox markers).
F6 Mid gate (E6): collecting all part-5 items shows the gate item; touching it -> MidGateOpen $FF,
   +500, SfxGateItem, DrawMidGate. (Scroll did not resume within 120 frames; not pursued.)
F7 Later-stage sweep (E4): rising platforms, stage 9-11 special item, object handlers Chaser2/
   WanderShooter/Type13/Basic15/Ambusher/Dropper and many PlayerCollisions branches executed.

## Ready leads (analysis/leads.json)
- L-010: annotate the 58 runs in static_observed_r2.json as Observed (artificial; splits at run
  bounds, verified by check_bounds.py: 619 starts, 0 off-boundary). Expected Static 2260 -> 960.
- L-011: spec edits (1)-(5) listed in the lead; then annotate.py, review_update.py, verify.

## Residual ledger after L-010 (960 Static code bytes; all bytes classified)
Grouped by disposition (exact runs: residual_static_after_l010.json / residual.log):
1. Orphans, no reference of any form (L-001/L-002 audits, r1-a1 F3/F9): SceneScriptFrame/Steps
   $AFE3-$B0C6 (200 B), ObjWanderOrJump $982A-$983E + ObjProbeAbove $9899-$98B2 (47), SfxUnusedCE81
   $C9B9-$C9D2 (26), SoundUpdateIfDemo $CF1D-$CF20 (4). Code by their own contracts; unreachable.
2. Gated by a value never produced in ROM (r1-a1 F2): LivesEnabled=0 intermission variant $B2AF-$B2B0.
3. Ordinary-play branches with known but costly/rare prerequisites: warm boot $802C; early-game
   death checkpoint arm $81D8-$81EB (StagesCleared < $18, PartIndex >= 3) and other WaitStageEvent
   arms $818F-$8221; pause $85F7;
   score overflow / extra life $86DD-$874C; BinToBcd carry $855D; clock hour-tens/time-out
   $A6B6/$A6E4; power drain $A741; 2P/game-over/tally text variants $B427-$B88A; title input $AF1C;
   riding platform $899A, item-touched variants $9F5C; boss-throw geometry $D944-$DAD7; collision
   corner cases $D113-$D2CA; music $D063; bonus-B goal $DBA5.

## Rejection review (residuals not proposed)
- Claim considered: further provenance upgrades / any classification change for groups 1-3.
  Decisive evidence: these bytes are already Code with Static provenance on contract-based decoding
  (pass-002 evidence); the only possible change is provenance. Group 1: exhaustive reference audits
  (direct, LE pointer, split immediates, RTS pushes, all six indirect-jump tables) found no entry ->
  no runtime test can observe them without registers.set, which would prove nothing natural. What it
  rules out: natural reachability, not the code role. Competing interpretation (data) is excluded by
  coherent control flow ending in rts/jmp and consistent RAM symbol use. No revised test helps.
- Group 2: the only writer of $06FF stores $FF; observing the branch needs a RAM patch, which adds
  only artificial provenance; the round-1 decision stands on the unchanged writer audit.
- Group 3: each needs a specific situation (score near overflow, hour-tens roll, two players, exact
  throw geometry). Bounded artificial routes exist (e.g. patch score/clock/2P flags), but each adds
  a few bytes of artificial provenance only, with no classification, boundary or commentary
  question depending on it; E4/E6 yields concentrated where mechanics were unvisited, the remaining
  ones are scattered branch arms. Deferred as diminishing returns, not exhausted: recipe = patch the
  named RAM precondition from s1start with trace on for <=120 frames.
- Open semantics (uncertainties.md): ScrollStatus intent, enemy identities, music/SFX identities and
  life-icon naming need external knowledge of the game, not ROM evidence; no actionable method.
- Gameplay checklist: SC-10 ending remains unavailable (no ending code; stage 12 wraps). All other
  milestones visited, including bosses 1-3 and the mid gate this round.

## Toolkit
TK-005 added (trace.configure rejects kinds:null). TK-003 trace overhead still dominates runtime
(~2-3 traced frames/s). Toolkit not modified. Live serve session (scratch/rpcd.py) left running,
trace disabled.
