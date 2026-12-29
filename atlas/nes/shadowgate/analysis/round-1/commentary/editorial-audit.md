# Shadowgate editorial acceptance · pass-001

The [review](review.json) covers all physical regions, including the one-byte gap. I reused the [commentary review](progress.md) and checked the names across the assembly. Numeric suffixes identify scene sets and CHR bank ordinals. Control transfers and memory operands use symbols. The scene, interaction and effect dispatchers distinguish service codes that share a numeric value. The selection helper at $A960 restores X, which explains why its tail can look like a no-op in isolation.

I checked the directory words against DispatchEffect and the register saves in CallEffectService. I also checked the masked erase pass, five-bit symbol reader, save replica checks and sound cursor handling for explanations of how each routine works. The [redirect findings](../analysis/redirect/r1-service/handoff.md) narrowed the explanation at file $1806C. I replaced the ambiguous boundary wording there and updated the review entry without changing any line positions or bytes. The source explains the possible overlapping word without extending the table.

All classified regions have current commentary. [Remaining uncertainties](uncertainties.md) concern interpretation and reachability. Editorial acceptance leaves the structural gap open. See the [audit result](audit.json) and [reading copy](reading-after.asm).
