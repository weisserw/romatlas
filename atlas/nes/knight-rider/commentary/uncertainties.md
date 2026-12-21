# Round 2 evidence and limits

[Pass 2](../analysis/pass2/handoff.md) resolves the license boundary in view [2,3,6,7]. [LicenseScreen](source/game.asm#L2692) starts the [script](source/game.asm#L2996) at file $686B, CPU $A85B. The highest palette ends before the initial row control. The older “21 spaces” interpretation is withdrawn.

[Redirect checks](../analysis/redirect/r1/handoff.md) found no natural callers for [DisableClock](source/game.asm#L5101), [DrawTurnSprite](source/game.asm#L5113) or [DebitWeapon](source/game.asm#L5304) in road view [4,5,6,7]. File intervals [$9D36,$9D3F), [$9D3F,$9DA1), [$9EA4,$9EC5) have coherent static roles. No direct targets, dispatch entries or sampled calls establish reachability.

The [IRQ vector](source/game.asm#L12025) at file $1000E selects CPU $FEFE, file $FF0E, in fixed bank 7. The call within [CheckFinalOutcome](source/game.asm#L11987) leads to SEC and RTS. Reset sets I and no CLI, PLP or BRK was found. An independent IRQ handler remains unsupported.

No direct selector or scene record links CHR page 27 to a screen. FDS register writes alone do not establish audible expansion hardware on this MMC1 cartridge. For mixed blocks, [reference inspection](../analysis/pass1/meta.py) and the consumer routines establish indexing and visible record formats. Nested stream boundaries, selectable animation frames and unused tails remain uncertain. No open structural conflict.

[Round 2 graphics check](../analysis/redirect/r2/handoff.md) found that page 27 shares its first 128 tiles with page 26 and repeats 26 more at different indices. The text readers would select different glyphs after direct substitution. No bank write examined establishes display of page 27.
