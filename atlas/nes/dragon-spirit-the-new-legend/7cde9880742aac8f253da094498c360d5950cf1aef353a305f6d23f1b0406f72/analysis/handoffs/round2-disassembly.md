# Round 2 disassembly handoff - FINISHED (incomplete: 4 B unknown)

Input pass-002 -> output checkpoint pass-003 (maps/pass-003.json, analysis/pass-003-verification.json:
ok, byte_identical; map sha256 38ea1bdf...2604). state.json == maps/current.json.

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).  (exact 99.9985%)

## Done
- L009 verified/applied: 7655 B code, banks 11/13/14/15 (211 regions; 46 Observed sub-runs from r1-a1
  artificial traces S09/S11, rest Static). closure2.py reproduced byte-identically.
- L010 verified/applied: 15502 B data, 64 ranges (rationale per range in region evidence).
- L011 accepted structurally: bank 14 $D9D9-$DA47,$DA61-$DA8A code + $DA48/$DA54 tables; reachability unknown.
- Verification: analysis/round2/verify_proposals.json (0 conflicts, 694 traced starts on grid,
  0 fetches in data, no control flow into data).

## Open
- L012 (4 B Unknown): bank 13 $B618-$B61A, bank 14 $C15C - ambiguous code-vs-data, no references.
- L005 ending: state-12 maiden scene hangs from r1-a1 snapshot area0_clear_state12.json even without
  the $47 patch; joypad polled; exit condition unknown (redirect: trace state-12 object scripts; ops
  $FD75-$FDB4 / $F01D). Area-9 stone room ($9601) frontier unchanged.
- Commentary: ~23.3 KB newly classified regions in commentary/ source need labels/comments
  (object-VM opcode handlers, stage ops, death effects, text records). Map labels for new tables left
  null to avoid colliding with commentary-defined names (ObjOpTableHi etc.).

Toolkit: no new toolkit issues found (analysis/toolkit-issues.md TK-001..006 unchanged).
