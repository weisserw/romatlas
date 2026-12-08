# Round 3 disassembly handoff - FINISHED

## Checkpoint
- Input: pass-003 (262156/262160). Output: **pass-004**, map sha256 19e7ad9c755c5cc818c66e0ba176c103da29ad5fb63e5e31bbca75d8bdb37d9b,
  analysis/pass-004-verification.json ok=true byte_identical=true. state.json saved, maps/current.json exported, map.validate ok.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Per-bank: see analysis/progress.md "Round 3 disassembly pass" (bank 13 now 6354 code / 1838 data; bank 14 7162 / 1030).

## L012 decisions (accepted; each evaluated independently)
- bank 13 $B618-$B61A (file 0x1b628, 3 B) `stx $0F; rts`: Code, Static, conf 0.6. Exact bounds, operand semantics (slot cursor,
  same as Shot_Spawn exit $B6C4, the only other `86 0F` in bank 13), jsr->jmp edit mechanism; data competitor unsupported.
- bank 14 $C15C (file 0x1c16c, 1 B) `tay`: Code, Static, conf 0.5 (weaker). Y-only NtAddr_Step contract + ROM tay-dispatch idiom +
  LoadPalette/LoadPaletteY dual entry; $A8 is not fill; data competitor unsupported.
- Reachability not claimed (no caller known; not Observed; not dead). Region comment: "L012: no caller known; reachability unknown".
- Scripts: analysis/round3/apply_l012.py; conflict check analysis/round3/trace_conflicts.py/.json (0 conflicts in all saved traces).
  Ending route S10-S12 had no trace captures; not repeated.

## For commentary (next)
- commentary/source/game.asm still shows the two blocks as "Unknown ... .incbin"; re-prepare from pass-004 and label them
  (suggested Player_FireSpecial_OrphanTail, NtAddr_StepA) with "no caller known" notes.
- Apply L013 ($D2DE / $D4C9 are length-prefixed PPU blocks for PpuBuf_AppendBlock) and the r2-a1 gameplay facts
  (castle sub-stages 9-13, type $8B contact warp, MainState $1A ending, area-end text needs A then B; MS0E name tentative).

## Status
Incomplete overall only in editorial terms: every byte is structurally classified, but the commentary update and final
editorial audit / byte-identical verification remain. No toolkit issues found this pass (analysis/toolkit-issues.md unchanged).
