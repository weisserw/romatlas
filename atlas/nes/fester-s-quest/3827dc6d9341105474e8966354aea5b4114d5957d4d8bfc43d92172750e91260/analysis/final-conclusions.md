# Final conclusions (Fester's Quest, US NES, sha256 3827dc6d...0260)

Date: 2026-12-15. Final checkpoint: pass-004 (maps/pass-004.json = maps/current.json =
analysis/state.json, sha256 f44500c7...7113). analysis/pass-004-verification.json: ok, byte_identical.

## Classification
- Map coverage: 262,160 / 262,160 physical bytes have a region (0 unknown).
- Evidence-backed (Observed/Static) classification: 262,159 bytes (99.9996%). Code 23,482 B
  (8,520 Observed / 14,962 Static), Data 104,891, Padding 2,714, Image (CHR) 131,072, header 16.
- **User-directed manual fallback, reported separately: 1 byte.** It is NOT evidence-backed.

## Manual fallback record (retain)
- Authorization: explicit user instruction for this batch only — when at most 10 physical ROM bytes
  remain unclassified after the terminal incomplete handoff, mark them as generic Data with unknown
  meaning and Manual provenance. This overrode the workspace rule requiring further structural proof
  for these residual bytes only. It is a user-directed fallback, not an observed or statically proven
  data role.
- Validated residual before applying (gap scan of state/map and analysis.unknown): exactly
  [{offset 82516 (0x14254), length 1}] = bank 5, CPU $8244, PRG context [10,11,14,15].
- Applied: map.annotate region 607, kind Data, provenance Manual, confidence 1,
  label b5_ManualFallbackByte_8244; validate/save/export; checkpoint pass-004 byte-identical.
  No ROM byte changed.
- Prior ambiguity (unchanged, lead L-013; analysis/handoffs/round-2-redirect.md and
  analysis/redirect/r2-a1/): the byte decodes as an RTS opcode immediately after the JMP that closes
  BuildingMaze's input loop and before the code at $8245. No branch, call, pointer, immediate pair,
  indexed base, page reader or observed fetch reaches it; ROM-wide idiom censuses gave no precedent
  for either a dead terminator or orphan inter-routine data. The code-vs-data question remains
  materially ambiguous; the byte may well be an unreachable routine end. The Data label records the
  fallback only.

## Commentary and verification
- Commentary on pass-004: fresh prepare, round-2 notes carried by physical range (round-2 copy
  preserved at analysis/round-2/commentary/, round-1 at analysis/round-1/commentary/).
- review.json 607/607 rows and 1,594/1,594 units reviewed; editorial audit reviewed
  (commentary/editorial-audit.md, analysis/handoffs/final-commentary-audit.md).
- `commentary.py audit`: ok, byte_identical true, editorial_audit true (commentary/audit.json);
  `commentary.py verify`: byte_identical true; reading copy commentary/reading-after.asm refreshed.
- Toolkit `store validate` and `map validate`: ok. Toolkit issues unchanged (TK-001..TK-003,
  analysis/toolkit-issues.md).

## Remaining open questions (semantic, not classification)
See commentary/uncertainties.md: $8244 role; tentative object/boss/sound names; Boss1Unused* owner;
Obj0A solid-tile behaviour; L-007 per-byte data meaning; some single-use scene ids kept numeric.
Gameplay coverage: analysis/scenarios.json (bosses 1-5 and building mazes 0-5 visited artificially).
