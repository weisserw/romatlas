# Round 3 commentary handoff

Current-source readability complete for verified pass-003. All 602 intervals and 1,534 unit records [reviewed](review.json), covering 37,347 code bytes and 224,813 other bytes. No ranges deferred. Classification includes the user's one-byte exception. Final editorial acceptance passed.

Both frozen inputs changed. Preserved the [round 2 tree](../analysis/round-2/commentary/) before preparation. Compared all 601 retained regions including their views, generated listings, image and layout. Only the Manual annotation was added. Transferred the prior source and names with source lines preserved, checked the full partition and source references, and reviewed the [panel boundary](source/game.asm#L8284) separately. No new semantic claim. See [uncertainties](uncertainties.md).

Checked long stretches and consumers in the refreshed [reading copy](reading-after.asm). Examples of changes and checks follow.

* [Air pose](source/game.asm#L2713) and its historical copy distinguish the old timer at seven from the new timer at 28. [CollectItem](source/game.asm#L16456) now owns its four inventory branches.
* [FireFan](source/game.asm#L12897) reuses type and biased offsets for three requests. [SpawnRelative](source/game.asm#L22621) searches eight slots, handles page carry, preserves horizontal motion and leaves the pointer past the pool on exhaustion. Named the offset arguments at call sites.
* [Interlude actors](source/game.asm#L24585) patch the first of three slots from six bytes per eight-byte record. [LoadScene](source/game.asm#L24624) follows the stage pointer in bank twelve, unpacks scene settings and a spawn pointer, then programs four CHR banks.

[Fresh rebuild](pass-003-verification.json) byte-identical. Confirmed frozen inputs still match the current map and saved state.

## Final editorial acceptance

The [strict audit](audit.json) passed for all 602 intervals and 1,534 units. The [fresh rebuild](verification.json) matched the ROM byte for byte. The refreshed [reading copy](reading-after.asm#L8836) separates the one Manual byte from the preceding panel fields and the copied operand. The user authorized generic Data of unknown meaning only for physical [53294,53295). A detached return and overlay residue remain plausible.

Checked [FireFan](reading-after.asm#L13449) through [SpawnRelative](reading-after.asm#L23173), including slot exhaustion and the caller's writes. Followed [pose expansion](reading-after.asm#L24532) from four-byte records through clipping and reflection, and [scene loading](reading-after.asm#L25176) from the stage pointer through the four CHR writes. Checked symbol suffixes and confirmed every review interval and its evidence matches the current map.
