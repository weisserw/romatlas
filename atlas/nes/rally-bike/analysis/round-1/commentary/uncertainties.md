# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

* **Redirect question** — In [the split and display code](source/game.asm#L9023), file $1DAFC–$1DAFD (fixed PRG 14, CPU $DAEC–$DAED), are the two EA bytes an alternate delay entry or spacing? Direct references and d1 traces skip both. The earlier live three-NOP delay times a different operation before the status split. Compare fallthrough, stacked or synthesized destinations, and whether a distinct timing or alignment constraint accounts for both bytes. Neither the opcode nor the lack of a caller settles this. [Initial checks](../analysis/d1/notes.md).
* Course numbers in labels are zero-based page indices. The third index is the bonus page. “Lap” denotes the progression counter at $0365. “Shield” denotes the flashing protection effect. “Companions” are side sprite groups with separate contacts and release motion. The exact item names and identities of individual moving obstacles remain uncertain.
* The course pointer labels mark stream starts. Colors, metatiles and event subtypes have consumer-backed uses, but the full extent of each internal table is uncertain. The 76-tile transfer crosses into records. Likewise, a source label within mixed sound or graphics data marks an access base, not an assertion that every byte to the next label has the same format.
* The spawn payload contains additional stored parameters with unclear later use. Several RAM fields are only seen during reset. The supplementary names describe where they are written. No caller was established for CheckAttempts, ConditionalCourseSkip or PrimePpuControl.
