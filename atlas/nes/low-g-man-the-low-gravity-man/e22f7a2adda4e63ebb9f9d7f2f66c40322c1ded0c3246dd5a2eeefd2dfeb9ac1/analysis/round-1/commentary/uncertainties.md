# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1, pass-001

Physical file offsets include the header. These six bytes remain Unknown. Review of their boundaries is complete for commentary. The structural questions for redirect follow.

- $0C1D6, $15D2B, $17F3E, $1A581 and $1D800 are $60 following tail transfers. See [mode jump](source/game.asm#L1571), [low actor motion](source/game.asm#L16802), [high actor motion](source/game.asm#L21253), [pose advance](source/game.asm#L22234) and [two-frame loop](source/game.asm#L28075). Compare the displaced copies against the adjacent wide-probe and free-movement variants, then check whether the same terminal convention explains all five. Distinguish retained return opcodes from fill, without requiring actual execution to establish structure.
- $1DEE3 follows the last title. The [card renderer](source/game.asm#L28762) branches around the copy for a zero length. Compare all twenty little-endian start/length pairs in CardTextDirectory against the nonempty string spans, including the final endpoint. Consider whether repeated empty targets support a placeholder or an end marker independently of a read.

Profile numbers identify behavior rather than character identities. The secondary actor reserve is depleted separately and can refill from health. Its precise game interpretation remains open. Some zero-page names describe a local use only. The initial scene clear also touches eight addresses without a distinct observed role here. Map resources, soundtrack streams, sprite layouts and ending data retain unresolved interior boundaries. Pattern pages have a known planar format but no comprehensive artwork index. No execution or revision claim follows from these names.
