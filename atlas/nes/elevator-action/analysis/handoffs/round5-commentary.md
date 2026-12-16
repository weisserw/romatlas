# Round 5 commentary handoff

- Phase: commentary, round 5.  This was a single pass and it is complete for the current source.
- Input checkpoint: round5-pass-001 (maps/current.json = analysis/state.json = maps/round5-pass-001.json, sha256 a9a118ab...6401).
  The map changed from round 4 (provenance only), so the whole round-4 commentary was archived first.
  The archive is analysis/round-4/commentary/ (diff -r identical).  The moved original was diffed again and deleted, so
  scratch/ is empty.  The round 1-3 archives were not touched.
- Then `commentary.py prepare` was run fresh from round5-pass-001 (849 regions, byte-identical).  tools/, progress and
  uncertainties were carried over and annotations re-applied.  Before the round-5 edits, the instruction-level diff to
  round 4 was empty (only region headers and splits changed).  All 10 new split points were checked, and no header or
  label is detached from its code.
- Fresh checkpoint: round5-commentary-001.  Files: maps/round5-commentary-001.json (map = round5-pass-001, unchanged),
  generated/round5-commentary-001, analysis/round5-commentary-001-verification.json (ok, byte_identical true).
- Commented source: commentary/source/game.asm (sha256 a4e00bc1...07e4aa).  A fresh `commentary.py verify` gave
  byte_identical true.
- Reading copy: commentary/reading-after.asm, refreshed at handoff.
- To reproduce: run `python3 analysis/round5/r5_commentary_edits.py commentary/tools/ann` (idempotent; already applied),
  then `python3 commentary/tools/annotate.py` and `python3 commentary/tools/review.py`.

## Scope / readability assessment
- Classification is unchanged at 100.00% (40976/40976; 0 unknown).  Code 19329 (Observed 18359 / Static 970), Data
  13583, Image 8064.  The map was not modified.
- All classified source is covered.  Round-4 names, comments and review credit were carried by address.  There are 0
  raw absolute or branch operands.  The only address labels left are the 8 generic Data_XXXX blocks, each with a note.
- Changed regions were re-reviewed:
  - CheckWalkAhead/CarPositionClass ($9906-$99BC): the jump-only use, return codes and exact pixel windows are now
    stated.
  - CheckRoofCrush/CheckPitCrush ($9B81-$9C52).
  - The CarUpdate crush-contact block ($CADD-$CAFD).
  - TestElevCrushMark ($D169).
  - TaskEntry_10/12 in-door windows ($D32A, $D4AC).
  - PlayerStand door scan ($D75D-$D8C0).
  - PlayerCrushed ($E23A).
  - EnemyCrushed ($EE79).
  - Game session 2P loops ($BB2B-$BC9A).
  - PlayLife restart ($BE56-$BEF1).
  - @SentBackUp ($C07B-$C0BD).
  - SndCmdSetSweep ($F9EB) and SoundSeq_17/27.
  - The file intro: ElevFlags bits 5/6 and the ObjFloor door floors.
- Wording for code that ran only in r4-a1 runs is "executed only in RAM-patched (artificial) runs".  Natural
  reachability is never claimed.  The stale "$D4EC never executed" and the "edge push and MarkCar still static" notes
  were removed.
- review.json: 849/849 entries reviewed (review_round 1: 356, 2: 118, 3: 188, 4: 127, 5: 60) and 1007 units.
  editorial_audit is intentionally pending.
- Gate (readable explanations and consistent symbols across all currently classified source): MET.

## R6-L2 consumed (analysis/leads.json: status consumed)
- (a) e6 corrected: enemy bullets killed the waiting player, and the bottom-floor pit can be stood in.  The CheckPitCrush
  crush, @Bit0Window and the 6 px edge pushes are cited to the artificial r4-a1 P1 run.  ElevFlags bit5 is a per-frame
  crush mark: it is set only by the two crush tests and cleared after every CarUpdate.  Renames: TestElevCalled ->
  TestElevCrushMark, @ClearCallBit -> @ClearCrushMark, @HalfSpeed -> @AlternateStep (the car alternates down/up steps).
- (b) Door scan contract: the scan runs when the one-shot idle animation ends, on door objects 13-16 with floors $F2-$F5.
  ObjFloor is now declared 17 bytes; this is a comment change only.  Facing rule: $9D needs right, $9E needs left, and
  |dx| < 4.  Inside, the player stays for 150 ticks or leaves when the pad points away, and leaving scores 500.  Rename:
  @DoorRightSide -> @CheckLeftFacingDoor.
- (c) The $D4EC in-door window is explained: an object in a door cannot be shot, and a bullet 8-15 px away on the side
  opposite its facing stops there.  It is cited to r4-a1 P3 (artificial).
- (d) The sweep command $F4 is used by the gameplay music (SoundSeq_17 $FD7A, SoundSeq_27 $FF54), about 1340 frames
  into the tune.
- (e) PlayLife returns once per life.  The 2P switch and alone loops are cited to P4 (forced deaths), except $BC95.
  The restart beside a pending door is DoorX+/-8, facing by DoorX bit7.  The sent-back tail is explained.

## Unresolved
- Unexecuted parts of these routines:
  - $9C07 (linked-car remap)
  - $996B/$9996/$99A7 (car-below windows and link remap)
  - $CAE9 (the alternating crush step)
  - $D887 (Right-press exit while facing left)
  - $D385/$D39C (enemy in-door window, facing right)
  - $BC95
  - the enemy pit-crush jmps $E8B1/$E974/$EC62
- The crush-contact reading is tentative ("holds the car on the squashed object").  The MoveDown/MoveUp label
  directions were not re-checked against ElevVelocity's sign.
- The game meaning of the CheckWalkAhead/CarPositionClass codes remains tentative.  Nobody checked whether other sound
  sequences use $F4.
- Unchanged from earlier rounds:
  - Generic data: $D270, $E676, $F2EC/$F2F4, $F34A, $F378, $A281, $973A and the $C55B tail.
  - The EnemyActionTable end and the BuildingRowIndex/BuildingAttrRows ends rest on adjacency only.
  - Natural reachability of all artificial-only paths has not been established.
  - Static code is 970 B.

## Leads / toolkit
- R6-L2 consumed.  No new leads.  Toolkit: no new issues (TI-001..TI-007 unchanged, analysis/toolkit-issues.md).
