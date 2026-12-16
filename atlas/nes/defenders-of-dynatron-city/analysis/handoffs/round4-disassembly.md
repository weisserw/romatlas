# Round 4 disassembly handoff

Input checkpoint pass-003 -> output checkpoint pass-004 (maps/pass-004.json, generated/pass-004,
analysis/pass-004-verification.json: validate ok, generate ok, verify ok=true, byte_identical=true,
map sha256 ac3a71b1bfd7c2167203a6f726db24e53fff18b2a8d6361bab2fec1b88d036ea). State analysis/state.json,
export maps/current.json.

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

## Changes (analysis/round4/apply4.py, apply4.log)
- L-024 verified: Data Static 116944..116962 (b14 $C8C0-$C8D1), 18-entry table; replaces the 17-byte region.
  Extent from consumer index domain: $C8AE path X 0..$10, $C8AA path LDA #$11/BNE -> X=$11.
- L-025 verified: generic Data Static 124772..124790 (b15 $E754-$E765); replaces the 16-byte region; tail of
  116-byte record 2 parallel to record 1 (stride $100, ends `e8 15` / `b6 15`).
- No other region changed. Commentary/ not edited (commentary phase should refresh the two table comments).

## Residual unknown (exact; all L-026, blocked with accepted rejection review)
- 104716 (b12 $98FC) `60`
- 112686-112687 (b13 $B81E-$B81F) `a9 f4`
- 117364 (b14 $CA64) `60`
- 118866 (b14 $D042) `60`
- 124937-124938 (b15 $E7F9-$E7FA) `18 60`
Missing fact: a new reference, consumer or execution, or a policy ruling on unreferenced RTS after JMP.

## Gameplay / toolkit
No emulator run (scenarios.json R4-gameplay-status). Toolkit unchanged; no new toolkit issues
(analysis/toolkit-issues.md, TK-001 standing). Outcome: incomplete (7 unknown).
