# Round 3 commentary • pass-003-manual

Reviewed all 717 regions and 2,199 unit records covering 58,109 code and 105,747 non-code bytes. No source deferred. Both frozen inputs changed. Preserved C2 in ../analysis/round-2/commentary before preparation. Matched all 714 prior map records including views, compared generated source and checked physical boundaries, locations and labels throughout.

[Manual exceptions](../analysis/fallback.md) at $035E7, $0B5E7 and $1B5E7 have zero confidence. See source/game.asm lines 5739, 15176 and 34210. AfterBrickFlash marks a location only. A literal and a separate RTI remain plausible. See [uncertainties](uncertainties.md).

Reading-copy checks against source/game.asm included lines 23321–23407, where appearance controls duplication, a six-slot search can fail and a successful clone keeps both position fractions but receives a new angle index. Clarified the search bounds and failure path. At 9047–9077 the repair path preserves occupied neighbors and chooses a block tile or running pattern. The longest straight transfer at 8302 splits background and sprite palettes.

Fresh [verification](verification.json) passed byte-identically for 163,856 bytes. Refreshed [reading copy](reading-after.asm). Final editorial audit pending.

## Final acceptance for pass-003-manual

[Editorial findings](editorial-audit.md) and [strict audit](audit.json) complete. All 717 regions and 2,199 units passed. The audit rebuilt the current source byte-identically and refreshed reading-after.asm. The three manual exceptions remain structurally ambiguous.
