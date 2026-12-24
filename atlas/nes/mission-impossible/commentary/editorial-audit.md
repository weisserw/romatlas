# Pass-002 editorial acceptance

Reused the [round 2 review](progress.md) after the [redirect check](../analysis/redirect/r2-check/handoff.md). Checked review coverage, address-like names, repeated numeric suffixes, carry-only returns, short routine notes and indexed data against consumers. The numbered variants that remain identify distinct paths, slots, values or masks. Static entry at [JumpToMotionTail](source/game.asm#L17900) remains unobserved.

- Replaced misleading arithmetic labels on carry exits. Clarified the [free-slot search](source/game.asm#L17622), [disguise test](source/game.asm#L17838), queue cursor and PRG pair helpers. Named the actor bounds and interaction markers.
- At physical 98645 the original evidence describes four fields. [MatchInteraction](source/game.asm#L19725) reads three, comparing X and Y and taking the action. All 78 apparent room offsets reach $FF within the first 139 bytes by that stride. The remaining five groups have no confirmed reader. Preserved historical map evidence and corrected the commentary inventory. The classification stays Data.
- Split the [child offsets](source/game.asm#L17656) and [trigger tables](source/game.asm#L19917) by reader. Documented the [hit extent bias](source/game.asm#L30559) without assuming all class values occur. Corrected [fade order](source/game.asm#L25731) from the actual first two masks and the black-frame branch. The separate pair after the return still lacks a known consumer.

[Uncertainties](uncertainties.md) remain semantic. No ranges deferred or new structural questions.

[Final audit](audit.json) passed with 1,416 reviewed regions and 2,045 reviewed units. The fresh rebuild matched all 262,160 input bytes. Confirmed the [reading copy](reading-after.asm) contains the audited source verbatim.
