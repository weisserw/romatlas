# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · current-source review complete

Input pass-001. Output source/game.asm and reading-after.asm. Checked 170 scaffold entries, including four explained unknown gaps, and 471 units. Source locations refer to game.asm before the reading copy's two wrapper lines. Unit ranges partition their entries and all locations match the named source. Editorial acceptance remains pending.

Named frame and audio dispatch words, branches, hardware, RAM, scratch aliases and indexed fields. Documented the decimal scoring carry chain, preview input, landing and ride state changes, queued graphics, control lesson, ending and sound engine. DiskCells at line 5722 now identifies the two seven-cell edges despite an apparently absent reference. FindDisk at line 5681 uses a base one byte before the table. PlaceDisks at line 6169 uses the same bias for both coordinate lists. All 36 round masks fit the fourteen positions. This improves an existing data interpretation without changing the frozen map.

No source ranges deferred. See uncertainties.md for the four unclassified intervals and remaining semantic limits. Fresh byte-identical verification in ../analysis/commentary1-verification.json. Refreshed reading copy after verification. The analysis scripts for this round are historical and would overwrite reviewed prose if rerun.
