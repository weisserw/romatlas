# Final editorial review of pass-001

The current map and state match the frozen baseline. Prior review covers all 741 physical regions and 2,447 units. Checked the full inventory for missing status, source references, inconsistent reader names and biased numeric aliases. Rechecked code unit labels at their recorded lines. All locations below refer to [game.asm](source/game.asm).

- **Actor placement, lines 11314–11419 and 12015–12049.** The first three poses include the hold at variant two. Restart resets the variant and the caller increments the inner step to two. The alternate sequence branches away at variant three before reading a pose or coordinates. Side is a single bit. The final read is byte eleven of the twelve-byte array. The timer helper only reloads eight ticks. [Redirect evidence](../analysis/redirect/r1-b837/review.md) leaves the adjacent singleton unresolved.
- **Table ownership.** Checked 133 former indexed or single-field descriptions against loads, stores and nearby sublabels. Replaced broad attributions with formats or actual consumers. Examples include the seven scene fill addresses at 11885–11919, the projectile burst at 29661–29686 and the six arc boss poses at 30128–30198. A trailing byte is outside the projectile burst loop.
- **Biased addresses.** Landing uses the sign-set kind to index PlatformTypes at 2001 and 2064. The bounds and fall tolerances have distinct names at 2081. Companion and bar indices start at one, so their doubled selectors use pointer bases minus two at 5952 and 11008. Layout palettes use a one-byte bias at 11176. The table names now express those offsets without referring to unrelated neighboring routines.
- **Complex paths.** Reused the reviewed credit mask, score conversion, motion, dispatch and interrupt walkthroughs in [progress](progress.md). The [reading copy](reading-after.asm) shows the revised timer exits and coordinate bounds alongside their consumers.

No classified ranges deferred. Remaining hypotheses, including the banked score destination, are documented in [uncertainties](uncertainties.md). Editorial acceptance concerns the listing. Structural classification still lacks one byte.

[Final audit](audit.json) passed. The fresh [rebuild](verification.json) matched the input byte for byte and the reading copy was refreshed.
