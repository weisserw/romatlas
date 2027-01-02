# Final editorial review for pass-003-manual

All 717 physical ranges in game.asm match the current inventory in order, length and kind. All 2,199 unit records are reviewed. Compared the C2 source with C3 and reused the unchanged reviews. Checked labels and constants for address suffixes and reviewed the three changed boundaries against the frozen state. No pending source work or known editorial defect remains.

At each AfterBrickFlash label, the preceding RTS returns before the isolated $40. The local comments and inventory distinguish [manual classification](../analysis/fallback.md) from the still unresolved interpretation. The FF run begins one byte later. Each record uses its own group of four PRG banks.

In the reading copy, ChooseProbeGroup and SampleProbe explain the size and direction offsets, low nibbles and row bounds. DecodeEvent identifies pitch and control families from the high nibble. LoadStage distinguishes a saved half-page from a new layout. RestoreSavedPair consumes the high cell first, then shifts up the second one. NewBoard explains the wrapping counter and terminal flag before row decoding.

ReleaseTrap explains which appearances can duplicate. SearchTrapClone now states the six-slot bound and the exit without a copy. CloneTrappedBall preserves fractional coordinates across the slot change before the caller chooses a new angle. The earlier [review](../analysis/round-2/commentary/editorial-audit.md) covers the palette transfer, timer writes and detached entries. See [uncertainties](uncertainties.md) for remaining interpretation limits.
