# Commentary progress

## C2 before redirect • pass-002

Current-source readability complete. The map and state both changed. [Round 1](../analysis/round-1/commentary/progress.md) remains intact. Fresh preparation verified the new baseline. Comparing generated listings and all region boundaries and evidence identified five changes covering seven bytes. The remaining 782 records kept their valid review, with affected dependencies checked again. [C2 inventory](../analysis/round-2/commentary/review.json) covers all 262,160 bytes with 787 reviewed entries and 1,564 reviewed unit records. No ranges deferred. Editorial acceptance was pending at this handoff.

[C2 source](../analysis/round-2/commentary/source/game.asm) includes the five inferred exits, explains the row loop's restored index and fast-shot cleanup, and distinguishes burst, straight and spinning shot IDs. Corrected the block and field reset labels, expanded short state and helper explanations, and named previously unindexed resource runs. The five speech records now have explicit counts, endpoints, intervening bytes where present, and corresponding adaptive step tables. See [limitations](uncertainties.md).

The [source walk](../analysis/c2/locations.py) matched all 13,298 instructions to the new frozen listing and checked 2,905 direct control transfers against named instruction starts. It located each record by physical position. Both edited builds matched. C2 [verification](../analysis/round-2/commentary/verification.json) returned SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8 for the ROM and 48d5c56d9e830b24ebd5710a94002d2f495a95ed3aac79fe3f86eea09128e558 for game.asm. [C2 reading copy](../analysis/round-2/commentary/reading-after.asm) refreshed afterward. Local scripts document the one-time migration. Preserve the edited source and assets directly.

## Final editorial acceptance • pass-002

[Editorial review](editorial-audit.md) complete after R2. Refined demo, DMC, speech and video resources. No deferred ranges or unresolved editorial dependencies. [Limitations](uncertainties.md) remain documented. The [audit](audit.json) accepted all 787 regions and 1,613 reviewed unit records, rebuilt the ROM byte-identically and refreshed the [reading copy](reading-after.asm). [Verification](verification.json) gives game.asm SHA-256 ca5e4ee8190ced7f9075db6504e81117a024ae637f9335784ad0d6ac2c025f2b and unchanged ROM SHA-256 a7260c3ec7b187685a16bdf8f9267a61b21a1995fbdf00b5ca078bdbcf6cbad8. Classification stayed at pass-002.
