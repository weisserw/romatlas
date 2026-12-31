# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass-002

Region 917 is generic Data by explicit manual exception only. The classification changed without new evidence. The earlier limits below still apply.

## Round 1 findings

* Physical [0x1F2CB,0x1F2CC) in fixed 8 KiB bank 15, CPU $F2BB, has unknown meaning. See [game.asm](source/game.asm) lines 24659–24678. The preceding four groups match the color, address, collision-column and material operations. The last group repeats the four masks seen at $EDAC. ExpandBlock descends from quadrant three to zero. The ordinary SampleTerrain path assembles two quadrant bits. A negative X page can bypass the scratch refresh, so this is a caller assumption. Even an accidental index four would overrun all four fields together. The value $60 also decodes as RTS but has no established entry here. UpdateStageEffect has its own entry one byte later.
* [Redirect review](../analysis/redirect/r1/review.md) checked the replacement alias. RestoreChangedTile has no explicit eight-stage guard. A scene-nine lookup with ID low nibble zero could arithmetically reach $F2BB. Its only supported grid has properties zero or one over all 256 quadrants. No material-E tile qualifies, even assuming all persistent bits are set. The explicit CollectTile guard and the separate ReplaceTile base close the other identified lookup paths. No supported direct, split or biased return target was found. A new computed target or matching wider layout could change the decision.
* The [edited encounter route](../analysis/redirect/r1/boss.log) confirms the stage-zero behavior $41 and its $82 attack branch with physical PRG banks [12,13,14,15]. The initialized arrival is artificial. A full natural fight remains unverified.
* Behavior names describe the code, including timed movement, contact and encounter sequences. Exact character identities, some pickups, unused entries and natural visitation of static-only routines remain uncertain. CopyPartColorGroup at line 4918 has a coherent entry contract but no established caller. The alternate audio page read near line 7189 has unconfirmed mapper effects. Reset mirrors contain the same continuation as the fixed entry but a reset write can change subsequent fetches.
* Used the pass-001 evidence, checked indexed bases against callers and table dimensions, and distinguished PPU pages from CPU views. Repeated trailer and separator bytes, sparse page-end exceptions and template-like suffixes retain no invented semantic purpose. Sprite references into RAM do not establish a ROM upload source. No new gameplay or artificial execution was needed.
