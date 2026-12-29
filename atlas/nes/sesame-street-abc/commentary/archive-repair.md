# Archive repair

Date: 2026-12-28. Scope: this workspace only. The toolkit, ROM, maps, state and frozen baselines were not changed, and no disassembly was redone.

## Diagnosis
The archive stores the annotated source as edits that refer to a baseline generated from the map. New quoted text is not allowed, because that would copy game data into the archive. The baseline reads text regions from the ROM image with `.incbin`, but the annotated source spelled six of them out as quoted strings. The script stopped at the first one, in `game-select.asm`.

## Edits
Each table now uses `.incbin` slices of the image, as the baseline does. The bytes and labels are the same.

| Table | File | File offset | Bytes | Slices |
|---|---|---|---|---|
| `WheelMenuStrings` | wheel.asm | 10222 | 120 | 6, one per mode name |
| `SplashMenuStrings` | splash-menu.asm | 17806 | 67 | 3, one per level name |
| `ThreeLetterWords` | screen-data.asm | 27207 | 516 | 1 |
| `ThemeSongLyrics` | title.asm | 30280 | 422 | 1 |
| `GameSelectStrings` | game-select.asm | 31702 | 50 | 3, one per string |
| `CopyrightStrings` | game-select.asm | 32212 | 292 | 13, one per credit line |

- Every menu, level and credit slice has a comment saying what it holds. The table comments were kept, with a note that the text comes from the ROM image.
- The edits were made in `annotations/`, and `source/` was built from them with `../analysis/tools/srcgen.py`. Before the edits, that build reproduced the existing source and review records exactly.
- `review.json` was refreshed with `../analysis/tools/review.py`. The text of 6 records changed, one per table; the other 885 are the same apart from line numbers. The six tables were reviewed again and this is noted in `editorial_audit`.
- `../archive-options.json`: this document was added. The game entry and the other selections are unchanged.

Earlier versions of the edited files are in `../analysis/archive-repair-backups/2026-12-28-strings/`. They are local only.

## Verification
- The source rebuilds byte-identically.
- The strict editorial audit passes: 891 of 891 regions and 533 of 533 units.
- A test archive to a disposable directory returned `ok`, `exact_source`, `byte_identical` and `editorial_complete`, all true.

## Limitations
- The exact text can no longer be read in the source. It is in the local image, at the offsets above.
- Only the changed tables were reviewed again. The limits of the round 3 review still apply.
- Two bytes (files 12787 and 25491) are still data by the user's authorization, not by proof. See [uncertainties.md](uncertainties.md).
