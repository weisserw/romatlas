# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff, pass-001

Fresh commentary was prepared once from the verified checkpoint. Reviewed the header and all sixteen physical banks, including 467 code regions, 88 data, 12 text and 3 image regions. The 584 distinct named routine and structure units have 884 physical pieces split at scaffold boundaries. The 570 reviewed entries and their unit pieces each cover the full image without gaps. No deferred source ranges. The editorial audit remains pending.

[Assembly](source/game.asm) now uses named mapper slots, RAM aliases, hardware and field symbols, direct and indirect dispatch labels, and bank-aware operands. Examples include the shared pixel packers, polar projection and visibility sorting, shot and contact overlays, register shadows and score interpreter, chart and sight transfer phases, menu press and release protocol and separate IRQ register saves. The vector, menu and dispatch words use symbolic assembly. Resource pools retain local binary references. [Uncertainties](uncertainties.md) carries the two bounded cross-checks and outstanding meanings. See [investigation](../analysis/investigation.md) for the structural evidence. No structural changes or new runtime scenario.

The first integrated rebuild passed. An intermediate naming change reused two temporary aliases at different locations, leading to a failed byte check. Split those names and added a consistency check. Subsequent rebuilds passed. Final [verification](verification.json) matched the input SHA-256 5ed6b9e7d1c6922b9aef3ffd994ae24d03585feb126c506e4d64080e92fe9660 and source SHA-256 2b949aea0589cc4847c8e308569a5b036cb3aaab0cdb5d6facb09887960d26cb. Refreshed [reading copy](reading-after.asm). The local analysis/reading-* scripts and tables describe this round only. Continue edits from source, as replaying the script would overwrite subsequent work.

No toolkit issues found. [Report](../analysis/toolkit-issues.md).
