# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 · current-source review complete

The [assembly](source/game.asm), [reading copy](reading-after.asm) and [review](review.json) cover 583 physical regions. All 437 code regions, 113 data, 16 CHR images, 15 padding regions and one text region received review. The sole unknown has an explanatory note only. The 1,017 unit entries include continuations split at the frozen region boundaries. Editorial audit remains pending.

- Reviewed 9,148 instructions across physical PRG 3 and 12–15. All branch, call, jump and memory operands use symbols. The listing separates bank-dependent aliases, local scratch, selection and voice fields, controller masks, video jobs and service IDs. Immediate literals still express counts, positions, individual message and object IDs and arithmetic. The two service banks that both expose CPU $B000 have distinct labels.
- Documented scene and mask indexing, UI and hit rectangles, selection and script dispatch, condition flags, torch life, riddles and the terminal sequence. [File validation](source/game.asm#L7464) distinguishes the four-byte signature and replica checksums from the recovery page. [Message symbols](source/game.asm#L6224) and [sound tokens](source/game.asm#L13502) use separate stream cursors. Small tables and dispatch words appear directly. Larger local assets retain their physical includes with format and consumer notes.
- The [original evidence](../analysis/investigation.md) and compact [control listing](../analysis/comment/code) support the physical lookup. The [manual notes](../analysis/comment/names) and [edits](../analysis/comment/build.py) document this pass only. Do not replay the builder over future source edits. New classification should carry by physical interval and dependencies.
- [Verification](verification.json) passed after the first edit batch and after the final symbol and prose checks. Final source SHA-256 `7ddc6bd20220b360010718e22f67538addc4e39ec09fd25b328acfbad9d362d4`. The refreshed reading copy SHA-256 is `f918fd2c3ef31f2d25c89927a05173a3d16e799d9225ad2c77ad684f463c7bb7`. No classified ranges deferred. No new emulator scenarios or map changes.
- [Uncertainties and redirect](uncertainties.md) cover file $1806C, isolated tails and limits on inferred meanings. No toolkit issues found. See the [report](../analysis/toolkit-issues.md).

## Final editorial acceptance · pass-001

[Editorial review](editorial-audit.md) incorporated the redirect result in the boundary note at line 1681 and the corresponding inventory summary. [Audit](audit.json) passed for 583 regions and 1,017 units. [Verification](verification.json) confirms byte identity for source SHA-256 1164d0a8faa56698e923340c62ec47b323509ba650e2cc75db947ae5cbf05c04. The refreshed [reading copy](reading-after.asm) has SHA-256 7619bf9684f34bcbead7986b09c808a625f758e659da2cebd33816f740967293. File $1806C remains unknown.
