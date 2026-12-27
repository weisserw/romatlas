# Round 1 editorial acceptance

[Pass-001](../maps/pass-001.json), the current map, analysis state and both frozen commentary snapshots have the same SHA-256. Prior review covers all 131088 bytes. The final location check matched all 375 physical ranges to source boundary comments and all 468 unit records to their labels, representing 237 distinct units. No deferred ranges.

Checked assembly definitions including suffixes. Only gain levels and octave commands contain digits. No raw hexadecimal memory operands remain. Immediate values for local arithmetic, tile choices and bit operations retain their encoding. The clock now shares its time constants with split tracking and its crossing threshold with the map. The segment test uses the writer's flag alias.

Reviewed the [redirect findings](../analysis/redirect/r1/README.md) against [the assembly](source/game.asm). AdvanceCourse saves the pre-increment index. UpdateClock waits until step 19, then awards time or finishes. RepeatHudTransfer uses A from the previous call as a bank number. WriteCredits advances ending mode to hold the last card. These paths and table bounds are documented in place. [Remaining uncertainties](uncertainties.md) concern interpretation and runtime coverage. No map edits or outstanding structural leads.

The official [audit](audit.json) checks the inventory and rebuild. Its byte comparison is separate from the editorial checks above.
