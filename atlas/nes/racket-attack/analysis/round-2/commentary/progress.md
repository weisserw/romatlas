# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001 readability complete

All 773 scaffold entries reviewed, including the one explicitly unresolved byte. The [inventory](review.json) covers 685 named units in 1,033 contiguous pieces split at evidence boundaries. [Source](source/game.asm) and [reading copy](reading-after.asm) cover the header, fixed and switched PRG, reset aliases, DMC streams, padding, title and all sixteen CHR pages. No deferred source ranges. Editorial audit remains pending.

Reviewed the bank-aware compact disassembly against the frozen phase-one labels and service tables. Added purpose and mechanism notes, named branch destinations, RAM fields, flags and direct references across all 13,568 instructions. Rendered inline and service tables as symbolic words. Examples in game.asm include DispatchInline at line 1412, DecodeSoundEvent at 10093, CheckGameWinner at 13244 and DispatchComputer at 16647. See [uncertainties](uncertainties.md) for unresolved interpretations. Local edit notes and the interval and source-reference check are in ../analysis/notes1/. The maintained assembly is authoritative. Do not replay the initial edit script over later work.

Corrected a reset label collision, bank-zero high-window branch binding, and line bookkeeping in the local editing script. An intermediate failed rebuild during the line correction was superseded by the complete restored source. [Fresh verify](verification.json) matched all 393232 input bytes at SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302. Source SHA-256 794fc4322808181b2b456a4a8b86da9d4fa48e1afee52c3b669dcdbc390298d7. Refreshed reading copy afterward. Both frozen baselines match their live inputs at c2b44cb29f56ac19e988912fc44f4b7491625317ef8f47cdb1e6592a1751e57b.

## Final editorial acceptance • pass-001

Both frozen references match the current files. The coordinator accepted the [redirect decision](../analysis/redirect/r1-footer/review.md) for the one unresolved byte. Preserved the [pre-acceptance source, review and verification](../analysis/notes1/pre-acceptance/) and kept source line positions stable for historical links. Reused valid review and checked branch and service names, data bases and context-dependent aliases. Corrected the sprite activity latch name, clarified the fixed serve delay, distinguished the two pose layouts, named channel masks and voice descriptors, and replaced speculative sample categories with neutral group labels. Made tile dictionary operands explicit. The note at UnresolvedMenuByte explains why the footer establishes no continuation.

[Targeted check](../analysis/notes1/check_final.py) verified continuous unit coverage of 393232 bytes, source labels for 685 named units, and symbol resolution across 1952 branch, call and jump references. [Audit](audit.json) passed all 773 regions and 1033 unit records. No outstanding editorial entries. The audit performed a fresh [byte-identical rebuild](verification.json) against SHA-256 52cf4adac5cfa3f3b1091838947151e338a3f9a48577a4e03eb1829fc1291302 and refreshed [reading-after.asm](reading-after.asm). Source SHA-256 7098fbd28bd2040dd18fce92f2e0b4315806c7fdccf595ffde1e59f81ec368e1. Classification remains incomplete. No map, execution or gameplay changes.
