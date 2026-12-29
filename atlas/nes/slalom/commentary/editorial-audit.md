# Final editorial audit

Result: accepted on baseline pass-002. The source rebuilds byte-identical, and all 742 entries and 242 units are reviewed.

## Scope
- Reread in full against the code: the ten code modules and `ram.inc`, `constants.inc`, `hardware.inc`. Picture and lookup tables
  inside them were skimmed.
- Sampled: `music_data.asm`, `course_data.asm` and `metasprites.asm` (headings, labels, pose tables, the race song).
  A script checked object counts, course usage lists and course names against the tables.
- Not repeated: identifying poses from images and songs from their use.

## Contradictions corrected
- `HoldGameOverScroll` waits longer than the first Game Over frame, not shorter.
- `ResetMenuTimer` allows 1,029 frames, not about 1,280.
- `MusicRepeat`: a nested repeat would not jump; it replaces the outer phrase and count. No song nests repeats.
- `HideSpritesFrom` ignores Y, so the old note on `ldy #$25` in `StatePaused` was wrong.
- The soft-fall note in `UpdateRivalSkier` sat on the opposite branch.
- A slow skier on a mogul loses any vertical speed; the old note said nothing happens.
- The time bonus uses only the seconds digits; whole minutes are ignored.

## Other changes
- Raw operands with a known role now use symbols: player states, buttons, tiles, record sizes, headings, sprite offsets.
- Notes added at quirks: the lost edge test for pad 2 on attract screens, the shared number of `PLAYER_CRASHING` and `SFX_LAND`,
  the fall into `Negate16`, and the row trick in `ShowCourseIntro`.
- `TextMountainNames` became `TextMountainSnowyHill`, and 23 repeated section-list sentences became one heading.

## Left as is
Small tuning numbers explained beside their use, bit masks, and inferred purposes listed in `uncertainties.md`.

## Coordinator follow-up: text rows
`scripts/archive.py` refuses string literals that the generated baseline does not contain, so the source could not be archived.
The 61 text rows (captions, course names, initials, copyright notices) and the iNES header are now `.incbin` slices of the local
`image.nes`, the form the baseline uses. Each slice covers exactly the bytes of the old row, zeros included. Labels name the text, and short
notes describe rows that had no label of their own. Instructions, other data and line numbers did not change, and review locations
were compared line by line.
