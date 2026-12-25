# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • pass-001

The initial pending inventory above is now reviewed. All 843 entries have source locations, including the six unknowns. The 1,508 unit slices partition [0,524304) exactly. A routine can span multiple static and observed slices. The source includes 19,104 instructions in PRG 0, 2 and 25–31. Data review includes all PRG banks, the header and 32 CHR banks. No deferred classified ranges. Editorial acceptance is pending.

The main changes are in [game.asm](source/game.asm). Follow SoundUpdate through phrase decoding and channel ownership, LoadRoom through the three parallel room columns, RunRuleList through both handler directories, and TickMotions through its stack continuations. Each scheduler saves a JSR return point for the next tick. Combat aliases overlap adventure buffers. Names describe the predominant use in each view. See [uncertainties](uncertainties.md).

The pass used D1 replay and static evidence, indexed consumers, register and stack data flow, adjacency and table patterns. No new execution or changes to structural classification. The local analysis/c1* files document a one-time editing process against the prepared source. Do not replay over later changes. Direct memory operands and direct transfers have symbolic names. Immediate numeric parameters remain where they are local values or the bank behind a split pointer is unclear.

Fresh [verify](../analysis/c1-verification.json) returned byte_identical=true, source SHA-256 dc054bc93bdc8969234e653fcf50f8c1702d564c4e1b11f4e15b33981197ed49. Refreshed [reading copy](reading-after.asm). Checked source locations, contiguous physical coverage, naming and equality of the frozen map and state to the current files. No final audit.

## Final editorial acceptance • unchanged pass-001

The [editorial audit](../analysis/editorial1-audit.json) passed with 843 reviewed regions and 1,508 reviewed unit slices, a byte-identical rebuild and refreshed [reading copy](reading-after.asm). Source SHA-256 09edee8b9dff3ebe1c275e0d876967443c384d987bf5225c0801f90194104e4c. The frozen map and state still match. Prior C1 source and inventory are in analysis/c1-prior for reproducibility.

Checked address-derived names, memory operands, branch destinations, saved return-word byte order and bank context against the R1 investigation. Corrected the sprite writer dispatch columns, button latch and command table descriptions. Both endings use report template zero. Their saved selectors differentiate the later credit actors. Clarified the report queue, loss-room calculation and six ambiguous tails in source. [Updated evidence and limits](uncertainties.md). No pending editorial or classified-source work. Six unresolved structural bytes remain.
