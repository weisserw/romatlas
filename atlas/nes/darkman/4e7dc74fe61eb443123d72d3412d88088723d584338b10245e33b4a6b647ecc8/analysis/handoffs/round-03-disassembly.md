# Round 3 - disassembly handoff (pass-003)

Status: **incomplete** (3 bytes unknown; ready leads exhausted). Input: analysis/state.json = maps/pass-002.json (sha a862f9f8...),
restored with map.load; no baseline re-run. Work files: analysis/disasm/r03/apply_r03.py (exact map edits with byte assertions;
output scratch/candidate-r03.json imported via map.load, then map.validate, map.save analysis/state.json, map.export maps/current.json).

## Scope
Verified and applied ready leads L013 (code, +6 B), L014 and L015 (role splits, 0 B). All other pass-002 regions are unchanged.
No gameplay run. Every remaining unknown byte is unreferenced and execution cannot decide its role. The derm stage-select route is
documented (analysis/gameplay.md), and the remaining unvisited milestones (natural boss arenas, mask, 2P) are coverage-only.

## Checkpoint / verification
`python3 run.py checkpoint pass-003` -> ok=true, byte_identical=true; map maps/pass-003.json (sha256 82d75c37985...780dd),
generated/pass-003 (diagnostics.json empty), report analysis/pass-003-verification.json. state.json == current.json == pass-003.json.

**ROM classification: 100.00% (262157 / 262160 bytes classified; 3 bytes unknown).** (exact 99.998856%; rounding does not mean complete)

| Section | Code | Data | Padding | Unknown |
|---|---|---|---|---|
| Header | 0 | 16 | 0 | 0 |
| PRG 16K bank 0 | 3840 | 12543 | 0 | 1 |
| PRG 16K bank 1 | 5691 | 10693 | 0 | 0 |
| PRG 16K bank 2 | 3355 | 13029 | 0 | 0 |
| PRG 16K bank 3 | 2804 | 13580 | 0 | 0 |
| PRG 16K bank 4 | 13769 | 2615 | 0 | 0 |
| PRG 16K bank 5 | 153 | 16231 | 0 | 0 |
| PRG 16K bank 6 | 2141 | 14242 | 0 | 1 |
| PRG 16K bank 7 | 13075 | 3247 | 61 | 1 |
| CHR ROM | 0 | 131072 | 0 | 0 |
| Total | 44828 | 217268 | 61 | 3 |

Delta vs pass-002: code +6 (from unknown), data -61 (moved to Padding), unknown 9 -> 3. Regions 1082.

## Remaining unknown bytes (exact, physical)
- 0x001EA (bank 0 $81DA, lone $60 after rts $81D9)
- 0x184DC (bank 6 $84CC, lone $60 after rts $84CB)
- 0x1EF1D (bank 7 $EF0D, lone $60 after `jmp $EFA8`)
These keep the r02 rejection review (analysis/handoffs/round-02-redirect.md; analysis/redirect/r02/residual-review.md B). No new
evidence appeared this pass, so they were not reopened.

## Leads
- **L013 consumed/verified.** Re-read: `4C 06 C2` at 0x12DCF and 0x12E16, each directly after an rts (0x12DCE/0x12E15, Observed code)
  and before Code ($ADC2 Observed / $AE09 Static). PRG has exactly 3 occurrences (0x12DBF, 0x12E06, 0x1F62A). $C206 (0x1C216) is an
  established Code region start. The type-9 comparison (0x12B68.. vs 0x12DB0..; 0x12BB2.. vs 0x12DFB..) confirms that the type-9
  boundaries are adjacent and the type-36 copy inserts the stub. Annotated Code, Static, conf 0.6, view $ADBF/$AE06 prg_banks [8,9,14,15].
  Reachability: no known entry. The stubs are not marked Observed and are not claimed dead.
- **L014 consumed/verified.** Entry 100 of pattern table $8D3F/$8DA4 is $A76A, the highest pointer. music-cover.json covers exactly
  $A6FB-$A78C (146 B, patterns 94 tail-100). $A78C = $80. An observed read at $A782 (stage14) supports this. $A78D-$BF5F has no
  observed reads. The 6245-B rule-A region was split into 0x1A70B/146 (music patterns) and 0x1A79D/6099 (generic data, unused fill).
- **L015 consumed/verified.** $88FD = [20 51] and $88FF = [DA E2] give $F680 with 513 B and $F880 with 1297 B. The 8 generic
  regions 0x1F653-0x1FF6F (including the L011 split points) were re-split into: Padding $F643-$F67F (61 B; DMC 64-byte alignment after
  rti $F642; content is $FF noise and not uniform), DpcmSample0 $F680-$F87F (512, label), DpcmSample1 $F880-$FD90 (1297, label), generic
  $FD91-$FE2C (156, an inferred unplayed continuation) and generic fill $FE2D-$FF5F (307).
- Unchanged: L004 (labels only) and L005 (partially-visited gameplay). No new leads.

## Notes for commentary
- New map labels `DpcmSample0`/`DpcmSample1` are on the sample regions. commentary/source already defines equates with those
  names (game.asm ~29636/29648). Reconcile them to avoid duplicate symbols.
- The region layout changed in bank 4 ($ADBF, $AE06: now code `jmp $C206`), bank 6 ($A6FB/$A78D split) and bank 7 ($F643-$FF5F).

## Toolkit
No new toolkit issues found. The Padding kind generated correctly (.incbin) and verified byte-identical. Existing NES-001..003 are
unchanged (analysis/toolkit-issues.md). The code views were imported via map.load because map.annotate has no view/context parameter
(same as earlier passes).
