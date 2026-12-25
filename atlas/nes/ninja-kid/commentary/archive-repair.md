# Ninja Kid archive repair

The archive recipe rejected the first quoted word of the flight caption. The frozen assembly references ROM slices for all six text regions, so the recipe had no baseline token for the new quoted operands.

Only six byte directives in commentary/source/game.asm changed. Hexadecimal letter values replace quoted operands, with the displayed wording beside each directive. The named space and dash codes, original spelling, labels, source lines and text classifications remain intact. The local backup in analysis/archive-repair-backups/ preserves the previous source, reading copy, verification and audit records, and archive options. The document selection adds this report and retains all previous choices and the game profile.

## Verification

Checked all 75 tiles at physical offsets [65472, 65547) against the input. The field caption still spans two regions at the end of the twelve-byte fortress overlap. The final caption retains its special dash tile. The strict commentary audit rebuilt all 65,552 bytes identically and passed for 302 regions and 880 units. The independent location check confirmed contiguous coverage, exact label lines and a matching reading copy. Review metadata and frozen baselines are unchanged.

The disposable archive test checks exact restoration of the repaired source tree and a byte-identical rebuild. These checks add no runtime coverage. The fortress use of the overlapping field fragment remains uncertain, and the limits in uncertainties.md still apply.
