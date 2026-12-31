# Pass 003 limitations

The two generic Data annotations are Manual exceptions of unknown meaning, with no execution views. See the [boundary review](../analysis/redirect/r2-adjacency/handoff.md) and [classification decision](../analysis/disassembly-3.md). Physical offsets include the header.

* [File $6EEA](source/game.asm#L4043) follows the final wait at the end of the text stream. The byte maps to $AEDA in [2,3,14,15] or conditionally $EEDA in [*,*,2,3]. The displaced fragment lacks a predecessor establishing a return boundary. The differing register contract and spacing also permit a clipped operand.
* [File $18C51](source/game.asm#L10710) maps to $8C41 in [12,13,14,15]. The jump bypasses it. All nine comparable classified returns have independent incoming branches. A spare return and data both fit here.

No new structural lead. [Prior limitations](../analysis/round-2/commentary/uncertainties.md) still apply to displaced services, extra voices, clipped sprites and unidentified arrays. The vertical aim sign comes from separate scratch. Its intended effect remains unclear. The terrain unit bounds the possible table by the next code region, with the last valid ID unknown. Natural victory remains unverified.
