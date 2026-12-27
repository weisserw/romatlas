# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Pass 001

The [investigation ledger](../analysis/investigation.md) records the exact twelve unknown intervals. Each also has a note at its physical position in [game.asm](source/game.asm). No code or data role was assigned to these gaps.

- At physical $18A81 and $18C15 a probable BIT skip avoids reloading the normal noise period. At $1912D and $19260 a similar skip preserves the short mode bit. Compare both entry contracts with the split vectors and following stores in PRG [12,13,14,15]. Check a legal map representation for the overlapping instructions before counting any prefix. Separate this issue from NoiseFxPitchSetup at line 10456 returning to NoiseAdvance, which is a real encoded cross-stream jump.
- At $01286 the isolated RTS follows DrawDie's tail jump to DrawObject. Compare that pattern with the analogous jumps following the object index stores in DrawWalker and DrawTeams. A synthetic call into the lone byte would establish nothing about its intended role.
- For $03F3B and $07F3B compare the repeated suffix against LegacyInitialize at line 15567, distinguishing code executed in a high window from a possible RAM payload. In the fixed tail, LegacyDisableVideo calls into today's image tables and LegacyInitialize calls the damaged area at CPU $FFDB. Test the surviving serial writes and interrupt byte separately from the displaced call addresses. Compare the interruptions to credits against corresponding earlier bank text and fields before attributing them to executable remnants.
- Picture selection has a second skip threshold of $6F in ReadPuzzle. The affected page mapping and incomplete old puzzle records preclude treating every possible page as a complete visible picture. A precise purpose for the repeated credit fragments, spare rows and all CHR tiles remains unresolved. No generic region here depends solely on missing execution.
- The particle scan can branch back with a launch return still stacked. The script exit decrements only the low part of its pointer. Both behaviors are preserved. Their generality beyond this image is unknown.
