# Round 2 commentary on pass-002

All 2,213 physical intervals reviewed. The 2,336 unit records cover 618 named code units and 207 data or text structures split at provenance boundaries. No classified ranges deferred. All 445 prior unit names remain represented. The [previous commentary](../analysis/round-2/commentary/progress.md) is preserved in full. Both baseline files match current map and state at SHA256 2b1edf016e7a6582aa343115bf29654f9becf85a14bc880b3c422dc0712a41c8.

Reconciled prior physical instruction boundaries and entry points with 10,574 additional instructions and their callers. Updated old gap notes and separated FindOrdinarySlot, FindGeneralSlot and ScanFreeSlot by their X entry contracts. Added actor scripts and movement tables, title, grab and interaction paths, stage and audio directories, shifted copies, mapper restores and fixed helpers. See [source](source/game.asm), [operands](source/roles.inc), [review](review.json) and [uncertainties](uncertainties.md).

Annotated builds and final [verification](verification.json) matched all 262,160 bytes at SHA256 df71e36f3910de9678c93453486310dd87b8df83eea76250c5a376e7528ba0b3. Refreshed [reading copy](reading-after.asm). R2-return remains open. Editorial acceptance pending. No toolkit issues found.

## Final acceptance

[Editorial review](editorial-audit.md) complete. Corrected the wrapped-stage branch. [Audit](audit.json) and [fresh verification](verification.json) passed, reading copy refreshed. R2-return remains structurally unresolved after rejection review.
