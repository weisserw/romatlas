# Commentary uncertainties

[Round 1 questions](../analysis/round-1/commentary/uncertainties.md) were investigated in [redirect](../analysis/redirect/r1/handoff.md) and [D2](../analysis/d2/handoff.md). No open structural question emerged in this pass.

The [row restore](source/game.asm#L946) and isolated returns at [volume output](source/game.asm#L11472), [shot removal](source/game.asm#L17947), [speech completion](source/game.asm#L19233) and [high clamp](source/game.asm#L19337) are static code. Their callers and practical use remain unknown. The high clamp has the weakest parallel because the low code lacks this exit. A matching transfer or competing read would warrant review.

[SpeechSources](source/game.asm#L19195) selects MMC1 pages 2, 1, 6, 0 and 3. [Playback](source/game.asm#L19249) decrements the count after the high nibble, with the low byte biased by one before playback. All five counts have nonzero low bytes. The physical packed records include a two-byte header and stop before or exactly at the repeated 49-row tables. Bytes between a counted record and its table have no established speech role. The repeated adjustment list on page 4 alone does not establish another clip.

Stage and scene data retain mixed internal boundaries. The physical bank matters for shared CPU addresses, especially the distinct handlers for types $4E and $6E. Exact actor identities, tile assignments, individual trailer fields and natural reachability of all states remain open. Sound, scene and gameplay routines reuse RAM, so local aliases depend on the caller.

[R2](../analysis/redirect/r2/handoff.md) found fragments matching other pages after speech records 2 and 4, the logo packets and the stage 2 controls. The [page 6 match](source/game.asm#L11855) cuts through instructions at both ends. The copies give no evidence of an additional routine or clip. [DMC ranges](source/game.asm#L19658) describe the six observed register quartets. Whether every preset is played and what uses the bytes between or beyond the calculated ranges remain open.
