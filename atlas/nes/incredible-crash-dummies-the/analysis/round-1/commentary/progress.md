# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff

Pass-001 supplied the first verified source. Reviewed all 1,468 physical entries including 1,177 code regions, 242 data regions, 32 CHR slices, nine padding regions and eight unknown intervals. [Inventory](review.json) records 892 distinct named units with source lines, including 787 code entries and internal paths. All 393,223 classified bytes were in scope. No classified readability ranges deferred. The nine unknown bytes have boundary notes. Final editorial acceptance remains pending.

[Source](source/game.asm) now names six audio streams, script and scene callbacks, stage and mapper helpers, input, RAM aliases, slot arrays and the display paths. Examples include [scene setup](source/game.asm#L4856), [strip uploads](source/game.asm#L9727), [vertical movement](source/game.asm#L13641) and [actor commands](source/game.asm#L19293). [Uncertainties and redirect](uncertainties.md) include the likely stacked argument at physical $1C8E9. Phase-one classifications and frozen files remain unchanged.

[Fresh verify](round1-verify.json) returned byte_identical true, source SHA-256 b46023905fec594075cd726003949194ba2ae6c7f4df75f1af7fc0bc9d998f4a and ROM SHA-256 3fecf382ac3f6b6e5f7398950c844d54097e6e5fcfca3a3448909b97f492afa0. Refreshed [reading copy](reading-after.asm). Source-line and coverage checks passed. The local read1, check1, names1, branches1, notes1 and edit1 helpers in analysis document this first batch only. They assume its original scaffold and compact scratch listing. Do not replay over later work.
