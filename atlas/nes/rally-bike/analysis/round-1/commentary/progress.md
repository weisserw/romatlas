# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current source reviewed

All 560 physical entries, covering 131088 bytes, now have source references in [review.json](review.json). Its 780 unit slices split routines and structures at the scaffold boundaries. The only unknown is explained in [uncertainties.md](uncertainties.md). No classified ranges deferred. Editorial audit remains pending.

The [source](source/game.asm) covers 9714 instructions, 1262 direct control targets and entry points, all page-specific assets, tables and header. Named RAM, I/O, slot arrays, audio fields and constants replace raw references. Follow Nmi for the alternating sample sets, CheckRoadEvent for loop-qualified records, ReadTerrain for quadrant selection and StepStream for the command interpreter. The page-three tally can remove a subroutine return before resuming the interrupt handler. Vehicle artwork and several modifiers retain mechanical names.

Checked the source against the pass-001 instruction boundaries, footer pointers, table consumers, fixed/switch dispatch and d1 scenario evidence. Local analysis/c1 contains the round-specific integration notes and scripts. The edited assembly is authoritative. Do not rerun the integration over later edits. Verified complete builds after symbol integration and after consistency checks. [Final verification](verification.json) was byte-identical, and the [reading copy](reading-after.asm) was refreshed.
