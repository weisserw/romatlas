# Round 2 redirect handoff (attempt r2-a1)

Recommendation: **another round justified (ready leads: L-015, L-016, L-017, L-018, L-019).** L-015 and L-018
carry the main supported gain (254 B). L-016 and L-017 are lower-confidence judgement leads that the reviewer may
reject. L-019 is labels only.

- Input checkpoint: pass-003 + round-2 commentary (99.86%: 261799 / 262160 classified, 361 B unknown).
  Redirect changed no map, state, source or ROM; input/game.nes is unchanged.
- Research directory: analysis/redirect/r2-a1/. Round 1 r1-a1 is untouched.
  - proposals.json: per-range disposition of all 361 unknown bytes. It is the exact unknown ledger for pass-003.
  - checkcode.json: toolkit `analysis.decode` boundary and target check (configured binary, run via tools/rpcd.py).
  - copies.txt, samepos.txt, rtsidiom.txt, q5.txt, q6-frametables.txt, unknowns-pass003.txt: outputs of the
    read-only scripts in tools/.
- Proposed with exact bounds: **343 B** (L-015 209, L-016 77, L-017 12, L-018 45). **Retained unknown: 18 B.**
  Total 361.
- No runtime experiments. The questions were structural, and an artificial run proves neither intended code nor
  reachability. S-014 stays deferred (reason in analysis/scenarios.json).

## Method
The L-014 rejection was re-derived from primary bytes instead of being inherited. Its decisive evidence (the r1-a1
word/JSR/JMP search and the round-2 bank-aware refscan.py) rules out a known caller only; it says nothing about code
versus data. Each range was tested for:
- coherent decoding: the toolkit decode ends exactly at the range end and every target is a live instruction start;
- RAM and table contracts consistent with the live routines;
- identity with known routines or data (copies.py; samepos.py compares the same 16K offset in other banks);
- idioms already accepted in the classified map (rtsidiom.py).

## Ready leads (analysis/leads.json; bank context: fixed = prg_banks [.,.,30,31], bank n = [2n,2n+1,30,31])
| Lead | Ranges (16K bank, CPU) | Kind / conf | Rationale (details per row in proposals.json) | Bytes |
|---|---|---|---|---|
| L-015 | 15 $C78C-$C790 | code 0.7 | lda #0/sta Var3E/rts (same pair as $C1F3) | 5 |
| | 15 $D06A-$D07D | code 0.7 | four "lda #n / jmp AdvanceScript" ObjOp epilogues, the same idiom as the table-referenced handlers; placed between handlers $5D and $5E | 20 |
| | 15 $F8F0-$F918 | code 0.7 | SndPlayEffect: 4-byte records at SndZeroFill ($FB3B, its only reader) -> $06B0-$06B5 -> jsr SndPlayNote $F919. These are exactly the inputs SndPlayNote reads | 41 |
| | 15 $F985-$F9B3 | code 0.7 | older square case; same structure as the classified $F9B4/$F9CC/$F9E4 (array $06EB+n, priority vs $06B0, jsr $FA0D/$FA6C, rts/rts) | 47 |
| | 15 $F9FC-$FA0C | code 0.6 | delay loop + "lda #$0F / sta APU_STATUS / rts", both complete | 17 |
| | 12 $96F4-$9722 | code 0.7 + text | $96F4 "lda #10 / jsr ShowPicture / rts"; $96FA Text_* prologue (44 identical in classified code); text $9703-$971E "{AT 06 00}PRESS BUTTON TO RESTART"; $971F jsr EnableRendering/rts | 19 + 28 text |
| | 14 $9C87-$9CA6 | code 0.75 | block inside GatherBattleArmies that the code jumps over: same ZP temps, $0634, $058D,x; scans the 0-terminated $EF6A adjacency list; exits land on $9CC1 and fall through into $9CA7 | 32 |
| L-016 | 11 $B4A2-$B4AE; 13 $A2D0-$A2F1, $A2F3-$A2F6; 15 $F79A-$F7AD, $F875-$F87A | code 0.5 (optional) | aligned, complete stale copies of an older build. $A2DF-$A2F1 and $F79A-$F7AD are byte-identical to live code apart from the targets. $D3A7 and $CDF6 are mid-instruction targets in this build | 77 |
| L-017 | 15 $C4EC-$C4ED, $CE2F, $D1C4, $D390-$D391, $E3C6, $E599, $E59E, $E7C0; 11 $B4A0-$B4A1 | code 0.6/0.5 | the epilogue/stub idiom already classified as code: rts after jmp at $85D8, $9F34, $E59D, $E5AC; rts after rts at $F9CB/$F9E3/$F9FB; 1-byte routines $CE2D/$CE2E/$D1AE/$D1AF/$E598; clc/rts at $D299 | 12 |
| L-018 | 15 $D61C | data 0.8 | inside the picture-descriptor table cluster; Q-8: no selector reaches index 20 | 1 |
| | 15 $FFF6-$FFF9 | data 0.7 | 80 81 82 01 matches the same 16K offset in banks 10/12/14, inside classified shape-set tables; unofficial opcodes; follows the rts at $FFF5 | 4 |
| | 13 $A2F8-$A31F | data 0.7 | 8-byte bitplane-like rows, mostly unofficial opcodes; ends at ShapeSet14Tables | 40 |
| L-019 | frame tables (Q-6) | labels | static max frame matches the residue exactly for bank 11 $AEB8-$AEC1, $B2C7-$B2CB, $B3D2-$B3DB and bank 13 $9F3E-$9F48 | 0 |

