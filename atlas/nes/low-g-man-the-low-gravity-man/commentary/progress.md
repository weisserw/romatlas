# Commentary progress

## Round 2 · pass-002

Current-source readability complete. [Previous commentary](../analysis/round-1/commentary/) preserved in full before preparing the changed map and state. [Carry checks](../analysis/r2/carry.py) matched 1,343 unchanged scaffold entries by physical range, identity, type and evidence including CPU views. The baseline assembly diff had exactly six one-byte changes. All six were reviewed with the adjoining entry points, transfer paths and directory consumers. No pending ranges.

The [inventory](review.json) covers the header and every PRG and CHR bank. All 1,349 entries and 2,098 fragments of 1,547 named units have summaries, labels and checked source locations. Reviewed all explicit numeric memory operands and the remaining shared jump-table explanations. Added entry descriptions for banks 6–9 and 13. Replaced scratch-based branch names in player projection, range checks, panel transfers, pose selection and card printing. [Static returns](uncertainties.md) now use RTS, with flow limits explained at each site. Split the [card directory](source/game.asm#L28951) into difficulty offsets, password addresses, scene pointers and lengths. Checked all 16 key pointers and all 20 title spans. Caption and prompt reads use the same labels as the resources.

[Fresh verification](verification.json) rebuilt the exact original SHA-256 e22f7a2adda4e63ebb9f9d7f2f66c40322c1ded0c3246dd5a2eeefd2dfeb9ac1 with the configured release. Confirmed the [reading copy](reading-after.asm) contains the complete updated assembly. Final editorial audit remains pending.

## Round 2 · final acceptance

[Editorial review](editorial-audit.md) complete on pass-002. Corrected the parallel hit tables and consumers, six title transfers and stale labels and aliases across PRG banks. All 1,349 regions and 2,103 fragments of 1,552 units reviewed. [Full audit](audit.json) passed with a byte-identical rebuild and a [reading copy](reading-after.asm) checked against the audited source. [Open meanings](uncertainties.md) have local explanations. No deferred source ranges.
