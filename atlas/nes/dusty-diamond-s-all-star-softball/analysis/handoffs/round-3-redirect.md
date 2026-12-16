# Round 3 redirect handoff (attempt analysis/redirect/r3-c5)

- Input checkpoint: pass-003 (maps/current.json), commentary round 3 complete (audit ok).
  ROM classification 100.00% (262160 / 262160; 0 unknown). Redirect changed only research/lead
  records (analysis/leads.json, investigation.md, progress.md, this file, r3-c5/). Map, state,
  source, commentary, ROM and toolkit untouched; no server started. r1-a7/r2-b3 untouched.
- Proposed: 1 correction (L-019, 60 B Data->Code) + 2 Data->Data role/extent refinements
  (L-020, L-021; 0 classification bytes). Accepted bytes: none yet (disassembly review pending).

## Methods (all static, read-only; scripts + outputs in analysis/redirect/r3-c5/)
- codescan.py: every non-Code PRG region, every start offset; linear official-opcode decode
  (no BRK/unofficial) that either ends exactly at the region end on an accepted Code
  instruction start (fall-through) or terminates in rts/rti/jmp; all branch/jsr/jmp targets
  must be accepted Code instruction starts or own instruction starts (bank-aware: same 16K bank
  or fixed bank); >=5 instructions and >=1 integration (target into code or fall-through).
  Variants: _relaxed (1 bad target allowed, RAM-only operands), _islands (rts-terminated
  islands, >=8 instr, RAM-only), _small (>=2 instr, whole region). 7 distinct candidates total.
- blockrefs.py: word / #lo,#hi / abs-operand references into bank 0 $B24A and bank 1 $BAD4.
- pitchgraph.py: DrawBattery pitcher sprite graph tiling proof.

## Ready leads (details/recipes in analysis/leads.json)
| Lead | Range (phys) | Bank ctx | Proposal |
|---|---|---|---|
| L-019 (high) | 0x16E72+60 ($AE62-$AE9D), region 1469 | [10,11,14,15] | Data->Code Static 0.85, reachability unknown (unreferenced; skipped by jmp $AE5F) |
| L-020 (low) | 0x721F+140 PitcherSpriteTable ($B20F); 0x72AB-0x7F58 PitcherSpriteData (tail of 1404 + 1587 + 1405) | [2,3,14,15] | Data->Data relabel; reader DrawBattery |
| L-021 (low) | 0x3013+1024 FieldSelectNametable ($B003); 0x3413+1024 DraftNametable ($B403) (1375 tail + 1585 + 1376 head) | [0,1,14,15] | Data->Data relabel; reader CopyNametable1K |

- L-019 evidence: 32 official instructions decode contiguously 0x16E72-0x16EAD and the last
  (lda #$00) falls through onto accepted Observed instruction start $AE9E; the 3 exit branches all
  hit $AE9E, the other 4 hit own starts ($AE76, $AE97, $AE7A, $AE7C); all operands RAM (Temp0 pointer,
  Temp3, Random, EveningSky). Contract matches live code: "$0F + EveningSky -> SpecialPlayerId"
  as in LoadRunnerFromVisitors/Home (fixed bank). No data reader / pointer / immediate pair /
  abs operand addresses $AE62-$AE9D. Note: the commentary's "branch to the tax at $AEA2" is wrong;
  all exits go to $AE9E (sta SpecialPlayerId). Phase 1's "no terminated run" reason is explained
  by the fall-through. Structural role = code; reachability not claimed (probably unreachable).
- L-020: $B20F table = 70 words (PitcherId*2), ends exactly at its first target $B29B; pose word
  lists + 8-byte DrawBigSprite records tile $B29B-$BF48 with 0 uncovered bytes; last record ends
  at $BF48 before code $BF49.
- L-021: CopyNametable1K copies exactly 4 x 256 bytes; field-select source $B003 -> ends $B402,
  next byte is BuildDraftScreen_Ptr1 ($B403, also 1 KiB). Last 64 bytes are attribute-like.

## Rejected (scan candidates; all have identified consumers or visibly table content)
- 0x05268+12 BounceFactorTable (tya/cpx #$98... = repeated values $98/$E0/$88; table by park).
- 0x049B8+16 CpuPitchStates (.word table; decode uses unofficial $89).
- 0x1D0EA+15 DigitTiles (sequential $90-$9A tile numbers).
- 0x00B40+20 PositionLetters (sequential $A0-$A9 tiles).
- 0x0486E+170 DeliverPitchData (sub-span = repeated asl/php small values 03..0a).
- 0x04A96+80 CpuPitchPlans (5-byte records; "jsr $8800/$8840" are record bytes).
- 0x1C207+4 TeamUniformColorsA/B (palette bytes, immediate-pointer consumer).
- 0x19A21+28 (ora ($xx,x) runs = $01-separated tile list) and 0x0A36B+21 ($55 attribute run):
  rts/rti "islands" from table bytes, no integration.

## Q3 (uncertainties affecting code/data)
- Uncertainty 1 -> L-019. Uncertainties 2/3 (*_Unref routines, 9 lone RTS): no new evidence;
  round-2 review (r2-b3 handoff) still holds; no reader appeared in this scan (L-013 history).
- Bank 2 $BFEF padding, other generic data: not affected.

## Compact rejection review
- Claim "$AE62 is data": decisive = exact fall-through/branch integration with accepted code,
  RAM-only operands, matching live contract, no data reader -> corrected (L-019).
- Claim "other data regions hide code": decisive = codescan outputs (7 candidates, each with a
  consumer or repetitive table pattern) -> none survive.
- Claim "$B24A/$BAD4 have no reader": decisive = CopyNametable1K length and DrawBattery table
  (blockrefs/pitchgraph) -> roles found; still data (no code question).
- No residual unknown bytes; no further revised test survives. Deferred: natural reachability of
  *_Unref / L-019 fragment (no caller exists; not a classification question); BattingView data
  0x3813+1856 (Temp4/5 consumer) layout - semantic only.

## Recommendation
One short disassembly round to apply L-019 (correction, 60 B) and, at the reviewer's discretion,
L-020/L-021 (typing only), then a commentary refresh of those regions (convert the $AE62
.incbin note to commented code; fix the $AEA2 statement; replace the two "reader not known"
notes) and final acceptance. If the coordinator skips typing, L-019 alone justifies the round.
