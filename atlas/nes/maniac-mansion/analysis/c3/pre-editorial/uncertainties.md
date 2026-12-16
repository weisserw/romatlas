# Commentary uncertainties · pass-003

Only file $3C140 (game.asm line 7139, bank 30 at $C130) remains unknown. RunAdventureFrame loops back without a return address. The jumps to RequestReset begin their target one byte later. A detached return and an isolated literal both fit. A comparable non-returning loop with a documented tail, an independently derived target or a matching data layout could distinguish them. No new lead emerged.

The [D3 review](../analysis/d3/handoff.md) identifies duplicate exits following the actor scan and monitor restore in fixed banks 30 and 31. The local stack contracts support the instruction choices. No independent entry into either duplicate is known.

The [earlier uncertainties](../analysis/round-2/commentary/uncertainties.md) about TitlePrefix, SentenceWaitSpareReturn, three unidentified resource gaps, fourteen prefixes, the monitor device, script effects, actor properties and individual sound and story meanings still apply.
