# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1, pass-001a

Completed the current source review across 871 code spans (18,223 instructions), 30 data spans, one text span and sixteen CHR blocks. All 152 unknown intervals have boundary notes. The scaffold retains 1,070 entries with 1,164 reviewed unit slices. No classified ranges deferred. Final editorial audit is pending.

The source names fixed and paired-bank entries, dispatch words and handler lists, branch destinations, RAM, mapper ports, table operands and recurring constants. Examples include CallPrgPair, AdvanceGameClock, ExtractPlayerAttributes, CheckProjectedOverlap, FlushVideoQueue and PackSelectionBits. See uncertainties.md for remaining meanings and ../analysis/commentary1.md for structural questions.

The configured toolkit rebuilt the source byte-identically against the input SHA-256 4c0aed6dc8353362e1aded4e61e252e30b6c1f8a3347d8749735bf2507e89d6e. Verification is in verification.json and reading-after.asm was refreshed. Source SHA-256 b0a8239a2727ae7016373a70276d3bcb27ccd01d40d27edfb927a0352d9fd7bf.
