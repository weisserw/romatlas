# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 handoff

Reviewed the pass-001 scaffold end to end, physical [0,24592). All 62 regions and 254 units are reviewed, including 181 code units. No deferred ranges, unknown bytes or structural leads. Inventory locations refer to [source](source/game.asm). The [reading copy](reading-after.asm) is refreshed. Editorial audit remains pending for final acceptance.

Named branches, transient field aliases, hardware registers, RAM, actor arrays and table slices in the fixed upper CPU view. Reviewed [wave advancement](source/game.asm#L1932), [packed cells](source/game.asm#L4200), [logical segment motion](source/game.asm#L4514), [blast animation](source/game.asm#L5293), [command dispatch](source/game.asm#L6840) and the display and audio consumers. [Uncertainties](uncertainties.md) record optional paths and unresolved meanings.

[Fresh verification](verification.json) rebuilt byte-identically with SHA-256 dcc8291ca56dd96af06440acab7309e40014b87900dac47fffbc2106116e648e. This covers the source and image comparison only. Keep source and local assets together.

## Post-redirect edits

The [targeted editorial review](editorial-audit.md) added shared entry contracts and tune spans, bringing the reviewed inventory to 274 units. Verification passed and the reading copy was refreshed. Final audit is held for the corrected upstream decay evidence.
