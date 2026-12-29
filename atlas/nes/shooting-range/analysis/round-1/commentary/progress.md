# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for current source

Prepared once from pass-001. Reviewed all 105 physical regions and 361 units, including the two explained single-byte gaps. The [listing](source/game.asm) names the destinations of all four inline dispatchers, control and RAM operands across 5,468 instructions, paired animation tracks, audio records, tile formats and interrupt transfers. See DispatchInline, SampleLight, UpdateRankings and ApplyMotionVector for representative mechanisms. The data notes distinguish known indexed fields from less certain mixed content.

No pending classified ranges. [Inventory check](../analysis/pass-001/check-editorial.py) confirmed contiguous unit coverage, source locations and symbolic memory operands. The [final rebuild](../analysis/pass-001/commentary-verify.json) matched all 65,552 bytes and reading-after.asm was refreshed. Editorial acceptance remains pending. See [redirect questions](uncertainties.md). Local one-pass editorial scripts document the original edits only. Continue with the maintained source.

## Final editorial acceptance after r01-exits

Added purpose notes to the 17 units lacking a directly preceding comment and six neighboring cursor helpers. Remapped inventory and active Markdown links. [Editorial review](editorial-audit.md) and [audit](audit.json) passed with 105 regions, 361 units and a byte-identical rebuild. Refreshed reading-after.asm. No structural changes.
