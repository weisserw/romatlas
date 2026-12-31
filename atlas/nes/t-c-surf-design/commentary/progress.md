# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round one, first batch. Edited header through physical $28A9 inclusive (CPU through $A899) using local stage notes under analysis/editor and in-place range edits. Scheduler stack, course, player, skate, actor physics and drawing covered. Verify returned byte_identical true, game.asm SHA256 624eb9f49597496294bc34905c6c5aa788c21b18f19805292deb6afc240184ce. Resume at physical $28AA..$1000F inclusive. Reconcile forward operands and meaningful immediate values across the entire source after later batches. Reading checks pending.

Second batch through physical $6794 inclusive, covering skate and surf obstacle tasks, surf controls, trail, timer, contact tests, pause and animation groups. Duplicate branch names separated by sport. Rebuild byte-identical, assembly hash 6c282ef0fc227bee81d1df1f03446e78b8b8f05a1b50dd706aca4a615c36a60d. Remaining physical $6795..$1000F plus whole-source reconciliation and reading review.

## Round one ready for coordinator review

All physical ranges $0000..$1000F covered. The [review inventory](review.json) contains 110 reviewed regions and 327 units. All 9,178 instructions remain in [game.asm](source/game.asm), with 1,071 labels and [fields and constants](source/fields.inc). Direct code, hardware, data and RAM operands now resolve symbolically. Key indirect target arrays use named words, including biased continuations. Numbers retained in immediates include geometry, animation choices, thresholds and counts. All art and raw binary ranges remain local. No pending commentary ranges.

Reading checks in [reading-after.asm](reading-after.asm) traced these examples back to source.

- [QueueStrip](source/game.asm#L2103), [DecodeAttributes](source/game.asm#L2320) and [pack quadrants](source/game.asm#L2446) explain how neighboring metatiles form pairs, how byte four contributes palette bits and terrain, and how six cache rows support [contact queries](source/game.asm#L7800). Reading lines 2728, 2945, 3071 and 8425.
- [Upper lane](source/game.asm#L3849) distinguishes ceiling, frontal crash, underfoot dispatch and boost priority. [Down turn](source/game.asm#L8594) selects delays and a rate group, loads two transition poses and reestablishes state three for acceleration. [Rate calculation](source/game.asm#L9754) includes the comparison carry. Reading lines 4474, 9219 and 10379.
- [Audio dispatch](source/game.asm#L10426) stacks biased handler addresses. [Repeat](source/game.asm#L10570) and [end pattern](source/game.asm#L10618) show saved cursors and return priority. Reading lines 11051, 11195 and 11243.
- The CHR table at [source line 11586](source/game.asm#L11586), reading line 12211, maps selectors 0/1/2/3 to physical CHR 1/2/3/0. Inspection corrected the first draft's bank roles, score record names, scratch aliases, cue arithmetic and gaps in the upper-lane, surf, wave and attribute paths. All review locations checked against their final source labels.

Final verify returned byte_identical true for ROM SHA256 7aab110bf765a5b8bc08fc92fc9baeacde556ad9057a8fab426db8947e7c1770. [Verification](verification.json) covers game.asm SHA256 43b9323efd39794999e9c0b9a8f9ebbec8bb5bc7a24f86297d55910b725d4726. Read refreshed the [reading copy](reading-after.asm) SHA256 025c11e1e2e4600557fb84631c092e04670d8b4914c8b46d797a35e4c280bc60. The frozen files match current map and state. Editorial audit remains pending by design. [Limits](uncertainties.md). No new structural proposals or runtime claims.

## Final acceptance · round one

[Editorial review](editorial-audit.md) incorporated [redirect findings](../analysis/redirect/r1-fixed-prg/handoff.md) in the source, reviewed summaries and [uncertainties](uncertainties.md), preserving assembly line locations. The [final audit](audit.json) returned ok, editorial_audit and byte_identical true, covering 110 regions and 327 units. Final game.asm SHA256 92597a45473d2025acb3f9a1865d6fec2c061d3f7f177c6dbf16158d3afbd3e8. Refreshed reading copy SHA256 a26de72fa8fce7a8478c48fe5eb6f5697581823b3bca197aea83e6834ec0f8dc. Confirmed updated comments at reading lines 748, 7585, 10884, 11102 and 13051. No outstanding editorial ranges or structural changes.
