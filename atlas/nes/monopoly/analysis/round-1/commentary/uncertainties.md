# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

### C1 • Railroad table inside the instruction view
Selection 2 [4,5,14,15], CPU $82B2..$82B6 inclusive, physical [0x82C2,0x82C7).
The LDA #3 and BNE at $82AE skip
05 0F 19 23 40. Compare the indexed CMP from $82D4 and the BIT after
$82DE with the four known railroad indices and mortgage flag. Redirect
should verify all entries and the preceding branch contract, then split
these five data bytes out of code if no conflicting entry exists.

The listing preserves the pass-001 view for C1 at
[source/game.asm](source/game.asm#L7545). In contrast, the apparent
overlap at the computer input vector starts two bytes *before* the first
entry because the caller doubles a nonzero action. The decimal divisor
lookup also starts two bytes early and Y starts at two. Neither requires
interpreting those preceding instructions as a table. The group score
lookup can share parameter bytes with late vector words.

### Remaining interpretation limits
Screen-specific purposes of individual clips, exact visual poses, strategy
weight units and unused action alternatives are tentative. Selection 1 and
3 sprite directories, panel lists, deck frame bases, compressed clip headers
and preset fields were checked against indexed operands, pointer setup,
adjacent consumers and local record patterns. A named start within mixed
material describes the referenced stream. It does not establish a common
record length through every byte up to the next label. CHR units retain
physical page and plane identity only. NMI and reset copies retain their
high-window interpretation even when the mapper can replace a copy.
