# Round 2 commentary

[Pass 002](../analysis/pass2/handoff.md) changed both map and state. Preserved [round 1](../analysis/round-1/commentary/) before preparing a fresh baseline. [Transfer checks](../analysis/notes2/carry.py) compared the baseline assembly around the only changed span, asset and configuration identities, and each physical interval with its old bank views and evidence. Updated all source links and verified unit names against definitions. Reused prior review outside the new code and targeted revisions.

All 1,843 entries reviewed across 393,232 bytes. The [inventory](review.json) includes 1,662 distinct named units, 1,362 code entries with 28,119 instructions, 217 data entries, seven text entries, 256 image entries and one explained unknown. No classified-source range deferred. Editorial audit pending.

Checked the [reading copy](reading-after.asm) across banks for long stretches of logic between comments and inspected the changed hit code, data and representative long paths. Source lines below are two earlier than the corresponding reading lines.

- [Shot search](source/game.asm#L8539) through [damage](source/game.asm#L8711) now distinguishes a contact miss from slot exhaustion. Both set Z, but the exhausted loop leaves A equal to eight. Corrected the axes and named the separation endpoints used by both tests. [Damage tables](source/game.asm#L9070) account for 9 + 43 × (3 + 4) bytes.
- [HitCheckZeroResult](source/game.asm#L8780) returns without writing actor or shot state. Checked against both miss exits, FlashActor and the distinct HitOrbitPart entry. No known branch enters this fragment.
- [Cast particles](source/game.asm#L3307) separates the countdown from the OAM field order. [Linked parts](source/game.asm#L15136) retains the full phase and recovers the remainder after unsigned subtraction. [First projectile](source/game.asm#L20439) and [bouncer](source/game.asm#L21413) explain which overlaps return carry for the caller's damage calculation.

[First verification](../analysis/notes2/first-verification.json) passed. Restored spacing dropped during transfer, updated inventory summaries and [verified again](verification.json). Source SHA256 eba06009e01b98895c6dedb0b1767176a424562639f6816200f6d5154f3817a2. Refreshed the reading copy. Both builds match the original image. No new toolkit issue. Free disk 19 GiB, scratch 1.1 MiB.

## Final acceptance

[Editorial review](editorial-audit.md) complete. Corrected all 4,360 review locations to be relative to the source directory, checking unit definitions against their lines. [Audit](audit.json) passed for 1,843 regions and 2,517 unit records including repeated units across boundaries. Source unchanged, fresh byte-identical rebuild and refreshed reading. One unknown byte remains.
