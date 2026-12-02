# Round 3 — disassembly handoff

- Scope: independent review of the redirect r2-a1 L-009 proposal ($B912). No gameplay: scenarios had
  stopped yielding gains, and no unknown bytes remained apart from this one.
- Input checkpoint: pass-002. State restored from analysis/state.json; existing regions preserved.
- Output checkpoint: **pass-003**. Files: maps/pass-003.json, generated/pass-003 and
  analysis/pass-003-verification.json (ok=true, byte_identical=true, map sha256 fe8c2146dae1a3be...).
  analysis/state.json is saved, maps/current.json is exported (identical to state), map.validate is ok,
  and analysis.unknown is empty.

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

## Decision on L-009
- Physical 63778 (bank 7 $B912) is annotated as 1-byte Code (redundant RTS): Static, confidence 0.5,
  region id 808, reachability none known, not Observed.
- Basis, all constraints together:
  - Its bounds sit between Code on both sides inside PitStateCrewWalk ($B911 RTS; $B913 is the
    target of BEQ at $B8CA).
  - It is a complete official instruction that duplicates the preceding return.
  - No reader: the idxscan re-run found none, and the runtime watch saw only RTS dummy reads.
  - It is not alignment, a fill run or a table neighbour.
  - No other unread inline non-code byte and no other `60 60` pair exists in this ROM.
- Residual uncertainty: an unread pad/data byte is not disproved, and no runtime test can
  discriminate. This is noted in the region evidence. Reclassify if a reader is ever found.
- leads.json: L-009 is verified (round-3 attempt recorded). No leads were produced.

## For commentary
- Update the $B912 note in commentary/source/game.asm: it is now a Code region. The name
  PitStateCrewWalk_dead_rts is optional. Fix the stale wording "next routine starts at $B913":
  $B913 is the auto-walk arm of the same routine.
- Editorial audit still pending.

## Open (breadth/reachability only; classification complete)
- S-012 natural race finish, S-013 time-trial failure branch, and a runtime sighting of bank 6.
- Caller-less helpers: 7:$BFB8, 10:$B81E, 10:$AB70, 12:$A253, 14:$8016/$8056/$806D/$80FC.
- Toolkit: no toolkit issues found (analysis/toolkit-issues.md, TI-001..003 unchanged).
