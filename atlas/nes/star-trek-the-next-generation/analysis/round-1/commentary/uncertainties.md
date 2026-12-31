# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

Round 1 redirect correction for physical $1D278. CPU $D22D appends a six-byte "PAUSED" tile string at $214D with a three-byte queue header. $D159 clears the same cells. $D267 returns after publishing the queue tail. This is display data, with no apparent RAM execution contract. Compare the extra $60 here and after $C379's indirect jump with other unconditional branch and return boundaries as possible empty routine tails. Look for repeated code emission patterns across distinct pages as well as direct incoming references. The other original questions remain in analysis/progress.md.

Page four $AF61 passes X=$68, Y=$BD to InstallObjectTable. The address equals physical $13D78 exactly. Other screens pass their first code address rather than a real directory, e.g. page zero $8E89 selects $8F1D, $B29A selects $BD98 and page six $BC05 selects $BE18. Check the grid's object selectors and whether TickObjects is reachable in this setup. A dummy table label alone need not say whether the single byte is a return stub. Compare the boundary with the unused idle RTS entry at $B0E5. The grid renderer reads the terminal FF and looks ahead two records, so inspect final lookahead bounds from ScanGates, independently of the target reference.

## Follow-up from source review

All twenty grids end with two FF 00 80 80 dummy gates and a final FF 00 depth. At termination the three depth reads fit. ProjectGates still reads all three coordinate pairs, so the third pair can include the next header and its first depth byte, or $BD68 and $BD69 on the last layout. These values have no supported role as a final coordinate pair because the negative relative sentinel depth suppresses drawing. Compare the same lookahead in the first nineteen layouts before claiming the extra byte. See [scan](source/game.asm#L8977), [projection](source/game.asm#L9390) and [grid end](source/game.asm#L9836).

The page-one transfer animation installs a pointer to $BFAF at the start of [uniform fill](source/game.asm#L6971). The setup entry [InstallObjectTable](source/game.asm#L18043) clears selectors. No direct call of TickObjects was found across the classified code. This weakens an inference that any installed base must be a live word directory. No disassembly change was made.

The source gives mechanical names to scratch overlays, alternate paths and records. The exact use of isolated stream header fields, several unused sound definitions, some graphics spans with multiple subformats, and isolated standalone hooks is uncertain. Screen, mission and effect meanings follow static consumers and the local gameplay record. Natural execution of every branch, selector, password or outcome has not been established.

## Final boundary review

[Redirect review](../analysis/redirect/r1-boundaries/review.md) resolves the earlier grid question. The [artificial trace](../analysis/redirect/r1-boundaries/sentinel) contains alternating reads of physical $13D78 and $13D79 with effective banks [8,9,14,15]. [ProjectGates](source/game.asm#L9390) still fetches the third pair after the two dummy gates, even when its scale is zero. The second byte belongs to the next routine. Earlier grids can read into their successors the same way. The four grid templates have zero selectors and the grid tick never calls the dispatcher. This confirms an incidental read and a saved pointer, leaving the structural role of $13D78 ambiguous.

The remaining three bytes also lack a discriminating entry or format. The counted crew lists already have a null-pointer path, the screen vectors have no default branch and both pause modes enter the same packet writer. Details and counterexamples are in the linked review. No structural changes were made.
