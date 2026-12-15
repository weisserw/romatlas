# Final editorial review of pass-002

Accepted the [current listing](source/game.asm) for local reading and porting. The [prior review](progress.md) and [round 2 boundary comparison](../analysis/redirect/r02-boundaries/result.md) support retaining the five [unresolved boundaries](uncertainties.md). In particular, the matching direction selectors predict the [spare slot](source/game.asm#L12078) without establishing an entry. That argument does not transfer to the other five bytes. No classification or execution claims changed.

## Findings and corrections

- [Scene decoding](source/game.asm#L15431) compares the room offset with PipeRoom. CityCount has the same value but belongs to the completion loop. [Scene advance](source/game.asm#L3521) enters the castle from the intro, cycles city streets and stores the scene offset on the remaining path. [City dispatch](source/game.asm#L12271) carries the control mode into a shared comparison on three early exits.
- Traced selection through [tool dispatch](source/game.asm#L1490), [cycling](source/game.asm#L2498) and [screen setup](source/game.asm#L6200). The increment is a table stride, independent of the portrait ID. Named the street entry reasons at their writers and readers. Separated the speaker index mask from the token mask.
- Matched controller bits, held masks, password bounds, route directions and facing operands to their consumers. Corrected branch names for the final logo, new game, portrait and next answer. Verified that all 1,078 conditional branches resolve to labels. No address-only labels or raw numeric memory operands remained.
- Checked [item records](source/game.asm#L4500), [city totals](source/game.asm#L17015) and [encounter targets](source/game.asm#L17021) against the prior findings. Kept the open text and handler questions. The [inventory](review.json) covers contiguous physical offsets through the last CHR block. All 585 unit locations match their labels and all 86 non-code directives match their offsets and lengths, including unknowns.

The [audit](audit.json) records the fresh rebuild. The [reading copy](reading-after.asm) is local. Editorial acceptance leaves structural classification incomplete.
