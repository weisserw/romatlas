# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 commentary complete

Reviewed the full physical scaffold from byte 0 through 262159. [Review records](review.json) cover all 945 entries, including eight unknown intervals, with 1,270 unit records including split routines and the two overlapping immediate loads. No classified ranges remain deferred. Final editorial acceptance remains pending.

The [source](source/game.asm) and [reading copy](reading-after.asm) cover 12,622 instructions across PRG 6, 7, 10–15. All direct control transfers and memory operands use symbols. Hardware, scratch overlays, object arrays, audio voice state, meaningful constants and bank changes are named. Ordinary arithmetic values and unconfirmed selectors remain numeric. Review used the [phase evidence](../analysis/investigation.md), static instruction and reference inspection and [local working notes](../analysis/c1/notes). The notes and scripts in analysis/c1 describe this pass only. Maintain the assembly itself going forward.

* [Stage records](source/game.asm#L1501) use last-index plus seven-byte entries. [Burst allocation](source/game.asm#L11866) distinguishes the saved slot and record index. [Sprite projection](source/game.asm#L7146) uses separate pointer planes and reflected offsets.
* [Stage setup](source/game.asm#L6605) and [strip countdown](source/game.asm#L9431) support renaming StageDimensions to StageClocks in source. [PortalStageRead](source/game.asm#L7518) distinguishes the bank 12 read from the bank 11 preset.
* [Gameplay NMI](source/game.asm#L18185) transfers recorded input from [four CHR windows](source/game.asm#L20139). The [two](source/game.asm#L4573) [noise mode aliases](source/game.asm#L4818) distinguish the supported alternate starts from the two unknown audio gaps. The map and baseline remain untouched.
* [Remaining questions](uncertainties.md) cover the exact gaps, object and art semantics, bank aliases and suggested checks. No interpretation depends on natural completion of edited scenarios.

[Fresh verification](verification.json) passed after the final assembly edits. ROM SHA-256 82a9aaa2d9b390bfb9961f5f97d4ff9c370a480f846b637d5412ed36bbac0631, source SHA-256 a99fc31f7d1fd4f886a0d8f50315ffcf4d8efd47aaf54878ea07a0b50966de4a. Refreshed reading-after.asm with the commentary read command. Classification remains 262149 of 262160 bytes with 11 unknown.
