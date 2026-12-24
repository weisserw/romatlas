# Round 1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
Checkpoint: maps/r1-disassembly.json, generated/r1-disassembly (byte-identical). Current: analysis/state.json, maps/current.json.

## Read first
analysis/investigation.md (method, structures, open questions), analysis/progress.md (per-bank table), analysis/scenarios.json.

## Architecture
Main loop dispatches $047B (30 states; handlers 7:$CC52, banks 7:$CCAC), substate $047C. Bank switch 7:$C14E. Inline-parameter helpers:
$C232 jump table, $C1E5 VRAM packets, $C5C4 (4 bytes), $C7EF/$C811/$C840/$CA89 (2 bytes). Key RAM: $0487-$0489 count/outs, $048A half-inning,
$048B/$048C scores, $04EB/$04EC COM flags, $0746 tournament game.

## Limits to keep in mind
- 100% is structural. 5682 decoded instructions were never fetched; 20 routines have no located caller.
- Labels are evidence-graded guesses where no consumer was found, notably the tables under L-002 and state 28/29.
- Many scenarios are artificial-state; do not cite them as natural reachability.

## Next
1. Commentary: start with bank 7 (dispatch, helpers), then bank 6 (play engine).
2. Leads L-001 to L-003 are ready. Submitting a real password would exercise 1:$A8A2-$A966.
3. State 28: look for a computed or restored write to $047B.
4. NES input must use `buttons:[...]` (TI-001); trace only short windows (TI-002).

## Tools
analysis/tools: up.sh/playd.py/px.py (play daemon), walk.py, build.py, apply.py, unobs.py, check_static.py, L.py; routes/ holds the input scripts.
apply.py rebuilds the map from an empty one, so it would erase annotations added later. Do not run it after commentary starts.
