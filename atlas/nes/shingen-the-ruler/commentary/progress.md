# Pass-004 commentary and final editorial review

[Pass-003 preserved in full](../analysis/round-3/commentary/) before preparation. Map, state and new frozen inputs agree at SHA-256 12083637ceb870dc8c981a56a52015ff5cd5864b6292a7a0a6be2ba45880731b. The generated listing changed only by adding two Manual Data headers. [Reconciliation](../analysis/round4/commentary.py) checked every physical boundary and all 525 retained map records including views and evidence. Prior labels, field names, constants and prose remain valid. Review references on blank separators now point to the next comment or label (1,142 locations).

All 527 regions and 1,383 unit slices were reviewed. All code slices are contiguous within their regions, and all 785 distinct direct JSR targets have inventory names. No pending ranges, missing structures or new lead IDs. [Movement](source/game.asm#L18591) and [box capture](source/game.asm#L33237) explain why the surrounding jumps, returns and calls leave the single bytes ambiguous. Removed origin directives from both generic data entries and retained their physical identities and CPU context in comments.

The user authorized 2 Manual Data bytes in addition to 59,682 code, 202,460 static data and 16 text bytes. All 262,160 bytes are mapped. [Limitations](uncertainties.md) include those two unresolved roles, the skipped slot load's entry, natural succession and unusual support selectors. No reachability change.

[Standalone verification](verification.json) and [strict audit](audit.json) passed with fresh byte-identical rebuilds matching input SHA-256 372f1efe7a27b511ea71c178dbed8dea1eb760d3c1c140342999aa297f7f7a5f. [Reading copy](reading-after.asm) refreshed. Final editorial acceptance complete.
