# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.
The pulse and triangle flag effects, decimal and fixed-point operations, two independent board windows and sprite layouts are described mechanically. The art represented by individual pose IDs, final script text, alternate menu entry routes and the original boundaries within generic data are less certain. A few loop bounds merit care when porting. The inclusive palette copies in RestoreScenePalette and LoadFinalColors include the following byte. ShiftPointLoop reaches a fifth X-like location. The three sprite writers pull an extra byte on cursor wrap. The source records the mechanics without assuming these edge paths are selected.

## Round 2 on pass-002

The [C1 questions](../analysis/round-1/commentary/uncertainties.md) about the empty conditional and the two sprite cursors now have static answers in CheckModeBeforeSpeed and SkipPartBeforeIndex. No entry established for either. The wrap edge reaches the X offset as a tag, and the alternate prefix reaches the next tag. Their natural use remains unclear. See [cursor tests](../analysis/d2/results).

Nine isolated $60 bytes remain unresolved at file offsets $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7 and $1A225. The [placement comparisons](../analysis/redirect/r1-dispatch/review.md) still apply. Neither new region points into these bytes. A selector, guard or independent layout convention could distinguish return stubs from separators. No new lead emerged.

## Round 3 on pass-003

The nine offsets above now have user-authorized Manual Data annotations of unknown meaning. [Placement review](../analysis/redirect/r2-placement/review.md) found seven extra bytes after dispatch arrays, one following the actor hold return and one before the win marker array. Neither a separator nor a spare RTS has independent support sufficient to decide. The review unit addresses describe possible CPU aliases in the neighboring bank contexts. No execution view was added.
