# Handoff: round 1, disassembly

- Scope: one full pass over the 262,160-byte image.
- Checkpoint: pass-001 (maps/pass-001.json, generated/pass-001). Verification: byte_identical true, map valid, input unchanged.
- ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
- Code/data/unknown bytes: banks 0-5 274/16110/0 each; bank 6 3198/13186/0; bank 7 12333/4051/0; CHR 0/131072/0; header 0/16/0.
- Remaining unknown ranges: none.

## Findings
- MMC1. Bank 7 fixed at $C000 (game), bank 6 at $8000 (sound driver, title, ending), bank 0 levels and previews, banks 1-5 tilesets and maps.
- 21 lemming states dispatched from $CE48; 10 panel slots from $E37E; sound driver has 11 track commands and 4 order commands.
- Dead code: $D4F0, the second stub copy at $FEF0, the damaged stub at $FAE7. CHR $1E-$1F hold an older program image.

## Gameplay
Reached: menus, password accept and reject, all 8 skills, pause, nuke, failure and success results, 16 sampled levels across all ratings, ending. Fun 1 was completed with controls apart from level selection and cursor placement. The ending needed a patched level, saved count and timer.
Not reached: climb-over, swing trap and class-8 hazard states; full play of later levels.

## Unresolved
- Region/revision (likely North American 1992) is not proven.
- Unused bank tails are data by inspection only; their exact origin is partly unknown.
- 2,687 static instructions were not observed in trace windows.

## Deferred
Leads in investigation.md; commentary and redirect phases. Toolkit: 1 confirmed bug (TI-001), not blocking.

## Resume
`analysis/scripts/annotate.py` rebuilds the map. `coverage.py` needs fresh run_*.json files from `scenario.py trace` and `scenario_extra.py trace` (about 25 minutes on this machine).
