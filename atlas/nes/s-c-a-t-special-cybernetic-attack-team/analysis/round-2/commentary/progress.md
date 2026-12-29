# Commentary progress

## Round 2 • pass-002

Current-source readability complete. The map and state both changed. [Round 1](../analysis/round-1/commentary/progress.md) remains intact. Fresh preparation verified the new baseline. Comparing generated listings and all region boundaries and evidence identified five changes covering seven bytes. The remaining 782 records kept their valid review, with affected dependencies checked again. [Inventory](review.json) now covers all 262,160 bytes with 787 reviewed entries and 1,564 reviewed unit records. No ranges deferred. Editorial acceptance remains pending.

[Source](source/game.asm) includes the five inferred exits, explains the row loop's restored index and fast-shot cleanup, and distinguishes burst, straight and spinning shot IDs. Corrected the block and field reset labels, expanded short state and helper explanations, and named previously unindexed resource runs. The five speech records now have explicit counts, endpoints, intervening bytes where present, and corresponding adaptive step tables. See [limitations](uncertainties.md).

The [source walk](../analysis/c2/locations.py) matched all 13,298 instructions to the new frozen listing and checked 2,905 direct control transfers against named instruction starts. It located each record by physical position. Both edited builds matched. Final [verification](verification.json) returned SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8 for the ROM and 48d5c56d9e830b24ebd5710a94002d2f495a95ed3aac79fe3f86eea09128e558 for game.asm. [Reading copy](reading-after.asm) refreshed afterward. Local scripts document the one-time migration. Preserve the edited source and assets directly.
