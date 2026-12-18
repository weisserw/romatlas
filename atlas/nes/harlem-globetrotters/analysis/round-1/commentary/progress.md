# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · full current-source review

Started from pass-001. Its current map and internal state still compare equal to the frozen copies. The independent [assembly](source/game.asm) and [symbols](source/symbols.inc) now cover the header, asset directory, reset replicas, vectors, menu, court, fixed code, sound, padding and CHR. The [inventory](review.json) contains 754 reviewed entries, including the six explained unknowns, with 973 physical unit records. Code units are split at provenance and bank boundaries. No classified range remains pending. Editorial acceptance is reserved for the final phase.

Read the instruction flow by bank, checked named direct destinations and paths after returns, and traced scratch roles through the callers. Replaced numeric memory references and branches with symbols and expanded dispatch pointers and callback words in source. Role-specific aliases preserve scratch reuse. The footer of each PRG page has a separate startup identity. The court perspective tables, pass scans, automatic plays, free throws, scoring, NMI jobs, audio and argument masks have local explanations. The statistics image distinguishes total from offensive rebounds and confirms the final foul row. Rechecked pointer directories, correcting the fifth defense lookup base to $8440.

[Verification](../analysis/c1/verification.json) passed a fresh full-image byte comparison after integration and subsequent naming refinements. [Reading copy](reading-after.asm) refreshed. [Remaining uncertainties](uncertainties.md) include game-specific animation meanings and unselected graphics. No deferred readability ranges. No final audit run.

## Round 1 · final editorial acceptance

[Editorial record](editorial-audit.md) covers the redirect corrections to pitch and DAC extents, sound pointer and header checks and RAM alias repairs. Review now separates the 24-word sound directory, its three-byte tail and the stream payload. All 754 entries and 975 units passed [audit](audit.json). [Fresh verification](verification.json) rebuilt the full input byte-identically. The [reading copy](reading-after.asm) was refreshed. No classified range remains pending. The six structural ambiguities remain unchanged.
