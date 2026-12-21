# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed on pass-001

The preparation entry above is historical. Reviewed all physical bytes [0,131088), including the iNES header and PRG banks 0 through 15. The [inventory](review.json) preserves all 946 scaffold records and their original evidence. The 801 code regions total 44,469 bytes and the remaining 145 regions total 86,619. There are 966 named units recorded in 1,405 pieces at scaffold boundaries. No unknown bytes, unreviewed ranges or known outstanding readability batches. Final editorial acceptance remains pending.

The [source](source/game.asm) resolves banked entries and uses named runtime storage, register constants, table fields and local scratch aliases. [Direction selection](source/game.asm#L2743) names the quadrant paths. [Sound update](source/game.asm#L13629) separates dirty registers from pending notes. [Standings](source/game.asm#L19273) explains the ordering and [video transfer](source/game.asm#L27661) explains how the interrupt receives commands. All 21,317 instruction starts were processed. Reviewed compact instruction flows, control targets, indexed tables, handler lists, bank gateways and RAM use. The local working notes and scripts under analysis/c1 are historical and derive from the initial frozen source. Do not rerun them over the maintained listing.

Verified the edited assembly after the first full application and after alias and branch revisions. Corrected an initial linker range error by placing data symbols in their CPU views. Final [verification](verification.json) is byte-identical with ROM SHA-256 5af9190d1e8374cede33a8215cc3fb2e1eabf32c3df82906f4b10f1b91e4fadf. Refreshed [reading copy](reading-after.asm). No map or state changes, no lead IDs consumed or produced. See [remaining uncertainties](uncertainties.md).

## Final editorial acceptance on pass-001

Completed the [editorial review](editorial-audit.md) across the full inventory using prior review credit. Revised transfer aliases and field descriptions, adjacent table operands, credit directories and counted sound loops. No deferred ranges. The [final audit](audit.json) passed for 946 regions and 1,405 unit pieces, including a fresh byte-identical build against the original 131,088-byte image and a refreshed [reading copy](reading-after.asm). No map changes. [Remaining uncertainties](uncertainties.md) concern interpretation and reachability.
