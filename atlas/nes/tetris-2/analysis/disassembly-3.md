# Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof for the nine remaining bytes only. The [pass-002 map](../maps/pass-002.json), current export and loaded store matched before editing. Their physical complement matched the authorized list exactly, below the ten-byte limit. These are half-open hex file ranges including the iNES header in the offset.

| PRG bank | Manual Data ranges |
|---|---|
| 0 | [$00872,$00873), [$008C8,$008C9), [$00994,$00995) |
| 4 | [$08B86,$08B87) |
| 6 | [$0C2B0,$0C2B1), [$0DA3D,$0DA3E) |
| 8 | [$10071,$10072) |
| 9 | [$124D7,$124D8) |
| 13 | [$1A225,$1A226) |

The user authorized generic Data of unknown meaning. Applied map.annotate with Manual provenance, confidence 0.5 to reflect ambiguity, IDs 1384–1392. All 1,383 earlier records remain identical. The [R2 review](redirect/r2-placement/review.md) and [bank contexts](leads.json) still apply to D1-RESIDUAL. Seven bytes after arrays, one before an array and one adjacent to a return each permit a literal marker or spare RTS. Structural interpretation remains blocked pending an independent use or entry. The exception makes no claim of execution or non-execution. No new research, gameplay or lead tests. [Coverage](scenarios.json) remains 4,423 starts and 9,474 instruction bytes including 3,640 edited-only.

Internal store totals are 43,798 code and 218,362 non-code, including nine Manual bytes. The 16-byte header, PRG banks 0–15 at 8,192 bytes each and CHR banks 0–127 at 1,024 bytes each are fully classified with zero unknown in each bank. PRG code counts in bank order are 3479, 0, 1254, 105, 3745, 0, 6997, 3314, 4608, 2222, 332, 0, 7713, 6092, 3929, 8. All remaining bytes are classified as non-code.

Configured server validation passed before and after annotation. Saved state, exported current map and [checkpoint](../maps/pass-003.json) share SHA-256 0cb29746de33ad5ddab54f60ce6e4a1fe6f11a43f503d4657106f40bde56cfe7. Stock validation and [verification](pass-003-verification.json) passed. [Generated source](../generated/pass-003/game.asm) rebuilt byte-identically to input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Preserve the pass-002 commentary and audit before reviewing pass-003.
