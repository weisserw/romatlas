# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

At physical 1E532, 1ECAF and 1F656 isolated $60 encodings follow a jump or a complete routine. Check for repeated trailing compiler exits. In particular the framed editor driver loops unconditionally after balanced argument cleanup, leaving its frame restoration return on the hardware stack. An appended RTS would exit through that return if reached. Compare other framed routines ending in terminal branches. Packed resource ownership and the mixed command spans before the vectors remain uncertain.

Physical 1DB25 sits just after the full-OAM path. JMP to 9B36 follows a store of zero, with Z set. The identical BEQ target would form a valid alternate exit. Check the other end-of-object paths for direct branch construction, especially relative reach from the earlier CPX/BEQ at 9AE0 and from the final LDX at 9B07. Neither currently selects the residual.

At physical 1605F compare NibbleCounts (1604F–1605E, bank 11) with PropRecordSizes (1B6CC–1B6DB, bank 13). The latter leads directly into the next routine. Both tables have sixteen entries, differing only at classes eight and nine. Four right shifts constrain the direct film lookup to those sixteen. The first lookup routine already returns before the table. Check whether other inline pools in framed routines have an additional terminal return, or a demonstrable noncode tail. Excluding a seventeenth index alone cannot establish the byte's role.

Compare the doubled jump at 11F1C–11F1E with the framed loop tails at 11F65, 122C5 and 1F656. Trace toolbar restart and playback back edges against the frame restoration contract at EnterStackFrame. At 197CB compare the preceding no-match return with neighboring framed hooks and adjacent exits. Consider alternate entry and unreachable epilogue explanations separately.

The fixed song sequence is selected by the second word of SongPointers. Its end within the mixed tail remains unclear. Several object attributes, action variants, frame metadata and packed image assignments have operational names because the precise creative intent or screen use is uncertain.
