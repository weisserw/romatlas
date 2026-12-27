# Round 1 commentary handoff

All pass-001 source reviewed. [Progress](../../commentary/progress.md) and [limitations](../../commentary/uncertainties.md) accompany [verified source](../../commentary/source/game.asm) and its refreshed reading copy. Physical counts, state and map are unchanged from [disassembly](../d1/handoff.md). Local scripts in c1 describe this baseline only and should not be rerun over edits. Carry the reviewed physical ranges, not a replacement listing. No lead IDs attempted or assigned in commentary. Editorial acceptance remains pending.

## Questions for redirect

- Direct evidence for three pairs at $0DB5C, $0DC0D and $0DCBE, two bytes each, in bank 6 at $A000. See game.asm lines 11319–11331, 11418–11430 and 11517–11529. Loads at file $0DB54, $0DC05 and $0DCB6 read local absolute tables at CPU $BB4C, $BBFD and $BCAE with X from the final actor flags byte masked to 1. STA to the frame array preserves the nonzero result, so BNE skips both candidate entries. Check both values, extent and neighboring flow as three independent sprite tables.
- $1334C–$1334F in bank 9 matches the complete scene increment and return at $135D1. Compare the adjacent handler pointers and state exit convention before inferring an orphan helper. $07E28–$07E2B instead repeats only the suffix of the preceding INC and return. Test a displaced fragment boundary separately.
- $1FF7D begins the same three-byte prefix as Reset at $1FF80, following two $FF bytes. Compare the register writes preceding the prefix with the live mapper wrappers before deciding the edges independently. At $1FB8B compare TickAudioBanks and SendSound against the apparent relocated wrapper. Separate whole internal paths from torn ends.
- The 13-byte room lists start at $1DCB6. Tile and cell origins at $1DE3C and $1DE4A use the stage banks 4 and 5. Compare the last reachable map definitions in bank 5 with the code-like interval beginning at $0BDFC, separating any suffix that can be supported. Bank 7 has visually similar rows but the seven stage settings at $1DC85 do not select it. Check for alternate consumers before assuming identical scope.

Other fragmented ranges and bank hypotheses remain as in d1. No classification change or terminal review claimed.
