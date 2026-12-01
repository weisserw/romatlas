# Round 1 - redirect handoff (attempt r1-a1)

Status: phase COMPLETE (not terminal). Two ready leads for one disassembly/commentary cycle:
L-007 (provenance Static -> Observed, map refinement) and L-008 (commentary corrections).
No map, ROM, source or binary change in this phase.

## Checkpoint and counts
- Input: pass-001 (maps/pass-001.json, map sha256 cb1f7eef…3dc; analysis/pass-001-verification.json
  byte_identical) + commentary source sha256 78ca85b4…ad70 (commentary handoff complete).
- Classification: 100% (Code 15837 = Observed 9687 + Static 6150; Data 16164; Padding 783; CHR 8192).
  Unknown complement ledger: empty (0 bytes) - nothing to disposition.
- Proposed (L-007, not yet accepted): 3658 Static code bytes in 66 regions -> Observed
  (artificial scenarios); Static would fall to 2492 bytes. No kind/boundary change proposed.
- Research dir: analysis/redirect/r1-a1/ (scripts e1..e6c + logs, observed_new_starts.json,
  static_to_observed.json, entry_edges_into_new_code.json, cov_before_pass001_starts.json,
  snapshots r1_boss.snap / r1_s2p9.snap / r1_s0p11.snap for emulator.snapshot.import).

## Findings
F1 (L-005 verified). l005_audit.py lists every Code region that ends without rts/rti/jmp before
Data/Padding: exactly one, $D032 `beq $CFFE` after `lda #$00` (always taken) -> Data $D034-$D04B,
which has consumers `lda $D034,x`/`$D035,x` at $CFE1/$CFE6. Runtime: all 1781 new instruction
starts are inside Static Code regions on their linear-decode boundaries; none in Data.

F2 (Q5, $06FF). The only writer in PRG is `sta $06FF` at $8053 in TitleLoop with A=$FF (checked
absolute, abs,X/Y bases $0507-$06FF, (zp),Y stores, stack). So LivesEnabled is $FF before any game;
the zero branches ($B2AF `ldy #$06`, the skipped life decrement) are unreachable without external
RAM modification. Commentary says "set only at reset" - correct to "every TitleLoop entry".

F3 (L-001 / Q1). No reference to $AFE3/$AFE2 in any form: LE words (none), split immediates
(`lda #$AF` sites at $AD43/$AEBB/$AEDE only build $AF8F/$AF2F palette pointers), RTS-trick pushes
(only $96F8 in ObjectsThink), all six `jmp (Temp0)` tables (scene, tally task, tally bonus,
object handlers, $D744, $B2ED) contain no $AFE3. NMI modes are gameplay / title / bit0 tally /
bit1 static only. Result: the scripted scene $AFE3-$B0C6 is orphaned (unreachable); still Static
code by its own table-dispatch contract. Note IntermissionScoreLine $B0C7 is live (read at $B190).

F4 (L-006 / SC-10). Ending audit: @next_regular_stage ($8142) wraps StageIndex 12 -> 0, adds 8 to
LoopStageOffset (mod 256, no compare), increments StagesCleared, then StageRestart; WaitStageEvent
has only bonus A / bonus B / clear / death handlers. No ending exists in reachable code; the boss
clear (F6) uses the same path. A high-loop runtime test adds nothing (straight-line path).

F5 (Q2). Falling to Y>=$D0 on a normal stage enters bonus B: observed with ordinary Right/A input
falling into the pit of part 9 on stage index 2 (after an artificial checkpoint route), and with
PlayerY=$C9 on stage 1. In bonus A the same fall ends in death ($8196) that returns to the saved
stage with lives unchanged; bonus-A time-out ($8357) triggers that fall. Bonus B clear returns to
the saved stage ($8134).

F6 (Q3, boss). Stage index 2, PartIndex 11: boss enters (BossFlags $40), patrols and fires
BossShots; touching the item at PlayerX~$AC/PlayerY=BossY sets ThrowItemFlags $80 (+1000 popup);
A throws (flags $F8, bit3 = hit); boss stunned (bit2) bobbing ~$60 frames, walks off right; then
EventFlags $10 countdown -> $40 clear -> tally. Commentary reading confirmed. Boss handlers
$D359-$DB89, BossLogic $D4C3-$D715 and @boss_frame $841A now observed.

F7 (attract demo, SC-09). Title times out at FrameCounter+1=5 ($AECB) -> $806C demo setup ->
stage 1 driven by DemoInputScript (index +2 per step, lives 0); Start aborts via $85D9. Natural.

F8 (tally). Stage-clear sequence after the jingle ($B543-$B57C, TallyNmiFrame + 4 tasks) observed
for stage groups 0 (items x4), 3 (minutes-left x2: $0590 at 8:08), 6 (enemies x20), 9 (special).
Earlier campaigns had tracing disabled during clears, which is why it was Static.

F9 (L-002 scope). $983F-$986D is live (types $0E/$0F boss helpers, from $979F/$97A3); $C9D3,
$C9E0, $C9ED are called (jsr at $D27F, $8752, $A86A). Only $982A-$983E (+ callee $9899-$98B2),
$C9B9-$C9D2 and $CF1D-$CF20 have no reference of any form.

## Ready leads (analysis/leads.json)
- L-007 (map refinement): apply provenance Observed to exactly the observed runs in
  static_to_observed.json, splitting partial regions; evidence text must say artificial scenario.
- L-008 (commentary): spec edits listed in the lead (LivesEnabled, boss, PlayerFall, bonus paths,
  demo, tallies, L-001/L-006/L-002 conclusions); then annotate.py, review_update.py, verify.

## Lead status changes
L-001 resolved-negative; L-002 resolved (scope corrected); L-005 verified; L-006 resolved-negative;
L-003/L-004 deferred (semantics only, already split by consumers in commentary).

## Deferred avenues (with reasons)
- Last-page goal boxes (SC-15; static $A97B-$AA4C UpdateLastPageBoxes, $8E96): reached the page on
  stage index 0 but no box item collected by random play or hovering on Items X/Y. Missing fact:
  how HitInfo is produced for last-page items (hit test vs Items X/Y, ScrollFine, OAM). Next
  recipe: read the item hit test in UpdateItems/PlayerCollisions, then place the player
  accordingly from r1_s0p11.snap with tracing on (expected: LastPageItemIndex set, $A97B+ observed,
  goal box -> EventFlags $10). Value: provenance/semantic confirmation only.
- Remaining 2492 Static bytes (after L-007) are ordinary-gameplay branches (rising platforms to
  bonus A $AAD8.., mid gate $8F30.., item variants $9F5C.., object behaviours, 2P-only text
  bumps $B427/$B504, warm boot $802C) plus the orphans of F3/F9. Classification does not depend
  on executing them; further sweeps would be coverage polishing with diminishing returns
  (E6b/E6c added 0 instructions).
- Other bosses (stages 5/8/11): same BossLogic code with boss index Y (0-3); no structural question
  depends on them (code already observed for index 0). Optional, same route as SC-11 with $0050=4/7/10.

## Toolkit
TK-003 (trace overhead ~15x even with capacity 0) added to analysis/toolkit-issues.md. Toolkit not
modified. The live serve daemon (scratch/rpcd.py, /tmp/ra4283.sock) keeps running; its trace
aggregates were cleared once for speed (pre-redirect coverage saved in the attempt dir).
