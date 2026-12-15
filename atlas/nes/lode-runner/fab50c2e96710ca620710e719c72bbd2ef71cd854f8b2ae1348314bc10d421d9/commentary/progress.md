# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • current-source handoff

Prepared once from verified pass-001. The frozen map and internal state each match their live counterparts at SHA-256 3debfd1f1077c676022b6f780b64a31ffe43d15f8005675846bb5cf7b1452673. The initial pending state above is superseded.

Reviewed [all 58 regions and 348 units](review.json) across the header, 9,086 code bytes and all non-code ranges including CHR. Checked unit ranges for contiguous coverage and checked source locations against their named explanations. No classified backlog or unknown byte range remains. [Buildable source](source/game.asm) names all direct transfer destinations, RAM, registers, metatiles, controller bits and important rendering, movement and protocol constants. It distinguishes terrain from occupancy, explains duty masks, pursuit costs, carried gold, editing and transfer framing, and shows the stage bit positions, score format, phrase lists and sprite fields. Data tables, text and demo pairs are readable directives. Header, stage bitstream and CHR stay local binary references.

[Fresh verification](verification.json) rebuilt identical bytes, ROM SHA-256 fab50c2e96710ca620710e719c72bbd2ef71cd854f8b2ae1348314bc10d421d9 and source SHA-256 a448b4e8685c296828458687fb239d9edac96918a26c08d5eb0318a2c2846a0a. [Reading copy](reading-after.asm) refreshed after verification. No map changes or lead IDs. [Uncertainties](uncertainties.md) cover static-only helpers, reachability, accessory timing and the upward marker read. No deferred readability ranges. Final editorial notes and audit remain for acceptance after redirect.

## Round 1 • final editorial acceptance

[Redirect](../analysis/redirect/r1-ladder/handoff.md) supplied the ladder replay and demo and table constraints. [Editorial findings](editorial-audit.md) supersede the earlier pending status. Revised 16 explanations, corrected the port-drive labels, and synchronized review summaries and locations. No unreviewed gaps, map changes, lead IDs or toolkit issues.

[Final audit](audit.json) passed for all 58 regions and 348 units. The [reading copy](reading-after.asm) was refreshed and the [source](source/game.asm) at SHA-256 b1c9d3bd7fdd25266bc813be8adedc4ea83c2e02f08b4a15709265b2bc83ae96 reproduced the original 24,592 bytes exactly. See [limitations](uncertainties.md) for unresolved semantics.
