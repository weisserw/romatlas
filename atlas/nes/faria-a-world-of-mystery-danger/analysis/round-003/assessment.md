# Round 3 disassembly - independent assessment of L-012 (five lone $60 bytes)

Input: pass-002 (state copy analysis/round-003/state-pass-002.json). Evidence reused (read-only, not re-run):
analysis/redirect/r002-a/{lone_rts.out, tail_idiom.out, embedded_data_refs.out, notes.md}. Rechecked this round with the
configured binary (analysis.decode via analysis/round-002/dec.py; daemon socket /tmp/ra_e08b_r3.sock):

## Rechecks
1. Neighbourhood decode (toolkit decode, bank context of the adjacent code):
   - 0x0C555 b3 $8545: `jsr $87B1 / rts ($8544) / [60] / ldx #$1E ...` -> a second RTS right after an RTS.
   - 0x0DF1A b3 $9F0A: `bne $9F07 / rts / jmp $9ED6 ($9F07) / [60] / lda $A8 ...` (QueueTileRun).
   - 0x194DA b6 $94CA: `jsr $D9F3 / jmp $94C7 (self) / [60] / lda $72 ...` (ScrollRowAddr).
   - 0x1D1CA b7 $D1BA: palette upload loop `... bne $D1AE / jmp $D1D2 / [60] / ldx #$10 / ldy #0 / lda #$3F ...` (second
     upload block, entered by label).
   - 0x18010 b6 $8000: `[60] / lda $3A / pha / lda $3B / pha / lda #$20 / sta $2006 ...` (far entry $8001).
2. The $8000 word/immediate hits in lone_rts.out sections 1/1b were decoded: bank-1/2 pairs build WRAM pointers
   ($6980, $6E80) or are $80/$00 flag constants; bank-6 $B291 and fixed $FC1E/$FE9x are BIT-skip/flag idioms; fixed-bank
   data hits at $E0BB.. are 4-byte repeated records (music-like), not pointers. The only absolute read of an $8000 base
   (`LDA $8000,X` at bank-5 $80EE) executes from bank 5 and reads bank 5's own table. `JSR $8000` at bank-4 $8514 targets
   bank 4's own code. -> no reader or caller of any of the five bytes.

## Decision per subclaim
- Data reading: requires a reader (none), a filler role ($60 is not a filler value; ROM filler is $FF/$00/$FE, no $60 runs,
  following code not aligned) or a bank-id scheme (bank-start bytes $00,$19,$20,$A9,$A9,$00,$60,$AD: no scheme). It has no
  positive support. Small data blocks embedded in code have a consumer in 21/22 cases (one counterexample, 0x10E16, so this
  is a base rate, not a proof).
- Code reading (four barrier-tail bytes): each lies inside a contiguous code stream of one bank context, directly after an
  unconditional barrier. Barrier->$60 appears 32x in the ROM, 28 classified as referenced shared returns; no barrier->$60 is
  classified as data. The round-2 rejection used "0 calibrating instances", computed only inside Code regions (circular, as
  the redirect showed); its decisive evidence (no direct reference) rules out reachability claims only, which we do not make.
  -> ACCEPTED: Static Code, confidence 0.75, reachability NOT claimed.
- 0x18010 (bank-6 $8000, no preceding barrier): weaker. Constraints combined: every other code bank begins with an
  instruction at its window start (2,3,4 at $8000; 7 at $C000), bank 6's next byte is the first far entry, no reader exists,
  value is not filler or a bank id. Competing reading (an orphan data byte) has no supporting fact; the code-vs-data decision
  is therefore not materially ambiguous on the available evidence, but it rests on layout regularity rather than an idiom.
  -> ACCEPTED with lower confidence 0.6 (label Bank6Start_Rts). Revisit if any reader of bank-6 $8000 is found.

Not changed: provenance stays Static (no fetch observed in any r001/r002 trace). Redirect r002-a artificial-scenario
fetches inside Static code (2651 opcode starts) were NOT promoted to Observed provenance: in this map Observed has meant
natural-gameplay fetches (round 1), and partial coverage of a region would overstate the region-level claim. They are
recorded here and in analysis/investigation.md as artificial-scenario observations.

Applied: analysis/round-003/apply.py (map.annotate, 5 one-byte Code regions, contexts copied from the following code region).
