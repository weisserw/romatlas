# Round 3 - redirect phase handoff (attempt r003-a)

## Status

**COMPLETE, terminal incomplete recommended.** Input checkpoint: pass-003 (maps/pass-003.json, byte-identical,
analysis/pass-003-verification.json). This redirect changed research and lead records only. The map, state, source,
ROM and configured binary are unchanged. No server was started and no scratch was left behind.

- Classified: 262158/262160 bytes.
- Unknown: 2 bytes, phys 115156-115157 = fixed bank 7 CPU $C1C4-$C1C5 (`58 40`), context prg_banks [null,null,14,15].
- Proposals: none ready. Bytes proposed: 0. Bytes accepted: unchanged.

Evidence is in analysis/redirect/r003-a/:
- review.txt: the retry record, results and decision.
- c1c4_checks.txt, produced by tools/c1c4_checks.py.
- nt_extent.txt, produced by tools/nt_extent.py.

Both tools are read-only on input/game.nes and maps/pass-003.json.

## Attempts and outcomes

The three discriminating checks the coordinator asked for for L-013 had not been run in r001-a or r002-a. Their
retry record is in review.txt.

1. **Twin search** (c1c4_checks.txt section 1)
   - The PRG contains only 4 MMC1 serial-write helpers. All four are in the fixed bank: $C16B, $C181, $C195 and $C1A9.
     Banks 0-6 have no copies.
   - Each of the first three helpers is followed directly by the next helper's entry. Only SetMmc1Control is followed
     by bytes that are not an entry (`58 40`).
   - Closest analogue: the replicated reset stubs (all banks, at $xFBC) run "inline MMC1 CONTROL write, `jmp $C000`,
     `rti` at $xFF9". That rti's position is forced by the vector block, and it is a bare rti with no cli, so it is
     not a twin.
   - `58 40` also appears 3 times inside classified tile data (2:$8822, 2:$9EFD, 7:$F83F). The byte pair is not
     specific to code.
   - Result: not discriminating.
2. **Indexed and indirect readers** (sections 2a-2f, plus nt_extent.txt)
   - No abs,X, abs,Y or (ind) operand has a base in $C0C5-$C1C5.
   - The only absolute operands in $C1C0-$C1C7 are `jsr $C1C6`.
   - There are no `$C1` pointer-high immediates. The two `lda #$C1` load the low byte of MetaspriteBase $D1C1.
   - No PRG word holds $C1C3, $C1C4 or $C1C5.
   - Nametable loader (Ptr20),Y: I statically emulated its raw/RLE contract, including the "a"/"p" marker test, for
     38 CutscenePictures streams (banks 0/1/2/4) and 3 direct-caller streams.
     - All of them end inside their bank except bank-4 pictures 4-15, which all point to $BD5E. Their raw read would
       cover $BD5E-$C15D, which stops 103 bytes short of $C1C4.
   - Result: no reader reaches the bytes.
3. **Base rate** (section 3, plus r002-a population.txt H)
   - In $C000-$C3FF there are 34 unconditional terminators. What follows each one:
     - a code entry: 30 times
     - a Data table with a consumer: 3 times
     - $C1C4: once
   - Across the PRG, 0 of 50 small in-code Data islands lack a consumer. All four 2-byte islands have an absolute
     consumer within 8 bytes.
   - Consumer-less code exists: the 4 pass-003 fragments and FixedVectorRti. Each of those had contract and twin
     support that $C1C4 lacks.
   - Result: this mildly favours code, which is not enough.
4. **Other avenues (final review)**
   - **L-002/L-009 extents** ($D156/$EA1E/$F245/$F5B7): deferred. These would only add labels or semantics to
     already-classified Data. No count, terminator or consumer bound was found (r001-a), and no new fact has appeared.
     The bank-4 $BD5E finding is a side note: it is consistent with an unused "next slot" pointer and has no
     classification impact.
   - **L-010:** exhausted. $FEC3-$FFBB is already generic data, $E058 was accepted as code, and $C1C4 is tracked
     under L-013.
   - **L-004:** blocked. No reader was found (r001-a) and there is no new evidence.
   - **L-007:** missing prerequisite. It needs toolkit support for uploaded execution views, and its bytes are already
     classified.
   - **RAM roles:** commentary-only, with no structural impact.
   - **Gameplay (S-R3-01 added):** no distinct milestone is unvisited. The ending, cheat, two-player mode and all
     engines have been visited. Execution cannot decide the 2 bytes either way.

