# Commentary progress

## Round 3 handoff • pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Both baselines changed. Preserved [round 2](../analysis/round-2/commentary/) before preparation. [Reconciliation](../analysis/revise3.py) checked physical spans and code views against the old inventory. Fixed CNROM slots [0,1,2,3]. [Inventory checks](../analysis/checkcarry3.py) cover 334 regions, 837 reviewed units and all 65,552 bytes. At initial handoff, 757 units retained identical physical spans, names and summaries. Every unit points to its source label. All 8,216 instructions, 570 routine and handler targets and 860 branch destinations are accounted for.

The [five findings](../analysis/investigation.md#pass-003) now appear in source. [Text selectors](source/game.asm#L2501) name all fifteen scripts, including the open stage-digit run. [Palette pairs](source/game.asm#L3845) show the shared selector. [Path words](source/game.asm#L5910) and [turret layouts](source/game.asm#L11968) show aliases and record boundaries. The [delay lookup](source/game.asm#L4927) explains the opcode read. The [sample descriptor](source/game.asm#L14310), [effects](source/game.asm#L14399), [envelopes](source/game.asm#L14407) and [music](source/game.asm#L14484) distinguish the DMC bypass, counted repeats and shared phrases.

Current-source readability complete. [Semantic uncertainties](uncertainties.md) leave no pending ranges. [Verification](verification.json) rebuilt byte-identically and the [reading copy](reading-after.asm) was refreshed. Final editorial audit completed below.

## Final editorial acceptance • pass-003

[Editorial review](editorial-audit.md) reconciled the pulse reset, counted-repeat bounds, music format and score aliases. The [audit](audit.json) accepted all 334 regions and 837 units. After the edits, 753 units match round 2 in name, physical span and summary. The fresh rebuild matched the input byte for byte and the reading copy was refreshed. No deferred ranges or new leads remain.
