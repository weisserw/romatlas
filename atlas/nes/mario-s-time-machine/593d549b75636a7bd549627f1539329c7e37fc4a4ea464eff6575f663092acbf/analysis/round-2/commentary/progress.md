# Commentary progress

## Round 2

[Pass-002](../maps/pass-002.json), map and state SHA-256 6ab00596f8221da47d1142e91dda5fa94fcf02f3a7dfe7c5436c9b09e1f27030. The full [round 1 commentary](../analysis/round-1/commentary/) is preserved. The generated assembly changed only at physical $2704–$2B19. The carry script compared all other spans, kinds and evidence, remapped source locations and adjusted each code unit’s CPU address from its region base to its actual start. Each effective bank and in-bank offset matches storage.

The [inventory](review.json) covers all 143 intervals and 731 units, including 642 code units across 32,099 bytes. The [source check](../analysis/c2/check.py) matched every interval header and unit location, counted 14,165 instructions and found no raw direct operands. No current-source ranges deferred. The five unresolved intervals have boundary notes. Final editorial acceptance remains pending.

The [assembly](source/game.asm) separates fourteen scene records, a spare word, thirteen records and the action vectors. The final platform pointer belongs to selector $26. Updated the museum gate, quiz, arena script, newspaper, victory animation and credits using [edited-state routes](../analysis/scenarios.json). The arena name retains a map alias. See [uncertainties](uncertainties.md).

[Verification](verification.json) matched all 262,160 bytes, ROM SHA-256 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf, assembly SHA-256 4ebdb4b0a01b0f8770ecb2a659ea57c705f177c1290e9da86dfa09b7294fc1f7. [Reading copy](reading-after.asm) refreshed.

## Final acceptance

The [editorial review](editorial-audit.md) and [audit](audit.json) passed on pass-002. All 143 intervals and 731 units reviewed. The annotated rebuild matched the ROM and refreshed the reading copy. Seven unknown bytes remain.
