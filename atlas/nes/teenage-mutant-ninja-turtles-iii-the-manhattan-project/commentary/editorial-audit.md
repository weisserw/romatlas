# Editorial review · pass-003

The current map, analysis state and both frozen inputs have SHA-256 `483a4456c0c2e98cbb770f8c8be1034e131f847bf91fd558b0af409cfea85f9e`. Retained prior coverage for unchanged physical ranges and reviewed the new [frame evidence](../analysis/redirect/r02-frames/review.md) against the source, data bytes and both standard sprite readers.

## Frame directory correction

The earlier comparison filtered out addresses below $A64B when finding the first list. $A84B starts the first list **after** the pointer array. Under [30,16,17,31], frame $AE already points to $A001. The reader doubles the ID and saves its high bit in carry, giving 256 possible offsets. The word at offset zero overlaps the final attributes and X of frame $FF. Reading it as $F8C0 does not establish a frame-zero list. Frame $A6 similarly ends two bytes into the biased base of the class-one directory.

[Independent check](../analysis/notes2/frame-boundaries.py) and [results](../analysis/notes2/frame-boundaries.txt) cover 255 standard frame pointers at file $2065D through $2085A inclusive. They select 244 distinct counted lists. Sorting those addresses and advancing each by one plus four times the count gives no overlaps. The gap $A277 to $A28E exclusive remains outside those lists. The other gap holds the directory itself. These observations refine the internal schema of accepted data without changing structural boundaries.

- [Source lines 62074–62083](source/game.asm#L62074) explain the biased bases. [DrawPaletteFrame](source/game.asm#L73155) and [ChooseStandardHalf](source/game.asm#L73414) use the same named directory halves, including the path switching only the lower window.
- [Debug lookup](source/game.asm#L54787) documents the 29-entry match shifted by nine frames. Both $9A and $9B have standard sprite lists, but the debug selection can run into known instructions. Neither the shifted match nor nonblank tiles prove a final CHR entry at file $18778. The other ten isolated $60 bytes still lack distinct exit contracts. Updated their review summaries for the local branch and transfer evidence.
- [Signal records](source/game.asm#L60209) retain eight triples, the two-byte generic fragment and the separate queue advance. The repeated suffix identifies an operand match while its local purpose remains uncertain.

## Coverage and limits

Checked all 8,353 assembly labels and equates for embedded address patterns. Three-digit decimal fragments describe byte values or selectors. No address-derived names were found. Replaced literal frame directory operands in both readers, named the lower-window tag and added the directory unit. Rechecked all 5,419 source references, review unit containment, and the expanded reading copy. Mechanical descriptions, unconfirmed callers, local scratch names and generic payloads remain where no stronger reading is established. [Progress](progress.md) and [uncertainties](uncertainties.md) retain the wider review record. The source review covers 524,304 bytes, including eleven explained unknowns. Structural classification covers 524,293.

## Acceptance

The first inventory check overlapped the directory correction and reported an invalid line during the rewrite. Rechecked that line and all references against the finished file. The [stock audit](audit.json) then passed with 2,075 reviewed regions and 3,342 reviewed units. It rebuilt the ROM byte-identically and refreshed [reading-after.asm](reading-after.asm). Source SHA-256 `81d826c5388ab12b57ab6cabf55884f3ec6982828b3a1e7d3b60bc3e44c64562`.