## Leads

- Consumed or produced: none.
- Updated (attempt entries): L-013, L-002, L-004, L-007, L-010.
- A pass record was appended to analysis/leads.json.
- Ready leads for disassembly: none.

## Rejection review: L-013 ($C1C4-$C1C5)

- **Claim:** the 2 bytes `58 40` at phys 115156-115157 (fixed bank, $C1C4) are code, specifically a leftover
  `cli; rti` interrupt stub or dead-code residue, with exact 2-byte bounds. The bounds themselves are not in doubt:
  the bytes sit between SetMmc1Control's `rts` at $C1C3 and the LoadNametable2400 entry at $C1C6, a jsr target with
  3 callers.
- **Decisive evidence:**
  - Contract: rti is the wrong exit after the JSR-called SetMmc1Control (callers 6:$80F8, 7:$C0CE, 7:$CD4B, 7:$DB92).
    See [r002-a/fragment_review.txt](../redirect/r002-a/fragment_review.txt).
  - Vectors: the fixed vectors are NMI = IRQ = $C003 and RESET = $FFBC. The bank IRQ stubs are a bare `rti`.
  - `cli` occurs 0 times in code ([r002-a/population.txt](../redirect/r002-a/population.txt) E).
  - No absolute reader ([r001-a/static_audit.txt](../redirect/r001-a/static_audit.txt)). No indexed/indirect reader
    and no stream reaches $C1C4 ([r003-a/c1c4_checks.txt](../redirect/r003-a/c1c4_checks.txt) section 2,
    [nt_extent.txt](../redirect/r003-a/nt_extent.txt)).
  - No helper twin and no `cli;rti` twin (c1c4_checks.txt section 1).
  - The round-1 Data claim rested only on dummy reads (TI-007, L-011).
- **What this rules out:**
  - A contract-correct terminator reading.
  - A referenced or replicated twin, which was the basis for accepting the other 5 unreferenced code bytes.
  - Any consumer that would make the bytes data: absolute, indexed, pointer or nametable-stream.
  - It does **not** rule out an unreferenced stale IRQ handler (IRQ was later pointed at $C003) or stray assembler
    bytes.
- **Counterexample scope:** the dummy-read counterexample removes only the Data evidence (L-011). The contract failure
  removes only the "residue of SetMmc1Control" reading, not a standalone-stub reading.
- **Strongest competing interpretation:** a standalone, unvectored IRQ stub (code) versus non-code stray bytes.
  - Code reading: `cli` before `rti` does nothing, because rti restores P. The adjacent placement and the IRQ=NMI
    vector are compatible with a retargeted IRQ handler but do not demonstrate one.
  - Data reading: it would be the only in-code island with no consumer (0 of 50), and no fill model predicts
    $58/$40.
- **Constraints considered together:** contract, vectors, mnemonic use, twins, absolute, indexed and stream readers,
  base rates, and filler models. None of them separates the two readings. The base rate leans toward code only
  through precedents that had support this candidate lacks.
- **Remaining insufficiency:** a code annotation would rest on decode shape plus a weak base rate. evidence-policy.md
  says "an unreferenced return opcode ... still lacks sufficient structure on its own". A data annotation has no
  positive support. Code versus data stays materially ambiguous, so the bytes stay unknown, not forced.
- **What would reopen it:**
  - a vector, pointer or indexed reader reaching $C1C4;
  - a referenced `cli;rti` (or cli-prefixed IRQ) twin;
  - an external build or prototype artefact showing IRQ = $C1C4.

  No runtime test can discriminate: an absent fetch proves nothing, and an artificial fetch does not prove intended
  code.

## Recommendation

**Terminal incomplete.** 262158/262160 bytes are classified, with 2 unknown at $C1C4-$C1C5 (L-013 blocked, review
above). No ready proposal or credible method remains.

Final editorial audit and byte-identical verification stay separate gates. The commentary handoff reports that
editorial audit as pending.
