# Round 2 - redirect handoff (attempt r02)

Input: checkpoint pass-002 (maps/pass-002.json = maps/current.json, sha a862f9f8...), 262151/262160 classified, 9 unknown.
Commentary handoff: analysis/handoffs/round-02-commentary.md. No map/state/source changes (research and lead records only).
Research: analysis/redirect/r02/ (residual.py, convention.py, cf_into_data.py, fallthrough.py, ruleA_calls.py, derm.py,
residual-review.md, tails.md, *.json results, captures/).

## Avenues and findings
1. **9 residual bytes (L012, Q4).** Re-ran the reference search over all region kinds (branch encodings +-130 B, absolute words,
   word-1, labelled split lo/hi pairs): none (residual-refs.json). Then split the claim (residual-review.md):
   - **Bank-4 `jmp SoftReset` stubs (0x12DCF-0x12DD1, 0x12E16-0x12E18).** The earlier rejection only tested reachability.
     Combined independent constraints for code-versus-data: the operand is exactly the entry of the fixed-bank routine
     SoftReset $C206; each gap fits exactly between established code; no consumer/indexed read (gap-check.json); and type 36 is an
     edited copy of the type-9 rope handler. Type 9 has its init/update and State0/State1 boundaries directly adjacent, and type 36
     carries the stub at exactly those two boundaries. The only other `4C 06 C2` in PRG is classified code ($F62A debug reset).
     The data alternative has no supporting constraint (not fill, not aligned, no reader). -> **L013 ready** (Code Static, conf 0.6,
     no known entry; not Observed, no reachability claim).
   - **Lone $60 bytes (0x001EA, 0x184DC, 0x1EF1D).** No copy correspondence (10-byte prefixes are unique). Convention scan of 20,559
     classified instructions (convention.json): all 15 `rts/jmp` -> `rts` pairs have a referenced second rts (shared @return
     labels). So the ROM never shows an unreferenced post-terminal rts that is proven code. No alignment ($81DB/$84CD/$EF0E). $60 is
     not this ROM's fill but is the blank tile code. -> retain unknown (rejection review below).
2. **Map consistency checks (relevant to the 79K rule-A data question).** cf_into_data.py: every branch/jsr/jmp target of all
   20,559 Code instructions and every jump-table target (jump-tables*.json) lands on a Code instruction start. 0 land in Data.
   fallthrough.py: 0 Code regions fall through into Data/Unknown. ruleA_calls.py: in 78,376 B of rule-A data, 0 legal sequences
   of 3 or more instructions reach a jsr/jmp to an established routine entry. The only such case is a lone `jsr $C000` triple in
   bank-7 spawn data. With r01 ruleA-scan (region heads), this is negative evidence: no targeted re-check remains with a credible
   prospect.
3. **Bank 6 $A6FB-$BF5F (Q2).** Music patterns 94 (tail) to 100 run to $A78C. Pattern 100 is the last pointer-table entry and ends
   with $80. Observed read $A782 (stage14). The rest ($A78D-$BF5F) is uninitialised dev-memory stripe fill up to
   the fixed ResetStub $BF60 -> **L014 ready** (role split, 0 B gain).
4. **Bank 7 tail (Q1, Q3).** $F643-$F67F is alignment padding before the 64-byte-aligned DpcmSample0. Samples are $F680-$F87F (+ shared
   byte) and $F880-$FD90. $FD91-$FE2C is a DPCM-like unplayed continuation. $FE2D-$FF5F is fill. Q3: the sample tables hold exactly 2
   entries (bounded by the SFX table $8901), so no third sample exists. -> **L015 ready** (role split, 0 B gain). Other bank tails
   show the same fill phenomenon. They are already data, so no lead (tails.md).
5. **Gameplay: derm stage-select cheat (runtime-confirmed, natural input).** HI SCORE + Right -> password grid -> `derm` -> stage
   menu (ARCADE/PHOTO lists, choice A-V) -> CONTINUE starts the chosen stage (tested 'd' -> Pauly photo stage; $04A6=3, no
   RAM patches). scenarios.json S-r02-derm-stage-select; gameplay.md; captures in r02/captures/.

## Ready leads (analysis/leads.json)
| ID | What | Expected effect |
|---|---|---|
| L013 | bank-4 $ADBF-$ADC1, $AE06-$AE08 `jmp SoftReset` stubs -> Code Static conf 0.6 (view prg_banks [8,9,14,15]) | +6 B code; unknown 9 -> 3 |
| L014 | bank-6 split: $A6FB-$A78C music patterns 94-100; $A78D-$BF5F unused fill | role refinement, 0 B |
| L015 | bank-7 tail split: padding $F643-$F67F, DpcmSample0/1, continuation, fill | role refinement, 0 B |
L012 consumed. L005 history updated (cheat route). L004 unchanged (labels).

## Rejected / deferred
- Lone rts bytes: rejected as code or data claims (below). They stay unknown.
- Padding kind for other bank tails: deferred. They are already data, the noisy fill pages blur the exact fill start, and the
  only gain would be labels.
- Natural boss arenas: the cheat now gives a natural start at the boss sections (stages 6/10/15/21). Reaching the section end still
  needs the walk that failed in r01 (pits). The boss code is already classified, so this would add coverage only. Deferred because
  the prospect is low.
- Mask mechanic / 2P alternation: semantic and coverage questions with no unknown bytes attached. The photo stages feed mask time
  (briefing text). Deferred to commentary.

## Compact rejection review (lone $60 bytes 0x001EA b0 $81DA, 0x184DC b6 $84CC, 0x1EF1D b7 $EF0D)
- Claim: each byte is code (a dead rts) or data.
- Decisive evidence: r02/residual-refs.json (no reference of any kind) and gap-check.json (no consumer, no fetch). This rules out a
  known entry and a known reader. It does not decide the role.
- Constraints considered together: the byte value (rts); the post-terminal position; the ROM idiom (convention.json: post-terminal
  rts occurs only as a referenced @return); fill/alignment conventions (absent); copy correspondence (absent, unique prefixes).
- Strongest competing interpretation: a stray data byte (for example blank tile $60) or leftover from deleted source.
- Result: only one observation is positive, a single opcode value. evidence-policy.md treats an unreferenced return opcode as
  insufficient on its own, and no second independent constraint exists. This differs from the jmp stubs, which have a target
  identity and a copy correspondence. A revised test would need a parallel routine copy, an assembler-convention source or a
  reference; none is available in this ROM. Keep unknown.

## Recommendation
**(a) Run another disassembly -> commentary -> redirect cycle** with ready leads L013 (byte gain: 9 -> 3 unknown) and L014/L015
(role refinements, same pass). If L013 is accepted, 3 bytes remain unknown with the sound rejection review above. Unless new
evidence appears, the next redirect should reuse this review and report terminal incomplete (3 B) rather than reopen it.

## Toolkit
No toolkit issues found in this redirect. analysis/toolkit-issues.md unchanged (NES-001..003).
