# Commentary uncertainties · pass 002

All offsets include the header. A CPU name in the lower window applies only with the named 16 KiB PRG pair selected. The review records identify its effective 8 KiB banks and the fixed pair. Fixed code has no single persistent lower mapping across all callers.

## Open structural questions

[Prior checks](../analysis/redirect/r1-control/review.md) examined dispatch selectors, stacked continuations, reference coincidences and nearby layouts. [Pass 002](../analysis/pass2/results.txt) supports RecoveryPhaseReturn and JumpToAudioToken as static code. Neither has a known incoming edge.

* Pair 0, file $012D2–3, CPU $92C2, source 1868. D0 00 follows the patrol return. Both outcomes would enter StopForFall, and the known branch to that state skips these bytes. An independently supported parity or timing path, or a record spanning these bytes, would help distinguish code from data.
* Pair 0, file $025F5, CPU $A5E5, source 4553. The patrol initializer jumps to NextActorState. Other initializers can omit the extra return.
* Pair 1, file $05D50, CPU $9D40, source 9112. Both paths around the second ownership check bypass this byte. Three supply checks omit it.
* Fixed file $1D580, CPU $D570, source 17107. SplitDecimal already returns and the equipment dispatcher starts one byte later.
* Fixed file $1E3EF, CPU $E3DF, source 18977. SendSound returns to the pause caller. Other sound tails vary in whether a return follows.

For redirect, compare the four isolated 60 bytes with the recovery tail using the original pre-closure set of short gaps. Check how known return edges and data consumers affected membership. Include $D13F followed by $60 in OAM data as a counterexample to inference from adjacency alone. A retained return and an isolated scalar remain possible at each site.

## Semantic limits

Actor names describe motion, slot ownership and observed effects. Most types have no independent character identification. Supply numbering is by counter order. Several overlapping zero-page and object fields carry different roles in room, player, audio and menu code. Mode-specific aliases preserve those identities where the role is clear. The names do not establish that every statically supported dispatch choice occurs in natural play.

Pattern lists specify source pair, transfer order and decoded length. Shared streams take their names from the first referring list. Exact pictorial content, map and audio subdivisions, all theme names, and the purpose of the three bytes between room exit paths remain open. Generic data notes use the reference and boundary checks in analysis/pass1/annotate.py and gapcheck.py. No new structural role was assigned by commentary.
