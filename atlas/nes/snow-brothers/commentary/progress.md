# Pass-002 commentary handoff

Readability is complete over [0,262160), including the header, sixteen PRG banks and sixteen CHR banks. All 751 [regions](review.json) and 1,497 fragments of 1,189 units are reviewed. No deferred ranges or known naming gaps. Final editorial acceptance passed.

Preserved the [entire prior commentary](../analysis/round-1/commentary/) before preparing the verified pass-002 baseline. The baseline, current map, checkpoint and internal state match SHA256 5eedd21f0a32d928a441c1254f3bd88417129255234b66c451b416ea99b877b1. The 749 prior records, execution views, layout and image are unchanged. The generated listing adds only two Manual Data markers. Kept the prior reviewed source and inventory by physical range with revised boundary notes for IDs 750 and 751. Two new unit descriptions identify the single bytes by their neighbors using the placement labels ByteBeforeEntryFlags and ByteBeforePartnerPush. Both roles remain [unresolved](uncertainties.md) under the classification exception.

[Consistency checks](../analysis/r2/check-commentary.py) matched region and unit locations, instruction lengths, symbolic address operands and binary includes across the full source. The 15,314 instructions and 2,137 prior labels retain the prior review, including JumpByKind and the flag rows, CheckSideContact and the signed partner spacing consumed by PushPartnerRight. Source changes are confined to lines 9651–9654 and 20343–20346. No prior names, program behavior or execution claims changed.

Fresh [verification](verification.json) rebuilt the identical ROM with SHA256 3f10699d1d0b39451c80dfd0fd78ceb1205e767ae53197b159b59206839f07f9. The [reading copy](reading-after.asm) matches [game.asm](source/game.asm) inside its wrapper. All commentary JSON parsed. Free space 20 GiB, scratch 464 KiB. No [toolkit issues](../analysis/toolkit-issues.md) found.

## Final acceptance

[Targeted editorial review](editorial-audit.md) confirmed the two placement labels, adjacent control flow and table boundaries. [Strict audit](audit.json) passed for 751 regions and 1,497 fragments. The fresh rebuild matched the original byte for byte. The refreshed reading copy contains the verified source with SHA256 cc6630c02e9e541735ea462429245b0909134e3fb08c79e4faf262a028b322dc. All commentary JSON parsed. No further edits or new leads. Both Manual Data bytes remain of unknown meaning.
