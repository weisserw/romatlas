# Round 2 commentary · pass-002

Current-source readability complete across 262,160 bytes. [Review](review.json)
covers 1,087 entries and 1,254 distinct units, with 16,960 canonical instructions
and 54 overlapping BIT views, 157 non-code entries and no deferred ranges.
The full [pass-001 tree](../analysis/round-1/commentary/) remains intact.
[Carry checks](../analysis/r2/carry.py) compared both maps and generated
assembly boundaries, confirmed identical phase evidence for 1,084 regions,
and checked inventory coverage, unit locations and numeric address operands.

[Source](source/game.asm) replaces three former unknowns with named static RTS
exits and explains which branches or dispatches bypass them. Their callers
remain [unproved](uncertainties.md). CHR comments now describe the tile planes
once and give physical 1 KiB page ranges per block. The earlier review of
room, actor, animation, text, audio and other routines and structures stands.

[Fresh verification](verification.json) rebuilt byte-identically against the
original ROM. [Reading copy](reading-after.asm) refreshed. Structural map and
lead IDs unchanged in commentary. [Final editorial acceptance](editorial-audit.md) and the [audit](audit.json) passed after redirect.
