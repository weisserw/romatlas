# Round 2 commentary · pass-002

Current-source readability complete. [Review](review.json) covers all 353 entries and 1,768 units. No deferred ranges. Six bytes remain structurally unknown, with all four boundaries explained [in source and here](uncertainties.md). Editorial audit pending. No new execution or mapping changes.

Both frozen inputs changed from 51346c30… to 85528070…. The [prior tree](../analysis/round-1/commentary/progress.md) is intact. Compared both generated listings and matched 325 classified entries by physical interval, kind, identity, evidence and views. Retained their reviews and remapped source locations. Replaced the 18 former gap records using current boundaries, covering 27 new code bytes, eight data bytes and the residual six. The local transfer and refinement scripts document this specific transition. Preserve source directly on later passes.

Checks across the listing covered physical continuity, unit locations and labels, address operands, longer logic spans, data boundaries and review status. Repaired task-field operands, slope handling, camera and sprite math, actor and scene branches. Representative paths in game.asm include the following.

* [Service grid](source/game.asm#L2694) separates null jumps, empty calls, FF pairs and the disputed tail. No routine inferred at RAM zero.
* [Auxiliary frames](source/game.asm#L7729) combine shifted mode, clock bit three and horizontal sign. [Downward camera motion](source/game.asm#L30605) saves fractional carry across the 240-pixel row correction and reuses it to request a new tile strip.
* [Square clear](source/game.asm#L32160) advances four rows with a fixed high byte and clears the readback before an independent return.
* [Overlap](source/game.asm#L34439) tests biased unsigned distance, switches vertical bounds by record page and returns carry. The [contact caller](source/game.asm#L34519) switches to the player response and restores the actor page. The independent carry and zero exits are bypassed by ordinary branches.

[Verification](verification.json) byte-identical, source SHA-256 70f872793f18f8eb68f16bd79b86e8ff91e84ffab038632978c198c965d1218d. Refreshed and checked the [reading copy](reading-after.asm). 20 GB free, 5.9 MB current commentary, no scratch. No new toolkit issue. [Existing issues](../analysis/toolkit-issues.md) remain nonblocking.
