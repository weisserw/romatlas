# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-001 readability complete

Reviewed all 266 physical entries, comprising 264 classified ranges and two explained unknown singletons. [Inventory](review.json) contains 617 routine and structure units with physical spans, bank context and source locations. No classified ranges deferred. Final editorial acceptance remains pending.

The [assembly](source/game.asm) covers 7,077 instructions across 116 code regions. Branches, calls and memory operands use symbols with explicit address widths. [Definitions](source/symbols.inc) distinguish hardware, actor fields, shared scratch aliases and selectors. Inline words describe phase transitions, including shared cleanup handlers. The $8000 and $A000 aliases are separate in pairs 0/1 and 4/5. Data review covers 116 data, three text, thirteen fill and sixteen CHR regions. The HUD lookup originally called HudTiles supplies two contact rectangles per profile, now HitProfiles. Audio pitch indexing is relative to the preceding return. See [uncertainties](uncertainties.md) for the two residuals and unresolved behavior.

[Fresh verification](verification.json) rebuilt byte-identically against input SHA-256 83251e65ef3b01ccb5ce52cb85ca843957060fada1b49fb83e2d0ce695528734. [Reading copy](reading-after.asm) refreshed after verification. Frozen baseline and phase-one state still match current map and state SHA-256 8e98bbd300f872a60b11e9bb823529799336c64dbe59a61c8bf2dbfe2899af43. No new toolkit findings. [NES-001](../analysis/toolkit-issues.md) remains a nonblocking input schema issue.
