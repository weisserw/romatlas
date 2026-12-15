# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 — pass 001b current-source review complete

The frozen map and state match SHA-256 bf8b8563bf7525df030d336ab3a52a89a01155792cac63482cb55a1826e3a8cc. Reviewed the full [source](source/game.asm) across PRG pairs zero through seven, cartridge header and thirty-two CHR pages. [Inventory](review.json) covers all 1,213 entries. The 567 distinct named units span 262,153 classified bytes. Units crossing provenance boundaries are referenced by each overlapping entry. All unit source locations were checked against their labels. Seven unclassified bytes have individual boundary notes. No deferred readability ranges. Final editorial audit remains pending.

All 13,069 instructions were considered with their physical context. The listing names 1,869 code locations, including all direct control targets except the documented stub overlap, which uses a destination constant. It distinguishes the two audio states, final flight aliases, actor and projectile planes, map change buffers, tile attributes, controller bits and mapper registers. The sound and envelope directories and interrupt vectors now use symbolic words. Other mixed data retain their local binary references with explanations. The assembly and review record are the maintained deliverables. The local [editor inputs](../analysis/editor/) record the first-pass work against this exact baseline only and must not be replayed over a subsequent round.

[Verification](verification.json) rebuilt the original SHA-256 9db15452c34c20267dc1b74e5c37fa22868922f92dc7886e28da278ec373bf8e byte-identically. Annotated game.asm SHA-256 94fc6cfe8e862eeddda63eccfefe36a203a82d41faafc8d3d3049c069195aff5. [Reading copy](reading-after.asm) refreshed. See [redirect questions and unresolved interpretations](uncertainties.md). No new emulator runs or structural edits. [Toolkit report](../analysis/toolkit-issues.md) retains NES-01, a confirmed input protocol issue with a workaround and no blocker.