Verification recipe: re-run `python3 analysis/redirect/r2-a1/tools/checkcode.py` with the server loaded from
state.json. The only notes it should report are:
- the P06b PrintInlineText successor;
- the L-016 invalid targets.

Then map.annotate the proposals.json rows (static provenance, listed confidence; record reachability as unclaimed),
validate, checkpoint.

## Questions
- **Q-5 (answered, no change).** Only JoustCheckHit reads $B03F-$B057 (q5.txt; no other operand and no #$B0
  pointer setup in bank-11 code). Box $B053 matches every lance-tip value except $FF. The $B058 box (x0 = x1 = $FF)
  can never match, and the following 5-byte groups have from > to, so $B058-$B07F are not satisfiable boxes. They
  remain generic data.
- **Q-6 (partly answered, L-019).** q6frames.py tracks the active frame table (object record, op $63). The static
  maximum is a lower bound: bank-14 $9598 has observed reads (r1-a1 evalcap.out) up to $95A3 beyond the static maximum 3.
- **Q-7 (decided).** See L-015/L-016/L-017 above.
- **Q-8 (answered).** The ShowPicture/LoadPictureChr selectors are:
  - immediates 0..$13;
  - SiegeCastlePicture values 9 and 8;
  - EventPicture values 2..4 or negative (skip).

  No picture 20 exists, so $D61C is data without a claimed 21st-entry role.

## Rejection review: 18 B retained unknown (proposals.json R01-R08)
- **Claim: lone $00 bytes are code (brk) or data.** Covers $B49F, and bank 13 $A2CF, $A2F2, $A2F7.
  - Decisive evidence: no reader (refscan.py). There is no precedent in the classified map of a 1-byte data
    separator between code regions (checked), and a brk in this engine has no handler role.
  - What it rules out: nothing about the role.
  - Strongest competing reading: assembler separator or fill.
  - Remaining reason: neither code nor data is supported beyond the byte itself. The $A2F7 seam also sets the
    exact code/data boundary of P09.
- **Claim: $F799 is code.** It is the high operand byte ($C0) of a stale `jsr $C09E` (copies.txt: $F799-$F7AC =
  $F7DC-$F7EF). Any decode starting at $F799 is wrong (cpy #$48), and it has no data role. Retained; the aligned
  rest is L-016.
- **Claim: $F7ED-$F7EF and $F87B-$F87F are code.** Each decodes as complete instructions (jsr $C08F; lda #2 /
  jsr $A265) but has no terminator. Execution would fall into InstrumentTable or the $FF fill. A code
  classification would assert a fall-through into data, which conflicts with the map, so they are retained.
- **Claim: $F870-$F874 is code.** "06 8d fd ff 60" has no alignment that is consistent with neighbouring code
  (it is preceded by InstrumentTable data). It could be read as a stale tail, but the bounds of any instruction
  are unknown. Retained; the WaitVBlank copy after it is L-016.
- Revised test that would change these: a matching older-build image (none in ROM; copies.py) or a reader. Neither
  is available, so the bytes stay unknown with honest limits.

## Deferred avenues
- S-014 rescue run: no unknown byte lies on that path, and it would only add Observed provenance.
- Gameplay for L-015/L-016 reachability: no caller exists, so play cannot fetch these ranges. An artificial jump
  would prove neither intended code nor reachability.
- Exact per-table frame extents for the bank-14 tables: the static walker under-approximates (missing contexts are
  likely spawn/event-table frame-table inheritance). This affects labels only.

## Toolkit
No new toolkit issues found in this phase. TI-001..TI-004 are unchanged (analysis/toolkit-issues.md).
