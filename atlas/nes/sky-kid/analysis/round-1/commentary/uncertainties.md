# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The five classified-source gaps remain unknown, including where a residual instruction sequence looks plausible. Physical ranges below are inclusive hexadecimal. Line numbers are for this verified source only. See [original research](../analysis/investigation.md) and [policy](../evidence-policy.md).

- 3FF9–3FFE and 400C–400D, [steering gap](source/game.asm#L5996) and [pair](source/game.asm#L6017). Check a low-bank mirror as a reset contract. Distinguish the vector fetch alias, the low stub, the RMW reset effect and the destination after the mapper write. The adjacent displaced direction tail has a separate contract.
- 745F–7467, [NMI gap](source/game.asm#L14209). The final branch points into the preceding call operand. Compare a former loop over the mapper preset with the five-write groups of CommitMapperRegisters. Establish the first surviving byte independently of whether a replaced entry can execute.
- 7FD8–7FDF, [post-license interval](source/game.asm#L15794). Compare the terminal PPU address writes to [ResetPaletteAddress](source/game.asm#L14438) and other direct writers. The register choices differ. Check the prefix separately from the possible LDY, STY and RTS suffix.
- 8004–8009, [before vectors](source/game.asm#L15816). Test a metadata interpretation against bounds and alternative encodings. The neighboring fill alone cannot decide this interval.

Actor names express motion and collision behavior. Exact artwork identities, sound titles, every CHR page's use and natural reachability of all variants remain uncertain. No new runtime claims. The flight buttons are named for the masks consumed by CheckManeuver and FirePlaneShot. Earlier control notes should be checked against captured port bits before assuming named controller bindings. The indexed directories use the constant PRG window established in pass-001. Record comments identify selectors that point at each start, not necessarily all paths that can reach the bytes. The grouped report, scene and effect scratch names describe local interpretations of shared memory.
