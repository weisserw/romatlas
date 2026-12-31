# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 · pass-001

The conditional reset stubs describe the high CPU window. Their presence in a bank does not show that it ran there. The detached cartridge-RAM routines in PRG pairs zero and five share record shapes and plausible flags. Their old external calls sometimes resolve into present data, and names describe the surrounding operations without claiming those destinations are executable today. Background style, damage scaling, movement states and shot names describe the observed or inferred consumer roles. Actor identities, all trigger conditions, and the original organization of mixed table banks remain uncertain.

The structural questions remain [D1-remnant, D1-OAM, D1-tail and D1-return](../analysis/investigation.md). The five half-open physical intervals below retain unknown classification. No new ready leads.

* D1-remnant covers [$6EEA,$7CE7) and [$1F71D,$1FCE7). Compare the fragments using register offsets and word targets. The current sound engine uses nine 16-byte voices beginning at $0110. Test whether the candidate $0600 engine has a coherent shifted sequence and dispatch contract. Check the cut edges separately.
* D1-OAM covers [$10A24,$10DB0). Compare the local save and restore paths, index increments and Y, tile, attribute and X stores against DrawSpriteGrid, allowing for a different layout. Do not extrapolate continuity across the clipped prefix.
* D1-tail covers [$1664D,$16650). The live decoder consumes a stacked return. Check whether a detached equivalent could read the next byte by that convention. The fixed alias $EFC3 would fall inside a different routine in this revision.
* D1-return covers [$18C51,$18C52). Check independent incoming targets. The preceding jump goes to JumpWhenClose and the following ChooseGroundAction path has its own exit. Byte value alone is insufficient.

Source review also distinguishes the final neighbor lookup outside the 24-record array, the nonstandard vertical aiming scratch and the 63-byte attribute mirror. Their intent is uncertain. No changes to execution or structural boundaries follow from those observations.
