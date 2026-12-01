# Final residual fallback record (user-authorized, batch-only)

Date: 2026-12-01. Input checkpoint pass-003 -> output checkpoint pass-004.

## Authorization
The goal workflow ended at a justified terminal INCOMPLETE handoff (3 unknown bytes; see final-coordinator.md).
The user explicitly authorized a batch-only exception, valid only when at most 10 physical ROM bytes remain
unclassified: mark the remaining bytes as generic Data with UNKNOWN meaning using map.annotate with Manual
provenance. The user instruction overrides the workspace rule requiring further structural proof for these
residual bytes only. It is a user-directed fallback, not an observed or statically proven data role.

## Exact ranges (verified as the complete unknown complement before editing)
| Physical offset | Length | CPU view | Region id | Kind / provenance / confidence |
|---|---|---|---|---|
| 0x001EA (490) | 1 | bank 0 $81DA | 1098 | Data / Manual / 0.1 |
| 0x184DC (99548) | 1 | bank 6 $84CC | 1099 | Data / Manual / 0.1 |
| 0x1EF1D (126749) | 1 | bank 7 $EF0D | 1100 | Data / Manual / 0.1 |

Script: analysis/disasm/r04/apply_fallback.py (refuses to run unless the complement equals this list and is <= 10 bytes).

## Prior ambiguity (unchanged by the fallback)
Each byte is a lone $60 directly after a terminal instruction. No branch, jump, jsr, pointer, RTS-trick (addr-1),
pha/pha/rts push, table, indirect-vector writer or RAM-copy reference was found. $60 is both the rts opcode and the
blank-tile/fill value, so code vs data stayed materially ambiguous. Rejection reviews: round-02-redirect.md,
round-03-redirect.md (analysis/redirect/r02/residual-refs.json, convention.json, analysis/redirect/r03/avenues.json).
The bytes may equally be unreferenced rts instructions. No meaning, label or evidence-backed role is claimed.

## Result
- Unknown complement 0 bytes; 262157 bytes evidence-backed (Observed/Static), 3 bytes Manual fallback (reported separately).
- ROM bytes unchanged; map.validate, store validate ok; pass-004 byte_identical (analysis/pass-004-verification.json).
- Commentary: each byte has an honest comment in commentary/source/game.asm and a review entry stating the fallback;
  commentary/editorial-audit.md has a separate fallback section. Audit passed (commentary/audit.json).
