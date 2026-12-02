# Round 3 commentary handoff

Status: COMPLETED (current-source readability for all classified source on pass-003).
Final editorial audit not run (reserved for final acceptance; review.json
editorial_audit = pending).

- Input checkpoint: pass-003 (maps/current.json == analysis/state.json == maps/pass-003.json,
  sha256 66faeca33959fae69b289e496054fbe9c7a6beafcd174f063bc3817d18a9ab82). Changed from the
  round-2 baseline (pass-002), so the ENTIRE round-2 commentary directory was moved intact to
  analysis/round-2/commentary/ and a fresh baseline prepared with `commentary.py prepare`
  (commentary/before, baseline.json, phase1-state.json; 259 scaffold entries).
- Buildable source: commentary/source/game.asm (ca65, single file, 8588 lines).
- Reading copy: commentary/reading-after.asm (refreshed with `commentary.py read`).
- Verification: `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- Tools: commentary/tools/build.sh regenerates source from before/game.asm + tools/ann
  (apply.py; ann/30-round3.txt holds new round-3 blocks); review_round3.py rebuilds
  review.json units on the frozen scaffold, carrying round-2 credit by physical range.

## Carry-over and invalidation
Annotations keyed by CPU address ([0,1,0,1] view = physical range) re-applied to the pass-003
baseline: output identical to round 2 except 7 region headers (Static -> Observed) and the
three new .org pieces of region 104 in SteerObj0540 ($D8BC/$D8BE/$D8C8); byte-identical, so all
carried names/comments were re-verified. No kind/boundary change -> nothing invalidated.
259 entries reviewed, 526 units.

## L9 applied (lead marked verified)
- OBJ_09 -> OBJ_PALETTE (+9 & $23 = OAM palette bits 0-1 / priority bit 5); OBJ_ATTR -> OBJ_FLIP
  (bit 4 = h-flip $40; bit 0 = v-flip $80, never set, static path); OBJ_TILES -> OBJ_TILES_HI/LO
  (high byte first; hi >= $80 ROM tile list, else consecutive tiles from lo). DrawMetasprite
  header rewritten (it wrongly put palette/priority in OBJ_ATTR).
- LanderPickup: on-screen window 3-6 px right (was 2-6); off-screen lander (RngState >= $A0)
  takes the highest-numbered humanoid 256-511 px ahead of the camera (ring distance, page 0 as 2
  when CameraXPage = 1); `sec`-less on-screen loop quirk; runtime confirmation noted. Branch
  labels renamed (@offscreenDistHigh, @distNotNegative, @distHighNonzero) + inline comments.
- Song 0 loaded at game start (trace-confirmed) in MusicUpdate header; no "never loaded" wording
  remains. Obj0540 drawn as a small saucer; all special groups spawn naturally; SteerObj0540
  notes its two unfetched pieces. Var_BC / $0100 = $0F: written, no reader found (mechanical).

## Readability sweep
All 414 global labels checked for a describing comment; 146 had none directly above - mostly
table groups, fall-through fragments and jump stubs covered by their owner block. Added headers
for real helpers that only had a misleading neighbouring block: Negate16, StoreDelta,
DeltaPositive/Negative/FromCenter, IncrementTargetX (renamed from IncrementField16),
StoreVelocityPair, EnemyKindsAdvance, RequestBackdropFlash, FacingFromVelocity, DrawShip,
DrawLasers, AddXWithSectorWrap, SetPulse1AndNote, SetPulse2AndNote; TurnInProgress rewritten.
Stale RAM names fixed: ScannerWork -> BurstFrac ($0380), ScannerDelta -> BurstDeltas ($03A0).
0 automatic labels, no raw memory operands.

## Unresolved meanings (commentary/uncertainties.md)
Enemy game names beyond Defender-style mechanics; sound identities by ear; MoveFiringEnemy
low-byte sign test; MutantHoldFlag dead path; consumer of a mutant's OBJ_TARGET_X
(IncrementTargetX); Var_BC/$0100 purpose; remaining ~500 B Static code is provenance only.

## For redirect
No structural question. Optional only: whether anything reads a mutant's OBJ_TARGET_X.

## Remaining gaps
None in readability scope. Classification 100% (unchanged). Editorial audit pending for final
acceptance. No new toolkit issues.
