# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C1 — pass-001

Current-source readability complete across PRG 0–15, header and CHR 0–15. [Assembly](source/game.asm) and [reading copy](reading-after.asm) retain physical ranges and switchable CPU aliases. [Review](review.json) contains all 800 scaffold entries and 995 reviewed unit fragments, checked for continuity through file end, source location bounds and nonempty coverage. Final editorial audit remains pending.

The local [working notes](../analysis/c1/notes) follow the paired CPU views and include the court state machines, ball motion and arithmetic, animation callbacks, projection, menu and timing systems. [Table descriptions](../analysis/c1/tables) build on the D1 access and boundary analysis. Source assigns bank gates to specific targets and uses symbols for direct memory, calls and branches. Shared scratch pairs are reused across independent callers. Both coherent assembly edits verified byte-identically. The [final verification](verification.json) covers source SHA-256 4d97e4b1c58139e6ed334cb90bc84ab68f7befd53a6b5789e92a0ee77e21bf92. Reading copy refreshed after verification. Frozen state and map still match D1. No new runtime interventions.

No deferred commentary ranges. The sole structural ambiguity [0x1ff64,0x1ff67) has a boundary note and [redirect question](uncertainties.md). Unknown game-level semantics are listed there. No map edits or change in reachability claims.
