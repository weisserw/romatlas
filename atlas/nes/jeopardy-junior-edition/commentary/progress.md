# Commentary progress

## Round 3: complete for map pass-003
- Scope: all 685 regions, 750 review units; no ranges remain. Pass-003 changes only five labels, which the source already used.
- Round 2 commentary preserved unchanged in `analysis/round-2/commentary/` (checked by hash after the move). Fresh baseline prepared; round 2 `.asm`/`.inc` files copied into `source/`; every other file in `source/` equals the new `before/` copy.
- Review carried by physical range from the round 2 review (same regions; locations moved to the new line numbers). `carry_review.py` reads round 1 and was not rerun.
- Source edits: character code $66 in `game.asm`; `@ChooseAmount` wording in `BoardFrame`. See `editorial-audit.md`, round 3.
- Map and source labels now agree everywhere (the "Labels that differ from the map" list below is historical).
- Checks: `audit` passed, `verify` byte_identical true, recipe check `recipe ok` / `render equal True`, `reading-after.asm` refreshed.

## Round 2: complete for map pass-002
- Scope: all four banks, all 685 regions, 750 review units. No ranges remain.
- Previous commentary preserved unchanged in `analysis/round-1/commentary/` (checked by hash after the move). Fresh baseline prepared with `commentary.py prepare`; the round 1 `.asm`/`.inc` files were copied into `source/`; every other file in `source/` is the new `before/` copy.
- Checks: see "Verification" below.

## What changed in the source
- Corrections from `analysis/handoffs/round-1-redirect.md` and `round-2-disassembly.md`: all applied (list in `editorial-audit.md`).
- Renamed, because "Unused" said more than "no reference found": `UnusedReturn` -> `LoneReturn`, `UnusedJumpShowClue` -> `JumpToShowClue`, `TxtUnusedMustWager` -> `TxtMustWagerFromBoard`, `VecUnused` -> `VecReturnOnly`, `UnusedVectorTarget` -> `ReturnOnly`, RAM `UnusedInputDelay` -> `InputDelay`.
- `CharacterNTiles` split into `CharacterNBaseCount` (count byte) and `CharacterNTiles` (tiles), matching the map.
- Screen text as `.incbin` slices with the wording in comments; `HighEnd` macro and character map removed (needed for the archive recipe).
- Eight wrong statements fixed after a full reread; see `editorial-audit.md`.

## Labels that differ from the map
Map `UnusedReturn`, `UnusedJumpShowClue`, `TxtUnusedMustWager`, `VecUnused`, `UnusedVectorTarget`; the source has the names above. All other region labels agree (`analysis/tools/commentary/label_diff.py`).

## Tools
- `analysis/tools/commentary/carry_review.py`: rebuilds `review.json` from the round 1 review by physical offset, on the scaffold of `phase1-state.json`, with summaries taken from the comment in front of each label in the final source (or overrides in the script). It writes only `review.json` and never renders or touches `source/`; rerunnable.
- `compare_loaders.py` and `label_diff.py`: read-only checks.
- `render.py` and `review.py` (round 1) still write `commentary/source/` and must not be run; they were not changed.
- Archive check: `python3 analysis/tools/check_archive_recipe.py "$PWD"`.

## Verification
- `verify`: byte_identical true.
- Recipe check: `recipe ok`, `render equal True`.
- `audit`: passed, 685 regions, 750 units.
- `reading-after.asm` refreshed.
