# Commentary progress

Prepared verified baseline. All semantic review entries are pending.
Round 1 in progress. Baseline preparation matched. Staged physical code/data notes for CPU 8000–B5EA and F740–FFFF, header and CHR under notes/stages. Remaining B5EB–F73F, operands, source integration, verification, review and reading checks.

## Round 1 handoff — pass-001

Current-source readability complete. The frozen baseline and state match
the workspace. [Review](review.json) accounts for all 153 spans and 506
units. Scope includes 9,377 instructions in 20,310 bytes, 45,234 classified
non-code bytes including all four CHR sets, and boundary notes for all eight
unknown bytes. No classified ranges deferred. Editorial audit remains pending.
[Source](source/game.asm) and [symbols](source/symbols.inc) are the maintained
files. The notes directory contains historical pass-001 annotation inputs
and one-time editing scripts. Never reapply them over later source work.

I checked the [reading copy](reading-after.asm) after expanding the
includes. Examples below give game.asm and reading copy lines respectively.

* 2495 / 3105 traces the packed performance through fractional scaling,
  race subtraction, two quotient passes, decimal packing and the cap.
* 3224 / 3834 shows how 32 delta and length pairs publish strips. Their
  lengths sum to 288 bytes, exactly the distance from the initial source
  to the delta array. 3946 / 4556 maps four palette fields into one byte.
* 6185 / 6795 follows mat contact, the ten-sample limit, height clamp,
  movement pulse and renewed landing check in triple jump.
* 10513 / 11123 explains the track marker's five-frame indexing and
  restoration of the borrowed object fields.
* 11836 / 12446 distinguishes notes, rests and waits. 11951 / 12561
  records the actual carry source in octave correction and the accepted
  packed range. 13609 / 14219 follows run flags into tile consumption,
  repeated rows and the updated script cursor.

[Verification](verification.json) passed after the final source edits,
including the corrected octave carry, hurdle variant, RAM overlays and
task field names. The fresh rebuild matches all 65,552 bytes, SHA-256
f72b151c4003e82b06b879c56bddc5eeca336039394c3592d275e88eb890fba4.
Reading copy refreshed. Earlier assembler name collision was fixed locally.
[Uncertainties](uncertainties.md) identifies the three redirect checks.
No new runtime scenarios, map changes, toolkit issues or lead IDs.
