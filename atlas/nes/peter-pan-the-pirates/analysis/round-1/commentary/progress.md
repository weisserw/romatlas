# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 complete on pass-002

Reviewed all 167 regions and 392 units. Source inventory covers all 196624 bytes including the header, 8740 instructions and all CHR sets. No deferred ranges or unresolved naming backlog. Reviewed banked call targets, serial mapper writes, RAM aliases, directional probes, HUD publication, enemy slots, bonus room swaps and music cursors. See uncertainties.md for interpretation bounds.

Fresh verify passed byte-identically, recorded in verification.json. Refreshed reading-after.asm and checked every review location against source/game.asm and every inventory length. Final editorial audit remains pending. Historical editing aids in analysis/r1 are specific to the frozen baseline and must not be run over later edits.
