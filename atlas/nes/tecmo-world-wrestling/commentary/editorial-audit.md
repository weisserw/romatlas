# Pass-003 editorial review

The [reading copy](reading-after.asm) and [source](source/game.asm) retain the previously reviewed assembly. The comparison with [C2](../analysis/round-2/commentary/editorial-audit.md) isolates changes to five boundary notes and the two move selectors. The [review](review.json) agrees with all 957 map regions and preserves 1,378 units. The symbol check included address-like suffixes. No pending naming or explanation gaps were found.

## Checks against the reading copy

- The first and second move paths at lines 26161–26390 explain the group in X and the comparison whose flags are discarded. With ring bit zero set on the group-five path, the outcome advances and energy below 64 switches the group from six to seven. Button and side choose the grid. The fighter selects a word and the direction nibble indexes the scale before the banked byte read.
- ReverseHudTiles at 13796 shows why a base one byte before the array is safe. The loop writes three tiles with X descending to one, then restores scroll and control before enabling rendering.
- DrawIcon at 19339 explains counted triples, palette replacement and the two coordinate nibbles. PlaceIconRow restores the stream index after using Y for the vertical lookup. ReadPictureRow at 29364 distinguishes commands from rows, interprets the count minus one and uses winner tiles for $FF. CheckAttributeHalf switches attribute bytes when four sprites remain.
- CallNotes at 30602 advances over the destination word, adds the consumed length with carry and saves the return address on a descending per-voice stack. ReturnNotes at 30638 reads the bytes in reverse order and resets the stream offset.

The [five exceptions](uncertainties.md) at reading lines 8247, 12954, 13484, 26289 and 26387 have explicit alternatives and zero structural confidence. Their Manual status records the user's decision. Editorial acceptance establishes readability and leaves those roles unresolved.
