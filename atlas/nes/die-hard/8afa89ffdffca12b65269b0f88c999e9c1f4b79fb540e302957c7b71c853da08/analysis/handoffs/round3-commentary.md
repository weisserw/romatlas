# Round 3 commentary handoff - COMPLETE (current-source readability)

- Checkpoint: pass-004. maps/current.json == maps/pass-004.json == maps/pass-003.json ==
  commentary/baseline.json (map sha256 b9306eca...9731); analysis/state.json == commentary/phase1-state.json.
  Frozen baseline unchanged, so no rebase: existing round-2 commentary resumed in place (prompts/commentary.txt).
- Build: commentary/annotation/run.sh (game.asm generated only; edits in the database).
  Pre-edit copies: scratch/game.asm.pre-r3, scratch/names_r2.pre-r3.py, scratch/names.pre-r3.py.
- Verification: commentary.py verify -> ok, byte_identical true, game.asm sha256
  8bf5906c6b5508564cade37c6de115c10c102ef5d2930231ad52305d9c0e832d. dupcheck clean.
  Reading copy refreshed (commentary/reading-after.asm). input/game.nes unchanged; toolkit untouched.
- review.json: 1056/1056 rows reviewed, 860/860 units reviewed (all carried; no layout change);
  editorial_audit still pending (final acceptance gate).

## Changes this round (names_r2.py "round 3" section + FILE_HEADER in names.py)
- $C7D0 boundary note rewritten with the round-3 rejection rationale: no reference of any kind,
  no fetch (only the rts dummy read of PC+1), no table reach, no fill/alignment; unreachable rts vs
  stray $60 byte cannot be discriminated (precedents need jump-table refs or 16-bit operands);
  decoding alone is not evidence, no data role -> kept unknown (L2-001 rejected). Row summary updated.
- Elevator facts from round2-redirect.md: TransitionMask ($0788) = stop mask, bit (L+1) = stop at
  level L, cleared on arrival; TransitionMode ($0789) = 0 / $01 up / $FF down. TransitionStateA
  header now describes the confirmed ride (floor-30 run 32 -> 31 -> 30); TransitionStateB header
  names elevator B (by symmetry, not separately exercised).
- Readability fixes: UpdateTransitionMask header and two misleading inline comments ($B018, $B03E)
  rewritten to describe the direction reversal correctly. File header notes round 3.
- uncertainties.md: round-3 section ($C7D0 terminal unknown rationale; elevator B unexercised).

## Unresolved
Unchanged from round 2 (commentary/uncertainties.md): $C7D0 role (terminal, 1 byte); unused routines'
purpose; bank-2 $8B70-$8B8F; inner tile-script/trigger-list formats; story-flag bits; inferred fill.

## Next
No further classification work possible for $C7D0 without new evidence. Final editorial audit
(commentary.py audit) is the remaining separate gate. No toolkit issues added.
