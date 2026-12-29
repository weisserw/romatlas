# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001

The frozen baseline and both live files match b0c95f3d. Read [disassembly findings](../analysis/r1/handoff.md), the gameplay record, region evidence, the predecessor ledger and the full instruction and data inventory. [Editorial notes and integration scripts](../analysis/r1/editor/) document this pass only. Do not run the editor over later work. The maintained [assembly](source/game.asm) is authoritative for commentary.

Reviewed all eight PRG pages, reset aliases, header, build tags, vectors, sixteen CHR slices and four unresolved intervals. The [inventory](review.json) has 1,131 reviewed entries and 1,541 unit fragments, clipped at the existing evidence boundaries. It records 1,046 named explanations including data and significant control blocks. All 14,245 instructions are retained. There are 2,298 labels and 668 named values or aliases. Dispatch words use named handlers. CPU window, RAM field, input, display, sound and state names distinguish the main call paths. For examples see StartSound, AwardPlacings, RespondToTerrain, PlaceOnPipe, JudgeAerial, DispatchInline and RunObjectSlots.

Edited source batches and the final listing rebuilt byte-identically. [Final verification](verification.json) covers source 995bee56 and ROM f37307ec. The [reading copy](reading-after.asm) was refreshed after verification. No classified ranges remain deferred. [Limitations and structural questions](uncertainties.md) cover the four unexplained spans and uncertain field meanings. No map or phase-one evidence changed. Full editorial acceptance remains pending.
