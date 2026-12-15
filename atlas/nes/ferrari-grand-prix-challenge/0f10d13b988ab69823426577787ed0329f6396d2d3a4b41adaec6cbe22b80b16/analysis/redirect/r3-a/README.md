# Redirect attempt r3-a (round 3)

Status: **complete** (not interrupted). Records only. The map, state, source, ROM and binary are unchanged.

## Checkpoint
- Input pass-003: maps/pass-003.json == maps/current.json == analysis/state.json (sha256 80af6b78...).
  input/game.nes sha256 0f10d13b... (unchanged).
- 100.00% (262159/262160). Only unknown: L-019, bank 12 $86DC, phys 100076, $60.
- Lead file before this attempt: leads.before-r3a.json.

## Target claim and prior outcome
- Claim: $86DC is Code (orphan RTS) vs non-code. Prior (r2-a, round-2 redirect handoff) found no reference,
  but its word search only looked for contiguous `DB 86` / `DC 86` bytes, and its branch check covered only
  linearly decoded classified code (analysis/redirect/r2-a/tools/rts_refs.py).
- Changed inference (coordinator review): a reference could exist in forms the r2-a search did not cover:
  split lo/hi tables, RTS-trick values (target-1), immediate-built vectors, branches from bytes outside
  classified code, or RAM/self-modified code. Any hit would discriminate (a reference makes $86DC an
  entry point, hence code, or LDY #$60 operand if entered at $86DB).
- Stop condition: all four checks run once; no runtime replay unless a check yields a candidate.

## Method
One static script, tools/corrected_refs.py (reuses r1-a m6502.py), output evidence/corrected_refs.txt.
Targets: $86DC, $86DB (alternate overlapping entry `A0 60` = LDY #$60 falling into SndApplyFade),
RTS-trick values $86DB/$86DA, plus the $C6xx alias for completeness.
1. Split tables: every abs/abs,X/abs,Y ROM read in classified code (498); for every pair of reads within
   12 instructions with the same index mode and bank context, and for every pair of read bases in any
   context that maps bank 12 (no proximity limit), test each index 0-255 for lo in {DA,DB,DC} and hi in {86,C6}.
2. Immediates: every LDA/LDX/LDY/ADC/... #$DA/#$DB/#$DC near #$86/#$C6 (16 instructions); list JMP (ind) sites.
3. Every PRG byte position in bank 12 (any classification) that decodes as a branch to $86DA-$86DC;
   every JMP/JSR/JMP() byte triple in PRG with those operands; contiguous LE words and BE (hi,lo) pairs.
4. All control transfers into $86C8-$86DC from classified code; fetch status of $86CE-$86DF in the union of
   saved observed sets (round-1, r1-a, r2-a); RAM-code exits into ROM.

## Results (evidence/corrected_refs.txt)
1. Near pairs: 1 hit, irrelevant (bank 4 interleaved table $821D/$821E, index 224 = $C6DA; context [4,5,14,15],
   so $C6DA is fixed-bank 14, and DA is not a direct target). Broad pairs in bank-12 contexts: 0.
2. #$DA/#$DC immediates: 4, all bank 4/5 code ($A465, $B558, $B561, $B566) building $0A/$0B pointers with a
   zero-page high byte; none paired with #$86/#$C6. JMP (ind): $810A via $3A (only from SoundDriverCallVectors,
   6 known targets) and fixed/other banks via $0E (JumpPtr), none reaching bank 12 $86xx by tests 1-2.
3. Zero byte positions in bank 12 decode as a branch to $86DA/$86DB/$86DC. No JMP/JSR operand anywhere.
   Only LE word: $C6DA at phys 33549 (same bank-4 table as test 1). Only BE pair: `C6 DC` at bank 12 $9E3A,
   two adjacent pattern-pointer low bytes (table $9E2A; their high bytes at $9EC1/$9EC2 are both $92).
4. Every transfer into the area targets $86D1 (SndWriteChannel_next; 15 sites) or $86D3 (SndNextChannel;
   $8365); $86D9 is entered only by `BMI` at $86D4. $86D9 is fetched; $86DA-$86DC never. RAM code ($0080 image,
   $0104 NMI trampoline) exits only to fixed $C19D/$C30E.

## Conclusion
No discriminating result. Every corrected-inference reference form is negative. The rejection premises are
unchanged (now with wider negative scope), so $86DC stays unknown. Recommendation: terminal incomplete.
