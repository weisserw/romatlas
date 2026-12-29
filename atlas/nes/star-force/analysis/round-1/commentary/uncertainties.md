# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

* [DispatchMotion](source/game.asm#L10520) uses the fetched byte directly as a byte offset. The shift affects $00, shared with audio. Its purpose remains unclear. Even offsets zero through fourteen align with the eight RTS words. No bounds or parity test enforces that domain. The fixed PRG contains no adjacent little-endian word for the entry or its biased RTS address. An indirect or synthesized caller remains possible. Natural reachability and actual selector values are unverified.
* [Tile expansion](source/game.asm#L5079) and [the terrain decoder](source/game.asm#L3619) establish the ordinary row formats and direct row bases. Individual stream ends and fill usage, sparse bytes after the wave records and exact sound-track boundaries remain uncertain. CHR pages two and three have the cartridge-defined pattern layout with no selection confirmed here.
* [CenterBonusDigits](source/game.asm#L4185) resolves the former literal ambiguity. The address is loaded in two pieces at [AwardCenterBonus](source/game.asm#L4166). Alternate column streaks and reserve conditions are static interpretations. Natural access to all bonuses, alternate handlers and late stages remains unverified.
* Task and image names describe observed or statically supported mechanics. Exact enemy identities and some narrative meanings remain uncertain. Review the saved [scenarios](../analysis/scenarios.json) before making claims about natural play.
