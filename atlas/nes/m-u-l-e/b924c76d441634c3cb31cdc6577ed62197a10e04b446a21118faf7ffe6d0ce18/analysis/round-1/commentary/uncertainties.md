# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 investigation handoff

Offsets include the 16-byte header. The five gaps are binary in [the local source](source/game.asm). No classification changed. The [static path inventory](../analysis/graph1.py) and [structural evidence](../analysis/structural1.md) record the current boundaries.

* File $149C4, pair 5 $89B4, [before PriceToRow](source/game.asm#L5207). The single possible DEX would convert a high-byte index to the low byte of the commodity baseline. Check for an independent entry convention using odd versus even X. The currently named direct entry uses an even index.
* File $183F5 and $18768, pair 6 $83E5 and $8758, [after PlacePlotCursor](source/game.asm#L11999) and [after starting cash adjustments](source/game.asm#L12460). File $1E076, fixed $E066, [after PollControllers](source/game.asm#L23468). All three are a second $60 before a new routine or data. Compare support for single-byte return stubs, including address arrays or selector conventions that independently land on the second byte. The first return suffices on the known paths.
* File $18B4B–$18B4D, pair 6 $8B3B–$8B3D, [in FieldLoop](source/game.asm#L12963). The three bytes would store A to FieldInputLock at $6447. The carry-through of a valid value for that lock on an alternate path deserves checking against the active-lock and unlock sites in [CheckPlotAction](source/game.asm#L13096) and the visitor gate. Nearby branch targets bypass the three bytes.

The plot and market algorithms have static descriptions. The exact intended weighting of computer decisions, high-level purpose of some delay flags, source of several short constant rows and exceptional arithmetic preconditions remain uncertain. Voice cue names follow call sites. They are not transcriptions. Four-byte scoring values live in six-byte records. The extra bytes are left uninterpreted. Data names do not imply a natural visit to the corresponding screen. The site-specific aliases describe the current use of reused storage and are not permanent ownership claims.
