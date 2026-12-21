# Pass 003 editorial review

Compared the full [inventory](review.json) with the frozen state and active export, including region IDs, lengths, kinds, views, evidence and labels. Only three entries changed from the [previous review](../analysis/round-2/commentary/editorial-audit.md). The assembly diff changes their comments alone. All instruction, label, data and unit positions remain valid. The prior review of routine mechanisms, branch names, RAM aliases, continuation units and data layouts carries forward. I checked symbol suffixes for address tags and found no outstanding naming or explanation gaps.

The user authorized Manual Data only for three single bytes. Their [structural roles remain unresolved](uncertainties.md). Each source note describes the local control flow and keeps both interpretations open.

* At [27679](source/game.asm#L11658), the stacked address is one less than the HUD entry. Returning resumes after the byte.
* At [174871](source/game.asm#L34424), tasks 4 and 5 share a handler. The stage 2 reversal changes their order. Both task exits bypass the possible second return.
* At [183950](source/game.asm#L36657), the draw tail jumps away. The selected four-part frame begins six bytes later. The intervening five bytes keep their own tentative description.

[Strict audit](audit.json) covers the full review and independently rebuilds the [source](source/game.asm). The [reading copy](reading-after.asm) preserves the reviewed text.
