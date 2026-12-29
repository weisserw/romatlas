# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 handoff • pass-002

Current-source readability complete across [0,524304), with no classified ranges deferred. Preserved [round 1](../analysis/round-1/commentary/) before preparing the changed baseline. Compared generated listings and checked retained physical boundaries, views, evidence, unit coverage and source locations. [Inventory](review.json) includes 4,194 reviewed ranges and 3,822 reviewed unit records across header, PRG and CHR. Editorial audit remains pending.

Reviewed all ten new regions from [round 2](../analysis/r2-notes.md). [Source](source/game.asm) distinguishes the two BRK entries and their different return behavior, names stacked return anchors at both callers and targets and explains spare returns, module header and zero boundaries. Updated the position prompt and format, retry branches, scene sequencing and numerical comparisons in wrapper comments. [Limitations](uncertainties.md) include hook-tail, the six unclassified bytes at physical 3FA2D–3FA32 inclusive. No fresh lead IDs.

[Verification](verification.json) rebuilt SHA-256 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a byte-identically from game.asm SHA-256 741d51a5a4fd2383a9f9868218d269efd27bacfa9810ca0883d1c42a06f406fa. [Reading copy](reading-after.asm) refreshed. Both frozen map and state match current. The one-time [transfer script](../analysis/r2comment.py) is specific to this transition.

## Final editorial acceptance · pass-002

[Audit](audit.json) passed for all 4,194 reviewed ranges and 3,822 reviewed unit records across [0,524304). No pending editorial ranges. Both frozen comparisons matched. Checked each physical header and unit source location, label definitions and numeric suffixes. Inventory bank numbers count 8 KiB chunks after the header. Chunks 32–63 correspond to CHR 0–31. CPU views remain separate.

[Source](source/game.asm) now explains the selection flags in SelectMarkedRosterEntry and SelectMarkedRuler, the status update modes, and the fallback tests in ResolveArmyPrompt. Named the RecordRating field and branches through the cross-bank floor check. Removed escaped line breaks from text names where a distinct readable excerpt was available. Reused the reviewed interpreter walk and resource notes. [A02](../analysis/redirect/a02/handoff.md) leaves [hook-tail](uncertainties.md) unresolved. Phase 1 remains incomplete.

[Fresh rebuild](verification.json) matched SHA-256 11e312691b516e5e29dade3c8ce5434df3561cc69e1aecad9c948acdfddc517a byte for byte from game.asm SHA-256 553866f909f3c4fe2cb652c2f6705df96b2dc51aa3b6e22221ff76b39e19dc61. [Reading copy](reading-after.asm) refreshed by the audit.
