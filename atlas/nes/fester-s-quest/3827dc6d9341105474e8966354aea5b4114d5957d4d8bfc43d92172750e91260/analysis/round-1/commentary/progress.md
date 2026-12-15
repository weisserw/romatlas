# Commentary progress

## Round 1 (2026-12-14) - baseline pass-002 - FINISHED
Prepared with scripts/commentary.py prepare (baseline byte-identical, 674 scaffold rows).

Method: commentary/source/game.asm is rendered by tools/cmt_apply.py from the frozen
commentary/before/game.asm plus note files commentary/notes/*.txt (labels, RAM/constant symbols,
header/block/end-of-line comments, .word tables, incbin splits at labelled tables). Bytes never
change; every render is checked with commentary.py verify. Edit the notes, not game.asm, then
re-render; tools/cmt_review.py refills review.json; tools/cmt_listing.py writes reading listings
with xrefs to commentary/work/. Notes carry by CPU address + bank, so they survive later rounds
(re-render against a new before/ and fix dangling-note warnings).

Scope: all classified source (22,732 code bytes, 10,327 instructions; all data, padding, CHR) and
all 45 unknown pieces (honest notes only). Note files: 00-core (shared kernel symbols), 01-ram
(231 RAM symbols, constants), 10-b3 (sound driver/music, banks 0-2, bank tails), 20-b7a/21-b7b
(fixed bank), 30-b4a/31-b4b (bank 4 bosses, title/menus/text), 40-b5 (building maze, hallway
view, scenes), 50-b6a/51-b6b (objects/enemies, boss view, title).

Result: 1,082 code labels (0 mechanical fallback labels), 200 routines (F), 1,076 data
structure labels (T), 0 numeric RAM operands (object slots render as Field+n*OBJ_SLOT_SIZE),
1 numeric ROM operand ($CE99,y into unknown piece $CE9A, lead L-009). review.json: 674/674 rows
reviewed, 1,276 units; editorial_audit left pending (final acceptance only).

Merge fixes: renamed HallwayModeFlag->BossViewFlag, HallwayIndex->BossIndex,
Var_04C8->LockOnState, ShotSlotOffset->ShotSlotIndex, Var_04D1->DelayedPaletteTimer; bank-6
copies of the per-boss tables renamed BossScrollYBaseB6/BossScrollXBaseB6/BossChrSetsB6;
duplicate Temp1C entry merged.

Verification: commentary.py verify -> byte_identical true (commentary/verification.json,
game.asm sha256 fc0d480c...ce6c). Reading copy refreshed: commentary/reading-after.asm.
Deferred: none for readability. Final editorial audit not run (reserved).
