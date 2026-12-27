# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 · pass-002 review complete

[Assembly](source/game.asm) and [reading copy](reading-after.asm) cover all 26,478 classified code bytes and 141,311 classified data bytes. [Inventory](review.json) records 936 reviewed regions with 1,105 unit records including continuations. All 140 unresolved intervals have boundary notes. No classified range remains deferred. [Unknown complement](../analysis/d1/residual.json) still totals 28,835 bytes.

Reviewed the paired bank vectors, alternate BIT entries, audio and DAC streams, table and screen transfers, frame dispatch, raster IRQ, physics, bonus and rankings. Examples include [plunger release](source/game.asm#L13595), [base-100 carry](source/game.asm#L13539), [packed player restoration](source/game.asm#L17896) and [flipper tests](source/game.asm#L11430). Source uses bank-specific routine names, branch destinations, RAM arrays, port names and constants. Unresolved switched calls retain literal targets. See [limitations and redirect questions](uncertainties.md). Local helper files are one-pass drafting records tied to the frozen baseline. Do not replay them over later work.

[Verification](verification.json) passed byte-identically after the initial edits, branch review and final revision. Final ROM SHA-256 549575dae837426ba964c74f09fd11ee49fdaf82ae2669c157de5612bf76ff70, source 33df8b986c2d709d65f2d5b7a0e1f08137d593aaa2cc0a063c5c0a7b498f122d. Refreshed reading-after.asm. Editorial audit remains pending for final acceptance. No new toolkit issues.
