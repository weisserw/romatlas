# Commentary uncertainties, pass-003

## Four isolated bytes

The [singleton review](../analysis/redirect/r1/review.md) examined direct and split targets, stack exits, dispatch tables, adjacent control flow and indexed access. No independent return entry or data extent selects these $60 bytes. The [second review](../analysis/redirect/r2/review.md) found no discriminator. Each is Manual Data by explicit user request. A spare RTS and a separator remain possible. Offsets include the iNES header.

* [0x18D1](source/game.asm#L3455) sits between a jump and the next intro step in bank zero.
* [0x1C4CD](source/game.asm#L16521) follows an existing return in fixed bank 14.
* [0x1CE88](source/game.asm#L17557) precedes both arena grids in bank 14.
* [0x1E9B2](source/game.asm#L21717) follows a jump and precedes the spawn pointer array in bank 15.

## Changed evidence

[Grounded attack](../analysis/redirect/r1/ground.json) confirms the [branch and three carry instructions](source/game.asm#L18717) in the two seven-byte arrays, with effective PRG pages [0,1,14,15]. Intent behind the overlap is unknown. [Assisted final fight](../analysis/redirect/r1/verified.log) supports the [mode seven dialogue](source/game.asm#L2003) and thank-you screen. Ordinary defeat progression and a separate credits roll remain unconfirmed. [Mode eight](source/game.asm#L3836) closes a sector and returns to map setup.

Actor species, reused timer and phase fields and purposes of some delays remain tentative. [Earlier inspection](../analysis/investigation.md) and the unchanged indexed consumers support the current broad data boundaries. Individual screen, sprite, level, audio phrase and pattern assignments remain partial. Uniform data does not establish why space was left unused.
