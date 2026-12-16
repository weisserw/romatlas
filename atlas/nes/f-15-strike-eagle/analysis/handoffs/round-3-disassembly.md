# Round 3 disassembly handoff (pass-003)

## Scope
One disassembly pass consuming ready lead L009 (analysis/handoffs/round-2-redirect.md). Input pass-002; analysis/state.json
restored with map.load, all classifications preserved (backup scratch/pass003/state.pass-002.backup.json). No emulator
replay: saved r2-a evidence (analysis/redirect/r2-a/) was independently re-checked and reused. No gameplay this pass
(coordinator: do not repeat prior gameplay; no concrete new easy gain identified). Scripts: scratch/pass003/apply.py, edits.json.

## Checkpoint and verification
- Checkpoint pass-003: maps/pass-003.json (sha256 b9c0394caad2c687aa4eb305113884ebf735ab9ac98b0e722812d65969ecec45),
  generated/pass-003, analysis/pass-003-verification.json: ok true, byte_identical true.
- map.validate ok (store and maps/current.json); analysis.unknown total 0; 983 regions (unchanged); state == maps/current.json.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

Byte kinds unchanged: Code 36483, Data 225677, Image 262144. Provenance: Code/Observed 24712 (was 24550), Code/Static 11771
(was 11933), Data/Observed 320 (new: DmcSampleA), Data/Static 225357. Project remains **incomplete** (static-only code,
generic data formats, commentary/editorial gates).

## Per-bank summary (bytes)
| Bank | Classified | Unknown |
|---|---|---|
| CHR00-31 | Image 262144 | 0 |
| PRG00 | Data/Static 8192 | 0 |
| PRG01 | Code/Observed 4738, Code/Static 3378, Data/Static 76 | 0 |
| PRG02 | Data/Static 8192 | 0 |
| PRG03 | Code/Observed 2582, Code/Static 1747, Data/Static 3863 | 0 |
| PRG04 | Data/Static 8192 | 0 |
| PRG05 | Code/Observed 1275, Code/Static 328, Data/Static 6589 | 0 |
| PRG06 | Data/Static 8192 | 0 |
| PRG07 | Code/Observed 87, Data/Static 8105 | 0 |
| PRG08 | Data/Static 11244 | 0 |
| PRG09 | Data/Static 5140 | 0 |
| PRG10 | Data/Static 11322 | 0 |
| PRG11 | Data/Static 5062 | 0 |
| PRG12 | Data/Static 14126 | 0 |
| PRG13 | Data/Static 2258 | 0 |
| PRG14 | Data/Static 8192 | 0 |
| PRG15 | Data/Static 8192 | 0 |
| PRG16 | Code/Observed 118, Code/Static 710, Data/Static 7364 | 0 |
| PRG17 | Code/Observed 1746, Code/Static 1248, Data/Static 5198 | 0 |
| PRG18 | Code/Observed 5351, Code/Static 2352, Data/Static 489 | 0 |
| PRG19 | Data/Static 8192 | 0 |
| PRG20 | Data/Static 8192 | 0 |
| PRG21 | Data/Static 8192 | 0 |
| PRG22 | Data/Static 8192 | 0 |
| PRG23 | Data/Static 8192 | 0 |
| PRG24 | Data/Static 8192 | 0 |
| PRG25 | Data/Static 8192 | 0 |
| PRG26 | Data/Static 11380 | 0 |
| PRG27 | Data/Static 5004 | 0 |
| PRG28 | Data/Static 11640 | 0 |
| PRG29 | Data/Static 4744 | 0 |
| PRG30 | Code/Observed 3738, Code/Static 1485, Data/Observed 320, Data/Static 2650 | 0 |
| PRG31 | Code/Observed 5077, Code/Static 523, Data/Static 2591 | 0 |
| header | Data/Static 16 | 0 |

## Changed regions (no boundary, kind or label changes)
- Static -> Observed (NATURAL take-off run, no RAM patches, prg_banks [18,17,30,31]): ids 446 17:$B857(19), 448 17:$B873(19),
  450 17:$B88D(19), 452 17:$B8A5(19), 454 17:$B8BB(29), 455 17:$B8D8(11), 608 18:$9B1E(46) = **162 bytes** (the r2-a summary
  said 118; the per-region lengths sum to 162).
- Partial natural counts recorded, still Static: 445 17:$B6DB (139/140, $B6E3 unfetched), 456 17:$B8E3 (21/23, $B90A/$B90C).
- 119/121/122/123 (1:$B373/$B3A0/$B3B9/$B3D2): confidence 0.75 -> 0.9, evidence = PanelEventHandlers RTS table 1:$B3D5
  (words $B3D1,$B3D1,$B372,$B340,$B316,$B3B8,$B39F,$B39C re-read from ROM).
- 430 17:$B462, 490 17:$BE6B, 704 30:$CB25: consumer-anchoring evidence added (bank-25 palettes $B510-$B56F with backdrop
  ramp $0F,$02,$03,$13,$22,$31; $016E has no store in PRG; $D335-$D33E stream only built by CB25). Still Static, conf 0.75, no caller.
- 639 DmcSampleA (30:$C000, 320 bytes): Data Static -> **Observed** (721 consecutive natural dmc_dma reads $C000-$C2D0, bank 30
  at $C000; the trace also shows a 68-read restart $C000-$C043). 982 DmcSampleB: note that its first 401 bytes were read as
  sample A's tail; sample B itself still static. 630 (bank 25): palette note added.

## Lead outcomes
- L009: verified (map part applied). Commentary part pending -> commentary phase.
- L003/L004/L005: open, untouched (no new evidence).

## Deferred to commentary (from L009)
- Rename/re-header 17:$B462 (PromotionPaletteStep -> neutral, e.g. FadePaletteStep_B510; palettes are bank 25, not bank 17).
- FixedTextA-D = boarding-ladder retraction frames (script frames $10-$14, canopy at $15); held A/B/Select/Start skips animation.
- Displayed score = stored value x10000 ("0000" suffix).
- HorizonArtBank4: records 9,10,14-16,20-22 select bank 4 (not 14-22); reads traced in r2-a.
- DmcSampleA runtime-confirmed; Debrief_ShowNumber and SndCmd CB25 vestigial.

## Unresolved
- 11771 bytes of Code/Static (incl. callerless 17:$B462, 17:$BE6B, 30:$CB25; 3:$A292 entry). DmcSampleB extent runtime-unverified.
- Generic data formats in banks 6, 14, 15, 19-25 and bank-16 tables (L003-L005).

## Toolkit
No new issues; TK-001..TK-004 unchanged (analysis/toolkit-issues.md).
