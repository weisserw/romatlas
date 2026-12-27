# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

Round 1 interpretation in progress. Verified preparation from pass-001. Working notes and compact instruction view in ../analysis/comment1. Scene code, fixed-bank startup, map, contact and small object code through CPU $E39B interpreted. Pending code $9FB4–BFFF on page six and $E3DA–FFFF fixed, all data/unknown, symbol and inventory integration, rebuild and reading copy. Physical $1C4CA sits after the normal scene return and before HandleTransition. Check indirect entry conventions in redirect, as suggested in d1/results.md. No classification edits.

All 12,677 listed instruction starts and 65 regions outside code interpreted in the local working files. Source integration first rebuild byte-identical. Reviewing zero-page aliases, collecting inventory and preparing a final verification. All ranges still in this phase pending that check.

## Round 1 handoff

Current-source readability complete on pass-001. Reviewed the 523 physical scaffold entries, including all 458 code fragments, 64 classified non-code regions and the one unknown. The 779 range records cover 441 distinct named units after splitting at scaffold boundaries. Generic tails and the unknown have local explanations without invented labels. Editorial audit remains pending for final cleanup.

The listing now follows the page-five [script dispatch](source/game.asm#L370), page-six [actor pool](source/game.asm#L2799), fixed-bank [column expansion](source/game.asm#L9103), [terrain probes](source/game.asm#L9716), [interrupt](source/game.asm#L14230) and [sound effects](source/game.asm#L15455). Handler directories and hardware vectors reference symbolic words. Five alternate entries into operands are named explicitly. [Symbols](source/symbols.inc) distinguish indexed fields from absolute actor positions, bank-local tables and scratch lifetimes. The apparent clock fields were resolved through [TickGameClock](source/game.asm#L15072) and the destination field through helicopter takeoff.

Final verification and reading copy refreshed after integration and alias review. [Verification](verification.json) reports an exact rebuild matching input SHA256 b9c0530abaad9ab98a714f03aa5aa2e135fed82f2f2f990da62d9e9505e78cb3. Both baseline files still match the current map and state. No deferred classified ranges, no new toolkit findings or gameplay claims. See [uncertainties](uncertainties.md) for remaining meanings and the one-byte redirect question. [Reading copy](reading-after.asm) is for local reading only.

## Final editorial acceptance

The [editorial review](editorial-audit.md) supersedes the earlier pending editorial status. Final [audit](audit.json) passed for 523 regions and 779 unit fragments. Its fresh rebuild matched the original byte for byte and refreshed [reading-after.asm](reading-after.asm), SHA256 24ff1c5570ba82a15c14d8dc9b5e02d81a3f6af6a40bf0bfae3a972ecb95a34b. The unchanged classification remains incomplete by the one explained unknown at $1C4CA.
