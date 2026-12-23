# Commentary progress

## Round 3
Baseline: pass-004. Status: complete.

- 1449 of 1449 regions and 2607 of 2607 units have reviewed entries; none pending.
- 742 data regions are rendered from decoded fields. Their review entries say what was not read.
- What was and was not read: `editorial-audit.md`. Open questions: `uncertainties.md`.

## How source/ is made
Names and comments are in `notes/`. `tools/build.py --write` applies them to the frozen `before/game.asm` and calls `tools/render.py` for the game data. `tools/review.py` then fills review.json. Edit the notes or render.py, not game.asm.
- `notes/bytecode.txt`: routine names and comments. A name of `=` keeps the generated name and replaces only the comment.
- `notes/scripts.txt` and `notes/events.txt` (new): room scripts and event flags.
- `tools/compact.py FIRST LAST` prints source lines in a compact form for proofreading.

## Remaining
No pending ranges. Names that are still numbers: 177 room handlers (by map cell or screen region), 7 actors, sprite sets, picture packs, songs, effects and song patterns.
