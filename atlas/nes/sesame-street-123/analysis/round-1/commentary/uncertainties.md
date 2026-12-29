# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 structural questions

- CPU $D89D–D8A0, file $58AD–58B0. ShapeValues in pass-001b contains 00 56 A0 00. PrepareFigure masks the style to one bit before the lookup at $D802. It stages a video callback at $D89F before leaving via the split wait. The final two bytes would initialize Y to zero before UploadFigureRows reads the staged grid with Y and advances it. Check callback installation, NMI execution and any competing uses. Likely shorten data by two and start code two bytes earlier. Preserve the current partition until reviewed.
- CPU $FE6E–71, file $7E7E–81. The title generator jumps to PlaceTitleStar. The skipped sequence would read MainChoice and branch to the same instruction either way. Compare redundant jumps including $9FEE and discarded loads at $AC31 and $BF64. Check whether selector reads recur specifically in mode two, whether the generation path would preserve state with those instructions present, and whether any nearby table accounts for the interval. These comparisons can test an obsolete code fragment interpretation without asserting runtime execution.

### Mixed uses of CHR

[Bounded check](../analysis/chr1.py) and [file ranges](../analysis/chr1.json) use physical file offsets including the header. DecodeScreen at [game.asm line 13632](source/game.asm#L13632) reads 16 source intervals from five streams. Page seven repeats the last sixteen bytes of a preceding run. The [page-five lists and grids](source/game.asm#L16454) span file [$D6A0,$D9E3) and [$D9E3,$DE7F). All 37 deltas from PRG $D242–D266 lead to negative list headers. The last list contains eight triples and a lone $80 follows. For all 122 bytes of $D1C8–D241 the record length equals width times height plus one header. The next CHR byte begins the $C5FE script's second copy, followed immediately by the $B41D script's first copy. The code installs page five for buffered reads in ReadComposite and ReadFigure.

Check whether the evidence warrants more precise CHR roles than the existing page-wide Image entries. Keep physical CHR identity and any genuine pattern reuse. Distinguish the list reader's index behavior from the layout itself. For positive input the prefix loop includes index zero as well as the requested index. No exhaustive tile display claim. Unused tile slots, exact art identities, the caller for PositionGenerators, and the purpose of the discarded lookup in InitCountRound remain open.
