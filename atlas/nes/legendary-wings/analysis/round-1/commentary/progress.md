# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 • current-source review complete

The [inventory](review.json) covers 704 regions, including 585 code regions, 43 data/image/text regions and 76 unknown boundaries. Reviewed all 8,118 instructions and 115,055 classified bytes. No pending classified ranges. The 773 unit records split 403 named units across physical boundaries. [Assembly](source/game.asm) and [symbols](source/symbols.inc) include scene aliases and explicit object fields. The local editing scripts and notes are historical construction records, unsuitable for replay over maintained source.

Examples include [sprite priority and clipping](source/game.asm#L169), [horizontal scene setup](source/game.asm#L1093), [voice processing](source/game.asm#L3465), [stack-based dispatch](source/game.asm#L8734) and [terrain queries](source/game.asm#L9271). Reviewed consumers and repeated formats against pass-001 evidence. Individual pose meanings, audio commands, some pattern assignments and mixed record boundaries remain uncertain. The 16,033 unknown bytes retain their classification and have local notes.

[Fresh verification](verification.json) rebuilt byte-identically, SHA256 73c05c708e699875178a8944cb3446087939e9b12e17cd867d4150fe8680a857. [Reading copy](reading-after.asm) refreshed afterward. Final editorial audit pending.

Redirect should check [spawn fallthrough](source/game.asm#L6068), [transition words](source/game.asm#L6143) and the shared sound dispatch used by [effects](source/game.asm#L4192) and [music](source/game.asm#L4317). See [uncertainties](uncertainties.md) for bounded tests.
