# Unresolved meanings · pass-002

The four $60 bytes are generic Data solely by explicit user exception, Manual confidence 0. Each could still be a spare byte or an empty return. No execution view was added. The [prior review](../analysis/redirect/r1-boundaries/review.md) and [round 1 notes](../analysis/round-1/commentary/uncertainties.md) preserve the checks and limitations.

* [$0195B](source/game.asm#L1518) follows all ten counted choices. None uses it as a callback and a null pointer already bypasses dispatch.
* [$13D78](source/game.asm#L9839) is a saved object base in banks [8,9,14,15]. The grid tick never dispatches it. The [artificial trace](../analysis/redirect/r1-boundaries/sentinel) shows projection reading across the layout end into the following routine at zero scale. Earlier grids overlap the next header similarly.
* [$1C38C](source/game.asm#L15551) has no independent vector slot or fallthrough from the indirect jump.
* [$1D278](source/game.asm#L18478) follows publication of the video queue tail and a return. The packet uses immediate glyphs.

Some stream fields, sound definitions, packed graphics subformats and standalone hooks still lack a precise game interpretation. Prior artificial progression does not establish natural coverage of every branch or outcome. No new discriminating check identified.
