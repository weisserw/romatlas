# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 2 commentary handoff — pass-002

All 1,188 entries and 1,173 unit records reviewed across 18,940 Code bytes and 243,220 other bytes. No deferred ranges. [Round 1](../analysis/round-1/commentary/) preserved in full. Both frozen inputs match the live pass. All 1,186 earlier mapped ranges, views and evidence match, and generated assembly differs only by the two new Data comments. Checked physical coverage, unit containment and source locations throughout. Preserved reviewed names, comments and dependencies including bank-specific task words and the shared engine tail.

Reviewed OutsideGuardRange and CheckIndoorDistances against the [exception](../analysis/d2/report.md). Updated game.asm lines 10736 and 10769 and their inventory summaries. Static ADC #$01 completes X negation after a borrow, just as the contiguous addition does for Y. Both bytes are Manual Data of unknown meaning. [Uncertainties](uncertainties.md) include NES-01 and unresolved cockpit terminology. No new leads.

[Verification](verification.json) matched all 262,160 bytes. [Reading copy](reading-after.asm) refreshed and compared with round 1, with changes confined to the two notes. Final editorial acceptance pending.

## Final editorial acceptance — pass-002

[Editorial review](editorial-audit.md) complete. Retained 1,186 unchanged entries and all unit reviews. Checked both fallback notes, the guard calculation, its seven callers and naming including suffixes. No pending ranges. NES-01 still limits the structural representation of the split addition.

The [strict audit](audit.json) passed for 1,188 entries and 1,173 units. The fresh rebuild matched all 262,160 bytes. The refreshed [reading copy](reading-after.asm) differs from round one only in the two boundary notes.
