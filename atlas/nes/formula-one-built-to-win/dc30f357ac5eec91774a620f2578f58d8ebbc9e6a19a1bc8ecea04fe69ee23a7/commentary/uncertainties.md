# Commentary uncertainties — current pass-009

All 262,160 physical ROM bytes are classified (100.00%; zero unknown). Current
source readability covers every classified region and meaningful discovered unit.
The remaining questions concern semantics, natural reachability and valid-input
limits, not deferred structural or editorial work. Final acceptance details are
in editorial-audit.md.

## Historical round 3 limitations (superseded structural counts)

At round 3, current-source readability covered all 257,004 classified bytes. The 5,156 bytes in
141 exact unknown intervals retain structural ambiguity; these are not deferred
readability ranges. Prior full commentary and the original round-two limitation
record are preserved in ../analysis/round-003/commentary-pass-006-preserved/.

Shared helpers now have bounded valid-input bank/stack/return contracts in
../analysis/redirect/r002-a001/contracts.md. These resolve the earlier R2-D02
continuation frontier under stated preconditions, without universal termination,
malformed-record safety or natural-caller claims.

- Inline field payloads, twelve additional menu dispatch slices, mapper/palette
  catalogs and the accepted command tables now have source format explanations.
  Other unknown selector domains/entries remain local. The music table supports
  seven words, not an eighth word manufactured from the first handler's bytes.
- Championship stage is RAM $07F8. The stage wraps modulo sixteen; first place on
  wrap enters the ending state. $07F9 low bits are not the GP number. Artificial
  finish/ending evidence does not establish natural championship completion.
- Course programs, curve containers, audio streams, display scripts and encoded
  dialogue/dictionaries now have consumer-backed boundaries and mechanical names.
  Curve strides are row-start metadata: two decoder reads reach the next row and
  three consume fewer bytes. Exact original packing/generation remains unresolved.
- AudioReadAuxiliaryWord loads a catalog high byte and then overwrites A with RAM
  $26. This is preserved, not repaired. Unreferenced event-like slices and nearby
  generic bytes have no invented sound identity, unused-space or duration claim.
- Display rows use $FF return, literal/RLE payloads and nested indices; zero is
  not the terminator. All roots were parsed, but every script's natural selection,
  rendering and CHR-picture association are not established.
- Text source can contain high tiles, controls and dynamic RAM substitution.
  $FF-delimited backing does not guarantee a self-contained rendered message.
  Existing literal Text fragments retain their content labels and classification.
- RAM overlays remain important: menu coordinates share course-pointer/wait bytes;
  racer motion arrays become result time digits in the result routine. Source uses
  consumer-scoped aliases. Some equipment/license choices, motion-pair game units,
  physics scales and exact original author names remain uncertain.
- Generic patterned Data at $1A010..$1ADB1 and $1ADF8..$1AEF0 retains the bounded
  reference/neighbor/conflict review in the disassembly handoff. No specific consumer
  or single-table format was established. Other generic/fill Data retains sound
  prior inspection, without claiming it is padding, dead or available storage.
- CHR remains sixteen 8 KiB banks of NES two-bitplane patterns. Individual picture,
  animation, palette and nametable associations remain unresolved.

Prior useful mechanical explanations/reviews were carried by physical boundaries,
then reverified against the current source. This historical review preceded round4 structural completion and final editorial
acceptance; it makes no full hardware/game compatibility claim.


## Round 3 dependency review

The packed-price helper at bank11 BC44 / physical $17C54..$17CA4 adds the decoded
price/award and clamps the four-byte balance at $05F5E0FF. The prior CompareShopCost label
was wrong; source, both callers and inventory use AddPackedPriceToBalanceOrClamp.
The exchange caller credits the old car after charging for the selected car; a separate course/rank caller credits its prepared award.

Audio synchronization/stop removes the music command-loop frame ($80C9), not the
outer AudioUpdate caller frame. Temporary audio mapping has effective lower0/1 while
the saved mapper shadow separately identifies the restored12/13 pair. DCEC returns
12/13 from entry6/7 through recipes eight and seven. Supported valid records and
consistent MMC1 shadow remain material preconditions; malformed inputs and an
eighth music command are not covered. AE12 uses its four-byte inline object payload
and returns with4/5. Fixed C329 establishes12/13 with recipe seven before its lower
table reads; it makes no universal FE90-handler return claim.

The bank12 sprite catalog has ninety-two pointer entries. One count-eleven body at
physical $18C7C overlaps the next record pointer at $18CA5 by four bytes. Source
explains the counted Y/tile/attribute/X consumer and this local shared-data/schema
uncertainty; generic Data does not assert exclusive allocations. Menu and mixed
graphic/traffic/parameter catalogs retain bounded consumer/pattern explanations
without invented complete schemas. Numeric Data $074CA..$0750A ends before newly
supported menu code; encoded FF boundaries and one rank-two leading glyph retain
their exact split classifications.

Replicated reset RTI upper/vector views and lower BFD5 bootstrap views are distinct
physical records. Header prefixes and inline dispatch tables remain Data; pointers
alone do not establish natural execution. The save repair frame restores exactly
three saved stack bytes and reconstructs SRAM-copy pointers separated by $0300.
Unknown residuals retain explicit local boundaries and unresolved entry/format
notes; they do not inherit fallthrough merely from adjacent supported code.

No new structural redirect question is required for readability. Existing residual
frontiers remain in analysis/unknown-round-003.json and the disassembly handoff.
These limitations preserve the existing evidence rather than weaken classification.

E896 merges recipe selectors nine, sixteen and twenty. Its immediately preceding
LDA #$10 is only one predecessor and does not fix the incoming mapper recipe for
all callers. Current source states this exception at the merge. C539 loads three
bank12 raster-table pointers into $FA..$FF and returns Y zero; it does not itself
write OAM coordinates.


## Round4 scope correction
No structurally unknown ROM bytes remain on pass009. Former unknown-continuation statements were revised locally; semantic caveats remain. The isolated player-only collision entry at physical1BB15..1BB2A has a supported static actor ABI but no established actual caller. The bank3 packed-price clone likewise has no established natural caller. Valid traffic bucket indices0..4 require initialized slots/depth in the64-row perspective domain. Raster CHR writes require MMC1mode3, valid CHR values with bit7clear and valid counters; recipe7 explicitly establishes lower12/13 before result-name consumption. Inline four-byte copies consume their own JSR return and resume atcall+7. Exact visual/audio names and mixed data catalog internal partitions remain unresolved where noted; none are unreviewed structural gaps.
