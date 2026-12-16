# Round 3 redirect handoff (attempt r3-a)

Status: COMPLETED (brief redirect). Input checkpoint pass-003 (maps/current.json == analysis/state.json ==
maps/pass-003.json, sha256 66faeca33959fae69b289e496054fbe9c7a6beafcd174f063bc3817d18a9ab82); ROM sha256
unchanged. Map, state, source, ROM and configured binary untouched; no new checkpoint. Classification
100.00% (24592/24592; unknown complement empty). Records: analysis/redirect/r3-a/ (shooters.py, two result
JSONs). Runtime was natural input-only replay with read-only RAM polling; no RAM patches.

## Findings
F1 MoveFiringEnemy sign test - RESOLVED. Shooters $05A0/$05C0 get OBJ_VY only from EnemySlots2WaveInit
   ($05A0 = $0040, $05C0 = $FFC0; ROM 2024+20..29, copied by StartWaveCommon) and from NegateField16
   in MoveFiringEnemy, which swaps $0040 <-> $FFC0. Every other OBJ_VY writer is bound to other records
   (SteerRecordTowardShip Obj0620, SteerPairRecord Obj05E0/0600, WanderRecord $0560/$0580 via
   AccelerateField, mutant/lander code on $0400, absolute stores to bullets/Obj0540/FallingHumanoid/
   Obj05E0/Obj0600). So the low-byte sign always equals the true sign. Rule: inside the band
   ship Y-$14..+$0C, upper half (Y <= ship Y+4) moving down, or lower half moving up -> VY reversed, i.e.
   the shooter is repelled from the ship's row (source's "probably meant to turn the shooter back across
   the ship's line" is wrong). Natural check (shooters-natural-c0.json, scenario C frames 0-3000):
   VY values seen {$0000 before the first wave init, $0040, $FFC0}; 10 VY changes = wave init, top
   bounce, and in-band reversals consistent with the rule (e.g. frame 387: Y 96, ship 108, moving down ->
   reversed).
F2 Reader of a mutant's OBJ_TARGET_X - RESOLVED: none. All `ldy #OBJ_TARGET_X` sites (4): SteerRecordTowardShip
   (Tmp0 = Obj0620 pair), SteerPairRecord $D7F2 (Obj05E0/0600), AimAxis via AimAtShip (Tmp2 = bullet record),
   IncrementTargetX (RMW on mutants). RetargetRecords writes +$15/+$16 only for $05E0+$20n, n=0..8
   ($05E0-$06E0, not EnemySlots). Variable-Y indirect reads (scan of `(TmpN),y` after tay/ldy z:/iny/dey)
   touch only position/velocity/hitbox/template-copy fields; no absolute $04x6 reads. Hence
   IncrementTargetX on a mutant is an effect-free write. Natural: 660 changes of mutant +$16 in frames
   7000-8216 (shooters-natural-c7000.json), confirming it runs.
F3 Other residuals re-checked, no new method: MutantHoldFlag stays 0 (`sty` at MutantChase executes with
   Y = OBJ_STATUS = 0 after MutantStep's beq); Var_BC/$0100 no reader (r2-a F8, unchanged); enemy names
   and sound identities have no independent identification source in the ROM.

## Leads
- Produced: L10-commentary-r3-corrections READY (low): comment-only fixes for F1/F2 + uncertainties.md.
- Consumed/updated: none. Previous lead outcomes preserved.

## Structural proposals
None. No kind, boundary or provenance change.

## Scenarios
No new milestone (shooter/mutant monitoring reused scenario C and the r2-a natural snapshot). S1-S15
unchanged; no ending exists (S10).

## Rejection review (compact; for stopping)
- Remaining Static code 500 B (pass-003). Claim needed: code (accepted). Decisive evidence: contiguous decode
  inside observed routines/alternate entries; 0 natural fetches outside code starts across A/B/C, r2-a and
  round-3 replays (analysis/round3/replay-log.txt). Rules out: data reading. Strongest competitor: none
  (no trace/reference contradicts). Reachability: no-route items rest on whole-PRG reference scans
  (r1-a SF-2/SF-4, still valid); invariant guards (IRQ, $A1, MutantHoldFlag) re-confirmed; gated tails
  (wave >= 8 cap, PPU buffer overflow, side-pair Y wrap, bullet-3 expiry, P2 bombs, $D8BC/$D8C8) need
  rare natural states; reaching them only moves provenance, never classification, so a further cycle has
  no classification payoff (analysis/redirect/r2-a/static-island-review.md).
- Data blocks (202 $C68D-$C982, 211 $FE59-$FFED): roles/bounds from consumers and fill neighbours;
  sub-structure in source labels; no code reference into either. Nothing further needed.
- Semantic residuals: F1/F2 closed; Var_BC/$0100, enemy names, sound identities have no reader/independent
  source; mechanical descriptions suffice. No useful revised test survives.

## Recommendation
Proceed to final acceptance: final editorial audit (fold in L10 - comment-only, no map change) and
byte-identical verification on pass-003. Another full disassembly/commentary/redirect round is not
justified: no structural or provenance lead is ready.

## Toolkit
No new issues (TI-1..TI-4 unchanged).
