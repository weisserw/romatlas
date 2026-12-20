# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* Redirect should inspect [CallUpperBank](source/game.asm#L11451), [StageLoaderArgument](source/game.asm#L12010) and [LoadStageRecord](source/game.asm#L10253). Physical [$1C8E9,$1C8EB), fixed bank 14 at CPU $C8D9, decodes as SBC in pass-001. The preceding call to $C613 with X=11 advances the stacked return by two and uses the word as a vector to bank 11 at $BDF5. Compare the observed next fetch on return with $C8DB and check for any independent entry to $C8D9. The apparent subtraction is left in the verified listing solely to preserve the classification.
* [AlternateTurnSwitch](source/game.asm#L15854) resembles [SwitchTurns](source/game.asm#L15820). Its two call operands remain numeric. Compare the target alignment and bank selection against the turn save and restore entries before attributing an equivalent function.
* Four possible overlapping BIT prefixes in the audio bank and five bytes adjacent to returns and vectors remain unknown. See [pass-001 investigation](../analysis/investigation.md) and [toolkit limitations](../analysis/toolkit-issues.md). The wraparound store in LoadScreenSplit targets low RAM and supplies no ROM read evidence.
* The names of tool, motion and actor effects describe static behavior. Story sequence numbers indicate descriptor order. Individual scene identities, exact animation assignments, sound event extents, mixed stage sublists and individual CHR tile uses remain uncertain. Checks included indexed bases, split and interleaved address consumers, local record patterns and the phase-one physical boundaries. No additional reachability claims.
