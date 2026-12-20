# Round 6 disassembly handoff (pass-006): user-authorized residual fallback

- Input: pass-005. Output: checkpoint `pass-006` (maps/pass-006.json, generated/pass-006, analysis/pass-006-verification.json).
  `ok: true, byte_identical: true`; map sha256 9258a530d354bea6137656383a6f16ef52f54f736b11a70ab701208a202e66e4. Input ROM hash unchanged.
- Evidence-backed classification: 262158 / 262160 bytes (unchanged).
- User-authorized Manual fallback: 2 bytes. Unknown: 0 bytes.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown) — 2 of those bytes are the authorized fallback, not proven.

## Change
| Range [offset,length] | CPU | Region id | Lead |
|---|---|---|---|
| [128622,1] | 15:$F65E | 1193 | L-002d |
| [131052,1] | 15:$FFDC | 1194 | L-002b |

- Both: generic Data, provenance Manual, confidence 0.1, no label, meaning unknown.
- Each is a lone unreferenced $60 byte. Whether it is a stray RTS or data is still unresolved; the review in
  analysis/handoffs/round-005-redirect.md stands. The user authorized this exception to structural proof for these two bytes only.
- PRG 15: Data 960 -> 962, unknown 2 -> 0. Other banks unchanged. Regions 1192 -> 1194; the map diff shows only these two additions.

## Records
- Script analysis/tools/apply_fallback_r006.py; output analysis/disasm/r006/apply.txt and mapdiff.txt.
- Pre-pass state: traces/scratch/state-pre-pass006.json.
- L-002b and L-002d are now "fallback-authorized (question unresolved, not verified)", history kept.

## For commentary
- commentary/ was not touched and still reflects pass-005. In generated/pass-006/game.asm the only differences are two added
  `Data; Manual` region headers. Notes on these bytes should say "user-authorized fallback, meaning unknown" and give no role.
- No disassembly leads are ready. No toolkit issues found.
