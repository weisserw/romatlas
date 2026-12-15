# Final editorial review · round 1 · pass-001

The [frozen map](baseline.json) and [state](phase1-state.json) still match the working checkpoint. The [review inventory](review.json) retains the earlier coverage, including all 722 code regions. Its 1,376 segments cover the 131,088 bytes in physical order. All 975 distinct names resolve to source labels. No generated region identifier or raw address remains in an instruction operand. Numeric immediates remain for local arithmetic, limits, tile values and choices whose game meaning is unclear.

## Changes checked

* [Controller polling](source/game.asm#L21387) now names the packed inputs and serial sample separately from OAM scratch. The read at $4017 is controller two. The writes at that address go to the APU frame counter. Input comparisons use direction and button masks.
* [Bank selection](source/game.asm#L12793) uses named page values. The ROM read and UxROM write share a CPU address but use distinct names. The fixed identity byte at $C000 no longer implies that page seven was selected at $8000.
* [Inline dispatch](source/game.asm#L12348) has a separate pointer view. [Additional constants](source/roles.inc) cover named cues, display header length, voice bound, exit checks and page selections. Both assembly files are part of the build.
* The [ending selector](source/game.asm#L17294) distinguishes the patched room-$EF test from natural progression. The [redirect review](../analysis/redirect/r01-fixed-tails/review.md) explains why neither absent dispatch words nor the nine referenced comparison returns identify the two skipped bytes. The source records the stack-preserving jump before [$C428](source/game.asm#L11744) and the forced reward-path branch around [$F591](source/game.asm#L20096). Their inventory summaries agree. Both remain Unknown.

The [verification and audit](audit.json) apply to the current local source and [reading copy](reading-after.asm). Editorial review covers readability, including the two uncertainty notes. It does not supply missing structural evidence. Remaining semantic limitations are listed in [uncertainties](uncertainties.md).
