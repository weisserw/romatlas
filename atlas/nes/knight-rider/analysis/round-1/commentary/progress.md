# Commentary progress

Prepared verified baseline. All semantic review entries are pending.

## Round 1 completed source review

Pass-001 first baseline. All 118 scaffold regions reviewed across the header, PRG banks 0–7 and 32 CHR pages. The 423 unit records cover all 196624 bytes without gaps, including 289 code units. All locations checked against source labels. No pending ranges. Structural classification was already complete at preparation, with zero unknown bytes.

[Buildable source](source/game.asm) and [CPU state and constants](source/state.inc) cover voice commands and envelopes, dialogue ownership, password generation and validation, projection tables and raster timing, traffic and damage, progression, mapper writes and NMI bank restoration. All 832 additional direct control targets have routine-scoped descriptive names. Review includes the local-only data references, scene and command vectors, tile formats and all four fill ranges. [Redirect questions](uncertainties.md) concern the license prefix, IRQ vector and three isolated helpers. No map edits made.

[Verification](verification.json) after symbolic table edits and at handoff returned byte_identical true for SHA-256 6e822c93f64347032847bcaa46728eb324e8fe7dc8746a6a9e6512bc7ba39cc2. Refreshed [reading copy](reading-after.asm). Final editorial audit remains pending as required.
