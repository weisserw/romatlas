# Round 1 editorial acceptance

The frozen map and internal state match current pass-001. Retained the existing review of all 640 regions. The [audit](audit.json) counts 979 unit references across those regions, representing 622 distinct units by physical offset and name. All named units have nearby definitions at their source references. The twelve descriptions without labels cover eight skipped bytes and four uniform zero spans. No classified work remains pending.

Checked symbol definitions, references and numeric memory operands. The assembler aliases separate overlapping owners, including stage and common tables. Routine and branch names distinguish the entry, retry and exhausted paths in Rebound. Reviewed the control flow and table bounds affected by [redirect](../analysis/redirect/r1-reset/review.md) against [source](source/game.asm). Updated comments and matching inventory summaries without moving lines.

* All eight reset copies now explain that resetting MMC1 fixes the upper pair before the five serial writes. See lines 732 and 9444 near the first and last copies.
* The reflection note at 8917 now gives the actual descending index order. TryAnotherAxis decrements the counter and exits on zero before indexing.
* RunObjectCallbacks at 11794 explains why the three-bit mask does not establish an eighth entry. The high and low arrays are seven bytes apart, and the known constructors select types 0 through 6.

Eight single bytes at file $003F + n × $4000 for n from 0 through 7 remain unknown. Neither the interrupt frame paths nor the layout comparisons distinguish unused RTI from spacing. Exact cue and sprite identities and script subformats remain uncertain. See [limitations](uncertainties.md).

The final audit passed naming and inventory checks, rebuilt a [byte-identical image](verification.json) and refreshed the [reading copy](reading-after.asm). This accepts current-source readability and editorial quality only. Classification remains incomplete at 262152 of 262160 bytes.
