# Round 2 commentary on pass-002

[Round 1 history](../analysis/round-1/commentary/progress.md) and the entire earlier commentary remain local. Both current map and state hashes changed. Compared generated boundaries and preserved review of all 1,702 unchanged regions with their original evidence. Updated line references, split the demo prefix, reviewed the three additions and checked consumers and remaining gaps. The complete physical inventory through $4000F has 1,710 reviewed entries and 2,054 reviewed units including fragments. All 57,781 code bytes (26,867 instructions) and 204,374 other classified bytes covered. No readability backlog. [Five unknown bytes](uncertainties.md) have boundary explanations. Editorial audit pending.

Reviewed the expanded listing for numeric references, unexplained instruction stretches, data formats and gaps between comments. The longer repeated sequences include ordered damage masks (TryOverlayCell at source/game.asm 35248, reading-after.asm 36240) and staged CHR writes. Clarified pitch indexing, target signs, final opponent selection and IRQ comment placement. Representative paths in source/game.asm with reading-after.asm lines in parentheses follow.

- DrawTrackOption 2944 (3936) reads TrackCursorColumns 2983 (3975) with the toggled bit and positions cursor two independently of the controller rows.
- PlayDemoInput 30802 (31794) reads InitialDemoPad 30886 (31878) with the advanced cursor biased back one pair. Expiry installs a press before the next held check. DemoTail 30899 (31891) separates the 255-tick duration from the following stop pad if reached.
- StartPositiveRamp 35833 (36825) and its negative counterpart establish the delay idiom. ReflectView 35927 (36919) skips ExtraRasterDelay 35952 (36944). The adjacent RTS 35960 (36952) unwinds both calls given an outer return. Actual entry remains unresolved.

Fresh [verification](verification.json) byte_identical true. Input SHA-256 ea3eafe036c12c55e452767adea35ec5c3ea29244e7b05e77aa5adaa529edb6b, game.asm 6706687ee92a4c4e76d6fe8b994960e243902325deec077dcec9ec43427fdbb3 and roles.inc 801d161a774603687babed330da27d449d24862fc126c88968f11757c410c823. Refreshed reading-after.asm. No new structural leads.

## Final editorial acceptance after r2a

[Editorial review](editorial-audit.md) and [audit](audit.json) passed for all 1,710 regions and 2,054 units. Normalized source references, clarified BankUntilExhausted at source/game.asm 11275 and checked the refreshed reading copy at 12267. Fresh byte-identical verification, game.asm SHA-256 3adeb84ffb742455a44dfd6ae263127e6fc81cf09564f4d15bb9b1a9778d446f. No deferred editorial ranges. The five [unknowns](uncertainties.md) still prevent whole-ROM classification.
