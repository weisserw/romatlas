# Final editorial review · pass-001b

Reused C1's reviewed inventory and bounded data investigation. Checked all 730 split unit records against nearby definitions in the listing and adjusted source references for the expanded symbol table. The scaffold retains all 634 regions. No new structural classification was needed.

- [Terrain](source/game.asm#L1826) now distinguishes packed samples, coordinate variation, edge masks and the two neighboring strips. The grid ends before the nine $FF bytes [at the upper tail](source/game.asm#L2660). Checked all eight vector copies against their physical bank ends. [R01](../analysis/redirect/r01/review.md) explains the two alternate interrupt targets and the duplicated writer with uncertain entry.
- Replaced branch names that described incidental instructions in the terrain, [text](source/game.asm#L2951), [scroll](source/game.asm#L8137), [bearing](source/game.asm#L8677) and [duel](source/game.asm#L24562) paths. Added scratch aliases and constants for field expansion, cell bounds, tile counts, display masks and force arithmetic. Verified the decimal formats, signed movement, range approximation and force floors against the instructions.
- Checked symbol definitions for address suffixes. Numeric offsets into pools and immediate literals remain where a role is unclear or arithmetic is self-explanatory. Other branches retain descriptive tests or effects where no stronger purpose is established. [Uncertainties](uncertainties.md) cover shared storage, exceptional paths and mixed data pools.

The [audit](audit.json) checks inventory and naming, rebuilds the listing and refreshes the [reading copy](reading-after.asm). The semantic judgments above rely on manual review.
