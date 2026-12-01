# Round 2 - disassembly handoff (pass-002)

Status: **incomplete** (easy-gain exhaustion; 9 bytes unknown). Input: pass-001 state (sha 0542e7bc..., identical to maps/pass-001.json)
+ round-01 redirect leads. Work files: analysis/disasm/r02/ (apply_r02.py = exact map edits, verify_gaps.py + gap-check.json =
independent reference/fetch check, leads-before.json).

## Scope
Verified and applied ready leads L007, L008, L009, L011 in full and L010 in part. No baseline/init re-run; all pass-001
classifications preserved except the two evidence-backed Data->Code corrections and the split-out table labels below.
Map edits were composed from analysis/state.json by apply_r02.py and imported with map.load (validated), then map.validate,
map.save analysis/state.json, map.export maps/current.json.

## Checkpoint / verification
`python3 run.py checkpoint pass-002` -> ok=true, byte_identical=true; map maps/pass-002.json (sha256 a862f9f8b3ceab11...),
generated/pass-002 (diagnostics.json empty), report analysis/pass-002-verification.json.

**ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).** (exact 99.9966%; rounding does not mean complete)

| Section | Code | Data | Unknown |
|---|---|---|---|
| Header | 0 | 16 | 0 |
| PRG 16K bank 0 | 3840 | 12543 | 1 |
| PRG 16K bank 1 | 5691 | 10693 | 0 |
| PRG 16K bank 2 | 3355 | 13029 | 0 |
| PRG 16K bank 3 | 2804 | 13580 | 0 |
| PRG 16K bank 4 | 13763 | 2615 | 6 |
| PRG 16K bank 5 | 153 | 16231 | 0 |
| PRG 16K bank 6 | 2141 | 14242 | 1 |
| PRG 16K bank 7 | 13075 | 3308 | 1 |
| CHR ROM | 0 | 131072 | 0 |
| Total | 44822 | 217329 | 9 |

Delta vs pass-001: code +232 (204 from unknown + 28 corrected Data->Code), data +6754 net, unknown 6995 -> 9.

## Remaining unknown ranges (exact, physical)
- 0x001EA (bank 0 $81DA, 1 B, lone $60 after rts)
- 0x12DCF-0x12DD1 (bank 4 $ADBF-$ADC1, `jmp $C206` after rts)
- 0x12E16-0x12E18 (bank 4 $AE06-$AE08, `jmp $C206` after rts)
- 0x184DC (bank 6 $84CC, 1 B, lone $60 after rts $84CB)
- 0x1EF1D (bank 7 $EF0D, 1 B, lone $60 after `jmp $EFA8`)

## Leads
- **L007 consumed/verified.** Tables re-read from ROM: pattern $80-$8B ($881F/$882B) -> ...$84=$85F8, $8A=$8714; order F0-F5 ($8837/$883D)
  -> F5=$8430; DMC F0-F3 ($8843/$8847) -> F3=$88EA; dispatcher `lda $879F,x` at $8366 with X = command byte. Code: $8430 (29 B, Observed
  in r01 artificial scenario), $85F8 (6 B Static), $8714 (9 B, was Data), $88EA (19 B, was Data, Observed artificial). Data splits:
  NotePeriodTable $871D-$874A (incl. unknown $874A), labelled PatternCmdAddrLo/Hi, OrderCmdAddrLo/Hi, DmcCmdAddrLo/Hi, $884B (4 B),
  $88FD-$8931 (DMC/SFX pointer tables).
- **L008 consumed/verified.** music.py re-run: all 20 music gaps covered, 0 code overlap; annotated Data Static with structure names.
- **L009 consumed/verified** as Static code, reachability unknown: $8077-$809E (StopSoundEffect shape, mirrors $8026) and wrapper
  $ED96-$EDA9 (only `jsr $8077` in ROM; far-call template). conf 0.8.
- **L010 consumed (partial).** Accepted Static code (conf 0.7, no caller): b0 $8093-$809F, b4 $88E1-$88F1, $8A2A-$8A3F, $B07E-$B0B6
  (+ data table $B0B7-$B0BA). Rejected: the two 3-byte `jmp $C206` stubs (single unreferenced instruction; left unknown, not data).
- **L011 consumed/verified.** verify_gaps.py decoded every Code region with its bank view: 0 control-flow targets and 0 observed opcode
  fetches in any pass-001 gap; 56 gaps are read by indexed loads. Manual hex review of the most decode-plausible gaps (story text,
  tile/attribute rows, pointer lists, $60-filled tile rows) found no code. All annotated Data Static (conf 0.8).
- **L012 produced (low):** review of the 9 residual bytes (pointer/RTS-trick words: none found for $81D9/$81DA, $84CB/$84CC, $ADBE/$AE05
  hits are inside unrelated code/data; $EF0D word hits are `ora $03EF`-style operand coincidences).
- L005 unchanged (partially-visited); L004 ready (labels only).

## Scenarios
No new gameplay run: the residual bytes are unreferenced and cannot be decided by execution coverage, so normal-gameplay scenarios
would not yield substantial gains. Consistency check: all 823 artificial boss instruction starts (r01 newcov-boss49..52.json) lie inside
existing Code regions (not merged into observed-contexts.json because they are artificial). Unvisited checklist unchanged
(natural boss arenas, mask mechanic, 2P alternation).

## Rejection review (residuals)
Claim: 9 bytes are code (or data). Evidence: each follows an rts/jmp and precedes a known region; no branch, jsr/jmp, pointer or
RTS-trick word references them; no observed fetch. This rules out a known entry path but not padding or dead code. Strongest competing
interpretation: assembler leftovers/padding (data). A single unreferenced opcode lacks the structure the policy requires for either role;
the revised test is an indirect-reference search (L012). Remaining reason: no discriminating constraint.

## Deferred
- Commentary: name/describe new code (StopSoundEffect, wrapper, object phase setters, delay loop) and new tables; L004 labelling.
- Gameplay: natural boss arenas / mask (coverage only).

## Toolkit
No new toolkit issues found in this pass. Existing NES-001..003 unchanged (analysis/toolkit-issues.md). Note: code regions with views were
composed as internal JSON and imported via map.load because map.annotate has no view/context parameter (same method as pass-001).
