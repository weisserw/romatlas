# Round 7 — disassembly handoff (pass-007, annotation-only)

Status: **done.** ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).
Not declared complete: L-037 commentary part and the final editorial audit remain.

## Input / output
- Input pass-006 (cc21b124...); output checkpoint pass-007, map sha256 cdcfc3c94812a812b126daef7b8c9cdc9a9a483346ec450e3b44b107285800b3,
  verify ok=true, byte_identical=true (analysis/pass-007-verification.json). maps/current.json = pass-007 = analysis/state.json.
- input/game.nes unchanged; toolkit, commentary/ untouched. No toolkit issues found.

## L-037 (map part) — verified and applied
- Verification: r06-a graph_bounds_check.py, window_owners.py, b07b_states.py re-run with identical output; StepAnimation source
  confirms $FF sets AnimFinished and reads no pointer; ROM bytes $B075-$B086 and $B7F3=$FF re-read.
- 3123-3127: evidence now says single-$FF-ended lists, cites the 57-root walk (260 states/157 lists, 6685 B all in Data). Confidence 0.9 unchanged.
- 3129 ($B962-$B981, phys 113010+32): owner = ActorAnim_B95E/B971, level-2 enemy states rooted at SpawnRandomEnemy_10_13 immediates
  ($B093,$B103,$B149,$B1AB,$B237,$B2DF,$B325). Confidence 0.7 -> 0.9 (same basis as sibling walk regions; the lead's 1.0 not taken).
- 3128 ($B7C2-$B7E1, phys 112594+32): owner = list $B781-$B7F3 of state records $B07B/$B081 inside the ActorState_B075 block; no
  reference to these records found, natural use unknown. Confidence 0.7 -> 0.8 only.
- Old text kept as "Previously:". Diff vs pass-006: only these 7 regions, evidence/confidence fields (traces/round-07/diff_check.out).

## Next
- Commentary: L-037 source part (fix the region notes at phys 112594/113010; document $B07B/$B081 and $B35D/$B36B/$B379 as
  unrooted states, $B625 as an unreferenced list tail). Then the final editorial audit/acceptance. L-037 stays "ready" for that part.
