# Final editorial review · pass-003

Compared the assembly, mapping and inventory with [round 2](../analysis/round-2/commentary/editorial-audit.md). The only assembly changes describe the two manual boundaries. The earlier climb stack and cell address corrections stand. Checked the contiguous physical partition, each first unit against its region start and all 471 unit locations against the next label. No outstanding editorial corrections.

* At [AfterAppend](source/game.asm#L732), file $01DE, AppendRaw has returned and the next call targets CommitSelection.
* At [PauseGap](source/game.asm#L2507), file $21CF, TogglePause jumps to RequestSound or branches past the byte to ResumeOnStart or PauseDone.

Both names describe position. The [manual classifications](../analysis/manual-fallback.md) have zero confidence and no execution view. A separate RTS and residue remain possible in each case. The [other unresolved meanings](uncertainties.md) are unchanged. Editorial acceptance adds no structural or execution evidence.
