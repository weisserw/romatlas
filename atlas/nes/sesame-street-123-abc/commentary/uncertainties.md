# Pass 003 open questions

Physical offsets include the header and both endpoints. See the [prior comparisons](../analysis/redirect/r1-contracts/handoff.md) and [evidence policy](../evidence-policy.md). The following three intervals are [Manual Data by user authorization](../analysis/pass3/handoff.md). Their meaning and even code versus data remain unresolved after the [second review](../analysis/redirect/r2-islands/handoff.md). Current [source](source/game.asm) lines are given below. No new selector or layout evidence emerged.

* **$07C2A–$07C2D**, [0,1,2,3], line 15762. NumSpawnAnywhere skips a possible flag test. Both branch outcomes lead to the randomizer, which replaces the result. An alternate entry with a timing constraint or an independent literal layout would help distinguish code from data.
* **$0B210**, [4,5,6,7], line 20842. A possible return follows two wheel wrappers. The similar drawing pair has its own guard. Look for a separate guard or callback selecting this byte if new evidence appears.
* **$0E0BD**, [4,5,6,7], line 25715. The preview upload takes three colors. It leaves room for a spacer or an independent return. Check any newly identified color records for a fourth stored byte or a callback that selects this location.

The seven retry jumps require their respective upper pairs to remain visible. Ordinary reset selects the fixed TitleBoot jump. No fetch of the conditional copies is asserted. AbcAbortNeighborSearch matches probe stack depth and sign-tested failure, but the trigger remains unknown and one edge lookup uses the result unchecked. The FF before tag $83 may serve as alignment. Its exact role remains open.

The [previous review](../analysis/round-1/commentary/uncertainties.md#limits-on-interpretation) still applies to scratch aliases, unvisited tile use, mixed records, object identities and artificial setup. No new runtime or structural claims.
