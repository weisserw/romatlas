# Round 3 - commentary handoff

## Scope covered
Input checkpoint pass-003 (maps/pass-003.json = maps/current.json = analysis/state.json, sha256 82d75c37...).
The map changed since round 2 (pass-002), so:
- The complete round-2 commentary was preserved verbatim under analysis/round-2/commentary/ (diff-checked copy; tools in
  analysis/round-2/tools/; checksums analysis/round-2.sha256; README). Round 1 stays in analysis/round-1/.
- Fresh baseline prepared (`commentary.py prepare .`: 1085 regions, byte-identical).
- Names/comments carried by physical address (commentary/annotations/*.txt); review credit carried by (offset, length, kind).
  Only the 9 entries changed in pass-003 were invalidated and re-reviewed; 53 carried entries were revised for this round's fixes.
Then the whole current source was checked against the standard and the round-2 gaps were closed (details below).

## Readability assessment
Complete for all classified source of pass-003. Remaining unreviewed ranges: none.
- 473/473 routine entries descriptively named; all referenced RAM operands symbolic; 0 generic @skip / Tbl_ / Loc_ labels.
- 1085/1085 scaffold entries status=reviewed, 1196 units; editorial_audit pending (final acceptance only).
- Changed regions: bank 4 $ADBF/$AE06 now code `OrphanJmpSoftReset1/2` (no known entry, explained); bank 6 $A6FB-$A78C music
  patterns 94-100 and $A78D-$BF5F unused fill; bank 7 Padding $F643-$F67F (DMC 64-byte alignment), DpcmSample0 $F680 (512 B in
  region, DMC reads 513 incl. $F880), DpcmSample1 $F880-$FD90, probable unplayed continuation $FD91-$FE2C, fill $FE2D-$FF5F.
- DpcmSample0/1 clash resolved: one symbol set (the map labels, emitted as equates); duplicate annotation labels removed.
- The 3 lone $60 unknown bytes (0x001EA, 0x184DC, 0x1EF1D) keep their honest notes.

## Examples of this round's work
- Bank 3 rope: UpdateRopePhysics documented as a 32-segment chain (bend from camera speed minus hang depth, clamped X slope,
  shrinking Y step, hurt shake from RopeHurtOffsets, hang point -> RopeHangX/Y); $03D6-$03DF named; RopeAnchorX,
  RopeHangDepth, RopeTargetScrollSpeed, RopeGrabTimer, HurtAnimStep, UpdateRopePlayerPose, HandleRopeClimbInput, RopeGrabPoses.
- Concrete defect fixed: hi-score digits ($04F1, 4x8) and names ($0511, 4x5) were swapped in rounds 1-2 (RAM, defaults, Type*
  routines); row-shift operands now `HiScoreNames-5+n,x` / `HiScoreDigits-8+n,x`.
- ClearRamAndVideoQueues uses RamPage0..7 instead of unrelated variable names; bank-4 fighting-enemy phase-0 copies got branch
  labels (@onGround, @playerLeft, @maybeAttack, @notInReach, @checkThrowRange, @checkJumpUp, @chase, @patrol, @probe, @walk);
  type-1 @playerRight was inverted and is now @playerLeft.

## Verification / artifacts
- `python3 /root/romatlas/scripts/commentary.py verify .` -> ok=true, byte_identical=true, source sha256 4d2dbde8...
  (commentary/verification.json, copy commentary/verification-round03.json).
- Reading copy refreshed: commentary/reading-after.asm (`commentary.py read .`); frozen baseline commentary/reading-before.asm.
- Source commentary/source/game.asm rendered by tools/cm.py (new: Padding kind, `opnd` directive) from commentary/before/game.asm
  + commentary/annotations/*.txt (new files r3_changes.txt, b4_phase0.txt); review by tools/cm_review.py.
  Notes: commentary/progress.md (Round 3), commentary/uncertainties.md.

## Unresolved meanings
commentary/uncertainties.md: object-type identities, DefeatCounter0327/PickupCounter0402/Bonus033B consumers, InstrumentTableAlt
users and table extents, game meaning of RopeAnchorX (helicopter position) and of the class-2 "grab" scoring tile (tentative,
not run-time checked), bank 2 $AF6E/$BD47 roles, bank 7 $FD91-$FE2C (sample continuation inferred from bit patterns only).

## Questions for redirect
No new structural question. Optional bounded checks: (1) confirm in the rope stage that A/B or Down-at-bottom shows the reach
pose and that class-2 tiles give the grab score (validates RopeGrabTimer / UpdateRopePlayerPose names); (2) the 3 lone $60 bytes
have no new evidence (keep r02 rejection review).

## Deferred work
- Final editorial audit (`commentary.py audit`) at final acceptance only.
- Fighting-enemy non-walk phases stay described per phase; address-suffixed RAM names with unresolved roles keep notes.

## Toolkit findings
None new; prepare/verify/read worked as documented. analysis/toolkit-issues.md unchanged.
