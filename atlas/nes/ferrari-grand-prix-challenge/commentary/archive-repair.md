# Archive repair (2026-12-14)

## Diagnosis
The archive script (`scripts/archive.py`) rebuilds the commented source from the frozen
baseline plus editorial operations. Every non-comment token must either be copied from the
baseline, be a symbol/format/constant token, or be a numeric literal spelled with baseline
characters. The iNES header line in `commentary/source/game.asm` (INesHeader, physical 0..16)
spelled the magic as a quoted string literal (`"NES"`). Quoted strings are only accepted as
include paths, and that string does not occur in the baseline, so archival failed with
"unrepresentable source edit in game.asm".

## Edit
- `commentary/source/game.asm` line 506: the string literal `"NES"` in the header `.byte`
  directive was respelled as the equivalent hexadecimal bytes ($4E, $45, $53), followed by
  the unchanged $1A. The trailing comment now also says the bytes spell "NES",$1A, so the
  reader still sees the meaning. No label, other comment, line count or classification
  changed.
- Backup of the source before the edit:
  `analysis/archive-repair-backups/game.asm.before-nes-literal`. The previous
  `commentary/verification.json`, `audit.json` and `reading-after.asm` were also backed up
  there (suffix `.before-repair`) before the audit regenerated them.
- `archive-options.json`: this document was added to `documents`. The `game` object, the
  other documents, the omitted documents and the `final_fallback` record were left unchanged.

## Verification
- The ca65 assembler emits the same four bytes for both spellings. `romatlas verify` on
  `commentary/source` returned byte_identical true, and the rebuilt image matches
  input/game.nes (SHA-256 0f10d13b...b16, unchanged).
- I reviewed the changed range (the INesHeader region only). Its review entry in
  `commentary/review.json` still describes it correctly, and its source line references
  are still valid.
- The strict editorial audit (`scripts/commentary.py audit`) passed: 889/889 regions and
  1004/1004 units reviewed, editorial audit recorded, byte-identical. The new source hash
  is recorded in `commentary/verification.json` and `audit.json`.
- A probe archive to a disposable /tmp destination returned ok, exact_source,
  byte_identical and editorial_complete all true.

## Residual limitations
- No change to analysis conclusions. The one-byte user-directed Manual fallback at bank 12
  $86DC (L-019) still stands as recorded in archive-options.json `final_fallback`.
- Frozen baselines (`commentary/before`, `commentary/baseline.json`) and the toolkit were
  not modified.
