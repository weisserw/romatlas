# Handoff: round 3 disassembly

- Status: **COMPLETE pass; ROM classification incomplete (2 bytes).** Checkpoint `round-03-disassembly`
  (maps/round-03-disassembly.json, sha256 9d554f63...05b2; analysis/round-03-disassembly-verification.json
  ok=true, byte_identical=true). State analysis/state.json, export maps/current.json.
- ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown). Per-bank table in analysis/progress.md.
- Changes (analysis/round-03/tools/annotate_r03.py): metadata only, 0 bytes.
  - Region 506 ObjSpeedTable $F330 (Data 2 B) and region 338 FindSolidObjectX $F332 (Code): evidence note on the
    data-in-code overlap. HoppingThief (bank 6 $ACEA, A=1) reads entry 1 = $F332-$F333 (`lda #$00`).
  - Region 520 $E521 LatchSlideFromJoypad: confidence 0.6 -> 0.8 (constraints a-d); reachability unknown, not dead.
- Leads: L-R3-01, L-R3-02 and L-R3-03 verified. L-R3-04 ($8512-$8513) is blocked and was not retried.
- **For commentary:**
  - State the effective HoppingThief initial speed: $00A9, because the $01 stored to ObjSpeedXHi is overwritten.
  - Correct EnterSubMap to "map 6+n, n=1..2 (maps 7, 8)", and fix uncertainties.md "sub-maps 6-8".
  - Note that LandGfxBankTable entry 6 (bank 0) is never read.
  - Note that SubMapSpawnIndex's base $DFCE is the rts byte, which is never indexed.
  - Mention the $E521 confidence raise.
  - Details are in analysis/investigation.md, round 3.
- Residual: bank 3 $8512-$8513 (`a9 07`) remains Unknown. The rejection review in round-02-redirect.md was accepted.
  Reopen only with new entry evidence.
- Gameplay: no new runs; all milestones S01-S08 were already visited.
- Toolkit: no new toolkit issues found. TK-001 and TK-002 are unchanged (analysis/toolkit-issues.md).
