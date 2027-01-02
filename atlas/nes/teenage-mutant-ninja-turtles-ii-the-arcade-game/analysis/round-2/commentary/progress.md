# Commentary progress

At preparation all entries were pending. See the completed handoff below.

## Round two commentary handoff

Pass-002 replaces the prior frozen map and state. The [complete prior copy](../analysis/round-1/commentary/) predates preparation. Both frozen files now match their current inputs at SHA-256 6d281b02be5ae578938bf4b5b561260d897755bc5ac419f76d45dff2097e50ff. The [comparison](../analysis/commentary-2/compare.py) checks the full physical partition. Of 3,070 previous units, 3,066 retain identical ranges and bank contexts. Four superseded ranges and eight previously unclassified bytes are covered by 18 new units. The [inventory](review.json) has 1,950 reviewed regions and 3,084 reviewed units. All 524,303 classified bytes are covered, including 40,609 instructions in 92,115 code bytes, the header, data, text and all 32 CHR groups. The one remaining byte has a boundary note. No deferred classified ranges. Editorial acceptance stays pending.

The editing ledger in [analysis/commentary-2](../analysis/commentary-2/) checks the previous assembly against its original annotations, then applies the retained work to current instruction boundaries and fresh evidence. A physical label comparison prevented unrelated table names shifting with the new splits. Reviewed the longest stretches between notes across all PRG pairs. Added explanations for linked actor setup, timer and camera gates, signed offset checks, digit conversion, glyph placement, buffered video writes and indirect dispatchers. Some short repeated handlers retain mechanically derived names and summaries. Character identities and visual purposes remain tentative where only state changes are clear.

Representative checks in the [refreshed reading copy](reading-after.asm) follow the new dependencies.

- [GetOtherOddSlots](reading-after.asm#L12574) scales the row and reuses its temporary as the first result. [DispatchRangeAction](reading-after.asm#L17177) shows why the first physical word uses selector one. The unresolved byte is immediately above.
- [QuantizeTrajectory](reading-after.asm#L28270) selects nibbles and speed pairs. [EnterActionTwo](reading-after.asm#L28381) now follows the three nominal pairs. [BankSelectStatus](reading-after.asm#L59725) supplies the saved selector to [QueuePlayerPacket](reading-after.asm#L38771), which preserves X and appends the command before publishing its end.
- [Paired dispatch](reading-after.asm#L43128) and [source poses](reading-after.asm#L43276) identify the two levels of indexing and the flag cleared on reunion. [TrackCompanion](reading-after.asm#L43718) selects goal and origin. [TurnCompanion](reading-after.asm#L43843) steps the heading modulo 32 using carry. [Depth selection](reading-after.asm#L44020) feeds the alignment gate. [RejoinCompanion](reading-after.asm#L44089) integrates source velocity, closes the remaining gap, then temporarily decrements X to update the source.
- [First audio copy](reading-after.asm#L48752) and [second copy](reading-after.asm#L51377) distinguish consumed and fresh events. [Movement](reading-after.asm#L12391) and [idle](reading-after.asm#L16199) tails have no known caller.

[Fresh verification](../analysis/commentary-2/verification.json) matched the original ROM byte for byte. [Assembly](source/game.asm) SHA-256 78e746a46d017f7e5af006550ea5e53b7a47ad60b2e91f8378f0f4941b79a29e. Refreshed and checked the reading copy after verification. All seven round-one leads were classified upstream. No new lead IDs or map changes here. [Remaining questions](uncertainties.md) distinguish unknown structure from unconfirmed callers.

## Pass-002 final editorial acceptance

The [editorial review](editorial-audit.md) supersedes the pending status and earlier source hash above. [Audit](audit.json) passed for 1,950 regions and 3,084 units, with fresh byte-identical verification and refreshed reading copy. All classified ranges reviewed. Shared exits, event gates, trigger cursors, voice priorities and bank-dependent directory operands were revised. The remaining byte at 0x16078 is still structurally unresolved. No map or lead changes.
