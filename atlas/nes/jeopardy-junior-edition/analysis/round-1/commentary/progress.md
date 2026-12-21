# Commentary progress

## Round 1: complete for the current phase-1 map
- Scope: all four banks, all 639 regions, 751 review units. No ranges remain.
- Operands: symbolic except 546 plain immediates (239 are zero) and four zero-page compares in `DrawCategoryTitle` and `BoardFrame`. Labels: 742 global, 664 local, no numbered placeholders.
- Checks: `verify` byte_identical true; `audit` passed with 639 regions and 751 units; `reading-after.asm` refreshed.
- What was not read closely: see "Scope and method" in `editorial-audit.md`.
- Open points: `uncertainties.md`. Redirect questions: `../analysis/handoffs/round-1-commentary.md`.

## How the source was made
`source/` was rendered by `analysis/tools/commentary/render.py` from the baseline bytes and the hand-written notes in that directory (`bank0.txt` to `bank3.txt`, `ram.inc`, `constants.inc`, `titles.txt`). `source/` is authoritative from now on. Once it has been edited by hand, do not run `render.py` or `review.py` (which calls it): they would overwrite it.

## Main interpretations changed from phase 1
- The two tile list loaders were swapped: one fills pattern table 0 (sprites, contestants), the other table 1 (background).
- `WaitSprite0Split` waits for sprite 0 only, not for vertical blanking.
- `DrawTickerBackdrop` writes nametable row 28, not attributes. `MarkCellOpaque` is `DrawStripEdges`, `EndSetup` is `SkipToOutro`, `ShowNameError` is `UpdateNameEntry`.
- Graphics blocks renamed by their tile lists: `TimerDigitTiles`, `GlobeLineTiles`, `CreditsLogoTiles`, `ClueScreenTiles`, `BoardLogoGlyphs`, `BoardLogoBaseTiles`, `BoardBottomTiles`, `CategoryHeadingTiles`, and the contestant and reaction tables.
- `AnimFlipFast` was the slower animation; the animation routines are named by their pose sequence.
