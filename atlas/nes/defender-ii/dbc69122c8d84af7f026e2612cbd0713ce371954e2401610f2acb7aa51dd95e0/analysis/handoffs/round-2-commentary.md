# Round 2 commentary handoff

Status: COMPLETED (current-source readability for all classified source on pass-002).
Final editorial audit not run (reserved for final acceptance; review.json
editorial_audit = pending).

- Input checkpoint: pass-002 (maps/current.json == analysis/state.json == maps/pass-002.json,
  sha256 f660299080e4b722beb66e4cfb72db4601c43a0cc2bb75548cddfa201e6cfc7c). Changed from the
  round-1 baseline (pass-001), so the ENTIRE round-1 commentary directory was moved intact to
  analysis/round-1/commentary/ and a fresh baseline prepared with `commentary.py prepare`
  (commentary/before, baseline.json, phase1-state.json; 256 scaffold entries).
- Buildable source: commentary/source/game.asm (ca65, single file, 8512 lines).
- Reading copy: commentary/reading-after.asm (refreshed with `commentary.py read`).
- Verification: `commentary.py verify` -> ok, byte_identical true (commentary/verification.json).
- Tools: commentary/tools/build.sh regenerates source from before/game.asm + tools/ann
  (apply.py); edit_round2.py records the round-2 edit batch; review_round2.py rebuilds
  review.json units/source lines on the frozen scaffold.

## Carry-over and invalidation
Annotations are keyed by CPU address in the fixed [0,1,0,1] view (= physical range).
Re-applied to the pass-002 baseline they produced source identical to round 1 except the
region header/.org/.reloc lines of the 15 split regions, and it rebuilt byte-identical:
all carried names/comments re-verified against the same bytes. No kind/boundary change,
so no record was invalidated; review credit carried by physical containment.

## Scope and readability assessment
All 256 scaffold entries reviewed (header, PRG code/data/text/padding, vectors, CHR note);
523 units. 414 global + 425 local labels, none automatic (the 51 remaining @loopN/@skipN
were named by role); 221 equates, no raw memory operands; record fields symbolised.
Round-1 weak spots closed: every sound-effect routine is named and described by sound
number and requester, with a full sound table at PlaySound; enemy movement helpers have
per-routine explanations (steering rules, velocity magnitudes, sector convention, random
gating); velocity/tier tables documented with value ranges. Several round-1 comments were
wrong and are fixed (SpawnSpecials timing sense, ShipThrust fractions, RetargetRecords
offset rule, StartMaterializeIfNoLive role, SteerObj0540 @storeVY, AimAxis sign label,
mutant helper names). Example names: SpawnAwayFromShip, MutantSteerHorizontal,
SfxAbductStart, NoiseHumStart, Pulse2SfxDispatch, FireCursor ($AC), TurnEndPending ($36).

## L6 applied
$C00A extent; $A1 invariant 0 / ScoreAreaSwap tail unreachable; $F90A-$F919 = 16 unread
bytes (SfxSweepA/B at $F91A/$F926); wave-end steps confirmed (1 per 11 frames); Lives $54,x;
no ending (waves repeat, tier cap 3); Obj0540 tentative saucer/baiter; specials spawn only
when WaveClock < TierSpecialTime and records in use < TierSpecialLimit; header/demo wording.
Lead L6 marked verified in analysis/leads.json.

## New finding (correction to redirect SF-5)
Song 0 IS played: MusicUpdate sends song 0 through @song0Reset ($FD4D, silences triangle and
pulse 2), which falls through into @loadHeader, so MusicIndex[0]/header $FE5D are read. Sound
$10 (requested by StartGameFromMenu) is the game-start tune, not "stop". $FD4D-$FD52 is
Observed in natural play. Data classification unaffected.

## Unresolved meanings (commentary/uncertainties.md)
Enemy group identities beyond Defender-style names (Obj05E0/0600, Obj0620, wanderers,
shooters); sound identities inferred from requesters only; LanderPickup off-screen page
test; MoveFiringEnemy low-byte sign test; MutantHoldFlag dead path; Var_BC write-only;
OBJ_09; $0100=$0F.

## Structural/evidence questions for redirect (no structural change proposed)
1. Evidence only: confirm song 0 loading at game start (bounded trace of reads of
   $FE59/$FE5D after the second Start); update SF-5 wording in records.
2. Reachability only: LanderPickup off-screen branch ($E07B-$E0A3) - trace a natural pickup
   by a lander outside the visible sector to confirm the page rule.
3. L7 (deferred): natural Obj0540 spawn for SteerObj0540 provenance.

## Remaining gaps
None in readability scope. Classification remains 100% (unchanged). Editorial audit
pending for final acceptance. No new toolkit issues.
