# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete for pass-001

Reviewed all 1,253 physical regions. [Inventory](review.json) splits 890 distinct named code blocks and structures across 1,655 records, including every classified instruction (19,261) and all 32 CHR storage banks. The 35 bytes in ten gaps have boundary notes only. No classified range deferred. The final editorial gate is pending.

[Assembly](source/game.asm) and [symbols](source/symbols.inc) document MMC3 window use, NMI transfers, packed sound, actor task switching, movement and combat, object ownership, stage records, text controls and certificate handling. Follow RunTasks through YieldTask for the private twelve-byte stacks, or VisitList through InvokeVisitor for indirect calls. Directional labels and shared exits describe destinations. Scratch names indicate principal uses and some contexts have separate aliases. Material game meanings and unresolved structural questions are in [uncertainties](uncertainties.md).

Fresh [verification](verification.json) returned byte_identical true, SHA-256 281eacacd2ccf00498047b66a27abb3b74704d54070fe93faf82191fdb023d4c. Refreshed [reading copy](reading-after.asm). No input, map, state or toolkit change. [Toolkit report](../analysis/toolkit-issues.md) retains one nonblocking NES input validation issue. The round-specific editing scripts under analysis/c1 are historical and depend on the pass-001 layout. Preserve the maintained source instead of rerunning them against later maps.
