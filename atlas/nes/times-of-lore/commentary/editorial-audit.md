# Editorial review of pass-004

The [inventory](review.json) follows all 212 map regions in physical order, including the header. Each of the 1,267 named units fits within its parent. The [previous review](../analysis/round-3/commentary/editorial-audit.md) carries forward for unchanged material. Comparison of both reading copies showed changes only to comments. No address-derived suffixes appeared in the symbol check.

I followed these paths in the [current listing](reading-after.asm) to check that the comments explain the operations at the point of use.

- At 3034 the descriptor supplies the RAM page, inversion flag and mask index. The cursor skips three bits after each five-bit symbol. A negative next control ends the loop.
- At 13651 the upper coordinate bits select a page and column. Two four-by-four indices lead to the metatile, with the quadrant retained separately for stepping. Switch replacement occurs after the lookup.
- At 17132 the cleared output lets the decoder skip masked bytes. Only clear bits consume literals in a masked group. The zero header takes the raw copy path.
- At 16896 each palette half reads from index zero and sets its own upload bit. At 18630 the actor step preserves borrow and carry across both coordinate words before resolving the pattern. At 21371 profile checks distinguish upper flags from the low phase field. Phases six and seven share a reply.
- At 19172 replay slots zero, two and five still use the common default. No replay pair selects the adjacent alternate return.

The [two Manual regions](../analysis/manual-fallback.md) at lines 19752 and 20618 explain their boundaries and the unresolved RTS or literal interpretations. Neither changes the surrounding code or table extent. The [remaining uncertainties](uncertainties.md) are explicit. No source review remains pending.
