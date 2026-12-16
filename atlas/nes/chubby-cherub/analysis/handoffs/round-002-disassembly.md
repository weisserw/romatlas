# Round 2 - disassembly handoff

Status: phase COMPLETE (single pass, easy gains exhausted). Not terminal: commentary must be refreshed.

ROM classification: 100.00% (40976 / 40976 bytes classified; 0 bytes unknown).

## Checkpoint
- Input pass-001 (map sha256 cb1f7eef…3dc). Output **pass-002**: maps/pass-002.json
  (sha256 93eae6b1cd6e9daaab39b7aba730b8c764fd66c163b4a36861595976a4b234c3), generated/pass-002,
  analysis/pass-002-verification.json: ok, byte_identical true. map.validate ok. state.json saved,
  maps/current.json == pass-002.
- Counts: Code 15837 = Observed 13577 + Static 2260; Data 16164; Padding 783; Image (CHR) 8192; 433 regions.
- Byte-kind map identical to pass-001 (verified per byte); only provenance changed and regions were
  split at instruction boundaries (360 -> 433 regions).

## Work done
1. L-007 (verified/consumed): 3658 bytes Static -> Observed in 66 regions (27 split). Starts re-verified
   against the live serve coverage and linear decode. Evidence per piece says "natural unpatched"
   (attract demo E2/E2b) or "artificial/patched scenario only" (E1/E3/E4b/E4c/E5/E6) or mixed.
   Script analysis/disasm-r2/apply_l007.py, pieces l007_pieces.json.
2. L-002 correction recorded in evidence; $982A-$983E and $C9B9-$C9D2 now separate Static regions (unreferenced),
   $983F-$986D and $C9D3-$C9F9 Observed.
3. R2-E7/E7b (SC-17, artificial, from r1_s0p11): resolved the redirect's missing fact (item hit test uses
   OAM sprite coords) and collected last-page boxes: goal box -> EventFlags $10 -> $50 clear; spawn paths
   $A9FF/$AA02. +232 bytes Observed (UpdateLastPageBoxes $A97B-$AA34, $885C erase step, $8ED3, $976D).
4. $AA01/$AA02 skip-byte overlap (like $8613/$861E) kept in linear decode; TK-004 recorded.

## For commentary (next phase)
- Regenerate against pass-002: region starts changed (many new region boundaries inside former
  Static regions; no kind change). Labels unchanged (14 map labels).
- L-008 (from redirect) still ready; L-009 (new) gives last-page box semantics and the $AA02 entry.

## Remaining / deferred
- 2260 Static code bytes: ordinary branches not exercised (rising platforms -> bonus A $AAD8.., mid gate
  $8F30.., item variants $9F5C.., object behaviours, 2P text bumps, warm boot $802C) + orphans
  ($AFE3-$B0C6, $982A-$983E/$9899-$98B2, $C9B9-$C9D2, $CF1D-$CF20). Classification does not depend on them;
  further sweeps are coverage polishing only. Other bosses (stages 5/8/11) optional, same code.
- Gameplay checklist analysis/scenarios.json SC-01..SC-17; ending SC-10 unavailable (none exists, L-006).

## Toolkit
TK-004 added (analysis/toolkit-issues.md); TK-001/TK-003 unchanged. Toolkit not modified.
Live daemon scratch/rpcd.py (/tmp/ra4283.sock) still running with the pass-002 map loaded.
