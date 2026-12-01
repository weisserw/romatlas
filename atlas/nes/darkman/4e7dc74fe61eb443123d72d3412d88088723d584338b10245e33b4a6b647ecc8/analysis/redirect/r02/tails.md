# r02: bank tails, DPCM samples, bank-6 $A6FB-$BF5F (commentary Q1-Q3)

All bytes below are already classified Data in pass-002; these are role/extent refinements (no byte gain).

## Bank 6 $A6FB-$BF5F (phys 0x1A70B-0x1BF6F, one rule-A generic region of 6245 B)
- Music: r01 music.py coverage (music-cover.json) continues into this region: pattern94 starts $A6C6 (in the L008
  region $A64C-$A6FA) and runs to $A730; then pattern95 $A731-$A734, 96 $A735-$A749, 97 $A74A-$A74D,
  98 $A74E-$A756, 99 $A757-$A769, pattern100 $A76A-$A78C (ends with $80). Pattern 100 is the last entry of the
  101-entry pattern pointer table ($8D3F/$8DA4); the highest pointer is $A76A. Observed CPU read: $A782 (stage14
  scenario, analysis/observed-reads.json) lies in pattern100. So $A6FB-$A78C (phys 0x1A70B-0x1A79C, 146 B) is
  music pattern data with consumer-anchored extent (same evidence as L008); the rule-A region boundary at $A6FB
  currently splits pattern94.
- $A78D-$BF5F (phys 0x1A79D-0x1BF6F, 6099 B): no pointer, consumer or observed read. Content alternates
  256-byte pages of `xx 00` pairs and $FF runs with sparse cleared bits (e.g. $A7FB `fd 00 ff 01 f5 ff ff..`,
  $A900 `45 00 64 02 a4 00 ..`), i.e. the uninitialised development-memory pattern that also fills the other bank
  tails (below). Ends at the fixed-position ResetStub_Bank6 $BF60 (every bank has its reset stub at $BF60/$FF60).
  Generic data (unused fill); a padding kind is plausible but the exact fill start is not needed.

## Bank 7 tail $F643-$FF5F
- $F643-$F67F (phys 0x1F653-0x1F68F, 61 B): `ff` with sparse single cleared bits; follows IrqHandler (ends $F642)
  and ends exactly at DpcmSample0 $F680. DMC sample addresses must be $C000 + 64*n, so the gap between code end
  and the 64-byte aligned sample start is alignment padding (toolkit map kind `padding` exists, docs/protocol.md).
- DpcmSample0 $F680-$F87F (phys 0x1F690-0x1F88F, 512 B): DmcSampleAddr code $DA, length code $20 -> 513 bytes;
  the 513th byte ($F880) is the first byte of sample 1 (shared).
- DpcmSample1 $F880-$FD90 (phys 0x1F890-0x1FDA0, 1297 B): address code $E2, length code $51.
- Q3: the sample tables ($88FD length[2], $88FF address[2]) are bounded by the SFX pointer table at $8901 and
  PlayDmcSample indexes them with pattern byte - $82; only two samples exist, so no third address code can
  point at $FD95. The bytes $FD91-$FE2C (phys 0x1FDA1-0x1FE3C, 156 B) keep the same delta-modulation
  character ($5A/$A5/$85/$58 mix) as sample 1: an unplayed continuation of the sample-1 source data
  (generic data; the "continuation" reading is an inference from content only).
- $FE2D-$FEFF ($FF fill with sparse cleared bits) and $FF00-$FF5F (`00 xx` stripes): dev-memory fill up to the
  fixed reset stub at $FF60. Generic data (unused fill).

## Other bank tails (already generic Data; recorded for consistency, no lead)
Bank 0 $BD.. zero fill; bank 1 $B733-$BF5F zeros; banks 2/3/5 alternate `ff` runs and random-looking
`xx 00`/byte noise; bank 4 $BF1A-$BF5F `xx 00` stripes. Same phenomenon as above. No lead: these are already
data and a padding claim would need an exact fill start that the noise pages blur; prospect = labels only.
