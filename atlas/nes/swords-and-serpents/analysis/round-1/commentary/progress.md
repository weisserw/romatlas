# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## C1 completed against pass-001

The initial pending state above is superseded. Reviewed all 494 scaffold entries, including 351 code regions totaling 30,296 bytes, 142 classified non-code regions totaling 100,791 bytes and one unresolved byte. The [review inventory](review.json) has 653 unit records, including portions of routines split by structural boundaries. No deferred readability ranges. Final editorial acceptance is pending.

[Buildable source](source/game.asm) and [reading copy](reading-after.asm) use role-based branches, CPU aliases, shared RAM and per-routine scratch names. The reading copy adds two lines before game.asm. Picture suffixes are resource indices into the offset table. The original physical data boundaries and source assets remain intact.

Representative reading checks, with line numbers in game.asm

- At 2142, ReadMemberPassword reverses five-bit symbols, checks the keyed low three bits and reconstructs stats and worn-item flags. UpdateAudio at 4224 distinguishes register effects from score commands and timed channel steps.
- At 6918–7170, RenderMap samples four adjacent cells, chooses a visible side for each edge, combines wall bits and lays out the resulting tile quartet. At 13591–13673, BuildSpriteFrame separates patch and base strides, selects packed color pairs and publishes the completed sprite page on a frame boundary.
- At 16130, SelectMenuItem handles hidden nodes by following or reversing links. At 16625, BeginEncounter compares initiative, distinguishes retreat from defeat and preserves the victory result for callers.
- At 19255, UnpackRunChunk checks the output bound before consuming a literal or repeated run. CheckFloorEvents at 19592–19643 distinguishes a triple sentinel from a valid coordinate and resolves the payload before switching banks.

Reading checks led to separate names for reused scratch pointers, a correction to the menu repeat and cursor field order, and an explicit note on the opcode read during ColorTransition. [C1-return and remaining semantic limits](uncertainties.md) cover the only unknown at file $1AA03. See UseItem_Dispatch at 7633, ItemActions at 7651, EquipItem_Apply at 7857, DiscardItem at 7882 and ShowNotice at 15703. No classification proposal from this phase.

Fresh [verification](verification.json) passed byte-for-byte for SHA-256 99f939e6f62a4b89cff8449dc68e8b2861bdc3e7edfab2dd47fc23b2e8547fbb. Reading copy refreshed after verification. Historical scripts and annotations in ../analysis/c1 are specific to the unedited pass-001 scaffold. Do not rerun them over maintained source or later review credit.
