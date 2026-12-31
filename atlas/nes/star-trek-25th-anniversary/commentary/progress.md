# Round 3 commentary handoff

Pass-003 map, state and frozen comparison files agree at 92c54e23. Preserved the [entire previous tree](../analysis/round-2/commentary/) before preparing the new source. Compared both generated assemblies. Removing only the eight added Manual Data comment blocks leaves byte-for-byte identical text, including every CPU window, instruction and physical include. Layout and image match too. Reused the [prior full review](../analysis/round-2/commentary/progress.md) across identical boundaries and dependencies. Kept the new scaffold and individually reviewed the eight changed records with their adjacent exits and entries. See [uncertainties](uncertainties.md).

The [inventory](review.json) covers all 524,304 bytes across 1,796 regions and 2,305 units. It contains 70,283 code bytes, 454,013 evidence-backed non-code bytes and eight user-authorized fallback bytes. Verified all review statuses, summaries, locations and the physical partition. No deferred readability ranges. Final editorial acceptance pending.

## Reading checks

Compared operands across both listings after resolving symbols to their values. Reviewed long spans including the unrolled sprite reversal, paired angular interpolations, transport columns, specialist controls and starfield transfers. Reused the prior explanations where sound. Checked all uses of the picture dimension aliases and traced them to the relevant consumers. The following locations are in [game.asm](source/game.asm) and the [expanded copy](reading-after.asm).

| Source | Reading | Interpretation |
|---|---|---|
| 16686–16795 | 17848–17957 | The chart reads width then height. Separate column and row counters advance even across clipped tiles. Only on-page tiles advance the sprite slot. |
| 23568–23657, 27634–27683 | 24730–24819, 28796–28845 | The contact trio samples each substitution separately. The portrait path animates a selected member. Both supply pixel offsets, including signed X displacement −80. |
| 25418–25670 | 26580–26832 | The transport beams use absolute origins and a separate renderer. Alternating parity across 21 source tiles emits ten or eleven sprites into each twelve-slot allocation. The reflected beams reverse column order and set the flip bit. |
| 33394–33598 | 34556–34760 | Nine header bytes describe tile and attribute rectangles. Whole-row batches stay below 96 bytes and the destination steps by 32 per row. The second pass applies the palette at its own coordinates. |
| 34725–35029 | 35887–36191 | The general grid uses picture dimensions, packed palette pairs, mirror and height flags and piece offsets. The camera test accepts distance 256 and writes X zero. Hidden pieces consume slots too. |

Checked equivalent grid inputs in defeat sequences, combat shots, aiming, sights, keyboard and shield diagrams. Distinguished local inset origins, panel tile coordinates and chart counters from general grid offsets. The first build exposed an incorrect counter substitution in the chart. Restored its distinct addresses and checked every normalized operand before the successful rebuild.

[Final verification](verification.json) matched the original SHA-256 62b471c69c2f18e5a20b5cbf51a77126c96986316781a790cff376ebf463a03c. Source digests begin b2f717ba and 3d47791a. Refreshed and checked the reading copy. No new toolkit issues, research or reachability claims.

## Final acceptance

The [editorial review](editorial-audit.md) and [strict audit](audit.json) passed for 1,796 regions and 2,305 units. The audit refreshed the expanded reading copy and verified the commented source byte for byte. No pending work.
