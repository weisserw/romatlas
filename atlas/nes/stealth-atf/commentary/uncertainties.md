# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

* Physical $4010–8010 and $18010–1C010 (half open) duplicate the final PRG pair. The copied high-window bodies retain a fixed-first view, with no assumed caller. The low gate writes through MMC1 before its tail jump. Terrain pairs have a distinct NMI landing that jumps to boot. Ordinary terrain entry is already inside NMI.
* The suffix at $F610–10010 repeats the flight template tail, executable routines and metadata. References to earlier Flight symbols in that suffix describe the matching CPU operands in the original bank. Their dependencies do not automatically exist in the presentation bank. Neither natural entry there nor a caller for the reversed radar adjustment or secondary timer reset was identified.
* The status and steering flags have several uses. Names follow access and consumers. The reserve counter, control timing and stealth suppression are mechanical interpretations. The full meaning of secondary activity, some motion scratch bytes, status bits, range checks and cosmetic choices remains uncertain. No natural landing or victory is asserted. See the RAM-assisted routes in ../analysis/scenarios.json.
* The loader selects fifteen layout records. Screen suffixes and residual table bytes outside the interpreted records have uncertain use. Tilt table starts, callback behavior and script selectors follow their readers. No claim covers every possible out-of-range input. The music pitch rejection branch leaves a saved status byte on the stack. Neither that path nor selectors outside the effect extension directory are assumed to occur naturally.
* Embedded names can repeat or be incomplete. A few startup values are overwritten before display, including a palette read from inside music storage at CPU $F206. The source describes the access without assuming why it was authored. CHR page and planar tile organization are established, individual tile use is unresolved.
