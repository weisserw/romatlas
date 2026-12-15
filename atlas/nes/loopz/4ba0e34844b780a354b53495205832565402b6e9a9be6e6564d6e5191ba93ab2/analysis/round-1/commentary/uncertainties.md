# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1

The four $60 bytes at physical 101BD, 10A42, 1DF73 and 1FF3A follow unconditional transfers. Compare the neighboring tail calls and return conventions to test a redundant epilogue interpretation. At 1ED09..1ED0B the apparent transfer to DrawResultSplit bypasses StartResultCue, but no path to its first byte is established. At 11951 an isolated $EA follows the sound streams. Check bounded pattern-list and stream limits for a data use, keeping bank four [8,9,14,15] separate from the fixed code. See [source](source/game.asm) lines 332, 1494, 5260, 9419, 7346 and 1837 respectively. These are structural questions carried from [disassembly](../analysis/investigation.md).

The exact use of sparse data outside transfers, the ownership of every sound byte, and ordinary callers of the timing seed, tile address, restart and resume-gate routines remain uncertain. Scratch names describe observed or inferred mechanical uses. The checkpoint table at physical 1FF5B supplies the starting level through $07F5 and $86. Lives occupy $93. The ten weights at 1E20E use shape indices. Both source names now reflect consumption.

For redirect, consider splitting the generic span at D5D0. Its first pair matches DrawLogo's hard-coded width 20 and height 12, then D5D2..D6C2 exclusive supplies 240 tile offsets in bank three [6,7,14,15]. Check F34B and F8ED together. UploadBankPalette at C6D8 reads 32 bytes at $BF00 in each of the three board windows, physical 3F10, 7F10 and BF10. The four-color groups start with $0F. These intervals already have structural classification and can receive more specific annotations. See [assembly](source/game.asm) lines 81–85, 3319 and 8699. No map changes in commentary.
