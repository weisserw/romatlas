# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 • current-source review complete

Reviewed [pass-001](../maps/pass-001.json) across the header, PRG 0–15 and CHR 0–127. [Inventory](review.json) retains all 1,416 scaffold records, with 2,040 reviewed units including routine fragments split at evidence boundaries. No pending current-source ranges. The final editorial audit remains pending.

All 19,648 instructions have been through the symbol and control-flow pass. The [source](source/game.asm) includes named dispatch words, bank-aware calls, 20-slot actor fields, mode-specific scratch aliases, controller masks, packet writers, IRQ chains and data notes. See [audio](source/game.asm#L1352), [password](source/game.asm#L24752), [inline return handling](source/game.asm#L25400), [fixed-point integration](source/game.asm#L25572), [sprite expansion](source/game.asm#L27328) and [NMI](source/game.asm#L30992). Mechanical labels and commentary were aided by local scripts and checked against the static listing and saved investigation. The first-pass scripts in analysis are historical aids and assume the original pending scaffold. Do not reapply them over reviewed source.

The [fresh verification](../analysis/round1-commentary-verification.json) matched all 262,160 bytes. [Reading copy](reading-after.asm) refreshed. The frozen baseline and input remain unchanged. No incoming lead IDs and no classification proposals. [Question C1](uncertainties.md) is for redirect. The remaining structural gap is $16E4B–16E4D and remains raw. No new execution scenario or reachability claim. [Toolkit report](../analysis/toolkit-issues.md) records no toolkit issues found.
