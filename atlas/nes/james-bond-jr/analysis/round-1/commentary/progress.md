# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 commentary handoff

Reviewed pass-001b across the entire source. [Inventory](review.json) covers 1,474 entries, with 993 distinct named code units split across 1,303 code regions and 117 named data, image and text structures. Generic data retains uncertainty notes. Checked coverage, contiguous code units, source line bounds and names. No commentary ranges deferred. Full editorial acceptance remains pending.

[Buildable assembly](source/game.asm) and [symbols](source/symbols.inc) cover scene dispatch, input edges, room decoding, score carry, projectile and actor state, puzzle buffers, audio and raster timing. Examples include CompleteQuest, LoadRoomDirectories, DecodeMapSymbol, AddScore and FindFreeShot. Comments and symbolic operands were applied with local scripts under analysis/c1 from the frozen first-round source. These are historical scripts tied to this exact baseline. Do not replay them over a future source.

The first build caught a duplicate constant name and a later byte comparison caught an overlapping RAM alias. Both were corrected. Repeated draft inventories were consolidated and rechecked. [Fresh verification](../analysis/c1/verification.json) matched all 262,160 original bytes with SHA-256 a024d87689c21feaad4a53e2dc66b8aa5a7c9dc5834bc80d6dc5fc3d062a3f53. [Reading copy](reading-after.asm) refreshed. No toolkit issues found in this phase. [Report](../analysis/toolkit-issues.md).

Classification remains incomplete at 51,214 code, 209,985 data and 961 unknown bytes. See [uncertainties](uncertainties.md). Redirect should investigate [C1-actor-pair](../analysis/c1/leads.md) including the possible data conflict and continue the [disassembly leads](../analysis/d1/evidence.md). No map or analysis store edits.
