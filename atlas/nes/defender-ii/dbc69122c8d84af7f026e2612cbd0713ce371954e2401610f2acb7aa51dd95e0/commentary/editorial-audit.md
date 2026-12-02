# Final editorial audit (pass-003)

Date: 2026-12-02. Checkpoint pass-003 (maps/current.json sha256 66faeca3...ab82),
ROM sha256 dbc69122...5e0 (unchanged). Source: commentary/source/game.asm.

## Scope
- Final editorial cleanup per commentary/prompt.md "At final acceptance".
- Valid review credit reused: 259 scaffold entries and 526 units were already
  reviewed in round 3; no whole-source reread or cosmetic rewrite.
- Revisited only places with changed evidence (lead L10, redirect r3-a) or a
  concrete inconsistency found by the targeted scan.

## Checks performed
- L10 locations: MoveFiringEnemies header and in-band logic, IncrementTargetX,
  MutantPickAxis header, MutantChase/MutantSteerHorizontal, OBJ_TARGET_X equate.
- Stale names: OBJ_09, OBJ_ATTR, bare OBJ_TILES (as a symbol), IncrementField16,
  ScannerWork/ScannerDelta: none left in source or review summaries.
- Superseded claims: "never loaded", song 0 "stop", SF-5, "observed play",
  "unclear", "guess": none left in source. The "1P game" strings in review.json are
  in frozen phase-1 evidence and already carry the round-2 attract-demo correction.
- Raw numeric address operands in instructions: none (all RAM/IO operands symbolic).
- Address-only labels: only intentional record-group names (Obj0540-style
  templates/routines) and Var_BC, both explained at their definitions.
- TODO/FIXME/??? markers: none. Adjacent duplicate comment lines: none.
- Static-provenance wording: every source comment calling code unreachable,
  static only or unfetched sits on a region that is Static in pass-003; the 35
  Static code chunks were sampled for an explanation of the gating condition.
- Header overview and uncertainty notes checked against the current state.

## Findings fixed
1. MoveFiringEnemies: the "probably meant to turn the shooter back across the
   ship's line" guess was wrong. Now: a shooter heading toward ship Y+4 inside the
   band ship Y-$14..+$0C is reversed, i.e. pushed away from the ship's row; testing
   only the low velocity byte is exact because VY is only $0040 or $FFC0.
2. IncrementTargetX / MutantPickAxis / OBJ_TARGET_X: nothing reads a mutant's
   OBJ_TARGET_X, so the increment has no effect (was "unclear").
3. MutantHoldFlag: inline notes at the store (Y = OBJ_STATUS = 0) and the
   always-taken branch before the dead zero-VX path ($E1D4).
4. Wave-bonus multiplier cap ($CCF1, $CD2D) and AwardHundreds player-2 path
   ($CEE0): one-instruction Static tails now explained inline; DrawScorePair
   nibble constants $F0/$F1 described.
5. review.json: three unit summaries updated; source line references remapped
   after the edits and checked against the unit labels.
6. uncertainties.md: three items moved from "Still open" to "Resolved at final
   acceptance".

## Accepted residual uncertainties
(details in commentary/uncertainties.md)
- Enemy group identities beyond Defender-style mechanics (Obj0540 tentatively a
  baiter; other special groups keep mechanical names).
- Sound-effect identities inferred from requesters only.
- Var_BC and $0100: written, no reader found.
- Scanner scaling constants and some timer periods are read, not tested.
- About 500 bytes of Static code: reachability/provenance only (no static route,
  invariant guards, or rare states); classification is unaffected.
- The audit tool cannot judge prose quality; this review is the editorial judgment.
