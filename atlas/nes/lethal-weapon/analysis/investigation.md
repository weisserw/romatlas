# Investigation ledger

## Round 1 disassembly - classification review
Map builder: tools/annotate.py (roots.py + static_trace.py + dis6502.py); rerun with --apply to rebuild.

Checks made on the whole map (scripts were scratch; results recorded here):
- Regions tile 0..262160 with no gap or overlap; no instruction crosses a region end. The only code region that
  does not end in RTS/RTI/JMP before data is Main (BNE at $C042, unconditional because A=1).
- All handler/pointer tables (player 50, enemy 230 with 64 zero slots, objects 12, pickups 10, attacks 5x5,
  script handlers 1042, states 13, screens 10, sound commands 6, instruments 22, songs 50, phrases 84,
  SFX 24/15, animations 169) have equal lo/hi lengths and every nonzero target is a decoded
  instruction start or lies in its named data block. This independently supports table lengths.
- 239 metasprite tile blocks sized by MetaspriteSize tile $8000-$8F5F exactly (no gap/overlap).
- Data scan for hidden code: every data region searched for JSR/JMP to the 93 known call targets and for PPU/APU
  register accesses; two chance hits only (L1S2_MetaTL, Script_Delay).
- Seven bank reset stubs and their vectors are byte-identical ($78 EE F4 BF 4C 9A FA + 3x $BFF3).
- StaleDup copies: 29+37x4 bytes compare equal to the live helpers. $FC02 lacks its head.
- Zero tails and the $EA fill are uniform, except the bank 6 tail (corrected, below).
- CHR banks 0-28 render as tile art. 29/30 are high-entropy with long matches to PRG; 31 blank.

Corrections made
- Bank6_ZeroTail was wrongly called uniform $00 / Padding. It is 65 bytes of $00/$FF in a 16-byte pattern;
  now Data "Bank6_TailResidue".
- Reset, NmiEntry and the MMC1 helper entries got their own regions and labels.
- StaleResidue1, StaleDup_SetCtrl and FixedBank_NopFill evidence text made exact.
- Fetch coverage text was unsupported at interruption (no saved file); now generated from
  evidence/coverage.json.

No range was judged materially ambiguous between code and data. Unreferenced code is
labelled *Unreferenced / StaleDup_* with "no caller found": a structural, not a reachability, claim.

## Open questions (semantics/reachability only)
Q1 Do any of the ten *Unreferenced routines have a caller outside the static trace?
Q2 Is AttackB (table $CF60) selected anywhere? Its consumer was not found.
Q3 Meaning of $D80E (00 00 00 01 02 03 04 05), Script_Arg11 ($83) and Bank6_TailResidue.
Q4 StaleMap3 / StaleMapResidueA (bank 3): which older screen or stage did they serve?

## Round 1 redirect (analysis/redirect/round-01/findings.md)
Q4-Q10 answered, Q1-Q3 exhausted. Main find: CHR banks 29-30 are $D000-$EFFF of an older build of bank 7, usable
as a second witness (tools/oldbuild.py). Corrections to earlier entries, which stay above as history:
- StaleTextPtrs has nine pointers, not ten; the text starts at $B3D6 (lead C1).
- Bank6_TailResidue is residue of the script range arrays, not a 16-byte pattern.
- Q4: the stale bank 3 map is a draft of the gardens stage. Q5: enemy grenades are the source of type 4.

## Round 2 disassembly - lead C1 and evidence corrections
Checks: tools/verify_round02.py, output analysis/evidence/round-02-byte-checks.log. Own byte comparisons, not the redirect scripts.
- C1 verified. With eight or ten pointers some targets fall outside the text; with nine, all nine are exactly the
  string starts. $B3D5 matches the live EmptyText in place and form. That it served as an empty caption is an inference.
- StaleMapResidueA equals the last 1498 bytes of StaleMap3. StaleMap3 equals L2S2_Map in 1201 of 3120 cells (next 370).
- Bank6_TailResidue: last 30 entries of the last script array, its last 15 twice, five zeros. This replaces "16-byte pattern".
- NibbleTableResidue: last 39 then last 24 bytes of the high-nibble table.
- $D80E equals max(0, n-2). Its role is still an inference, so the label and "no consumer found" stay.
- CHR 29/30: base $D000 gives 54 of 80 JSR targets after RTS/JMP, next-best base 6. CHR 21 and 22 equal CHR 20.
  The old "2076 matching bytes, $D2FE..$F1BD" text was replaced; a rerun of a similar run count gives 2089, method dependent.
- Coverage: the 263 redirect offsets do not overlap the earlier set, are all mapped instruction starts, and are all
  marked artificial in the live daemon. They were merged into `offsets` only; `natural_offsets` is unchanged. `sources` records this.
- The "Observed" provenance of 12 more code regions rests on those artificial fetches; it does not claim natural reachability.

## Round 2 redirect (analysis/redirect/round-02/findings.md)
- DrawMetasprite's lost carry is real and reached in play: only picture $24, Riggs falling into a pit with the gun; hardly visible.
- A last-life death in a pit advances GameState twice. In one of 20 phases it becomes 13, past the handler table, and the game hangs.
  Reproduced with controller input only. Ordinary defeats skip the fade but are safe.
- Both volume envelopes send stage 2 to the release code. `jmp @sustain` at $8692 cannot be reached; it stays code as part of its routine.
- Script records cannot stall and never spawn a boss, bomb or captor with all slots full.
- Seven commentary statements are wrong and four need an addition (handoff.md section 2). No classification change.
