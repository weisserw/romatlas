# Investigation ledger

## Round 1 disassembly pass-001 (checkpoint pass-001)

ROM classification: 99.98% (65541 / 65552 bytes classified; 11 bytes unknown).
Per bank: header 16 data; PRG0 4019 code / 4169 data / 4 unknown; PRG1 6190 / 1996 / 6; PRG2 6730 / 1462 / 0; PRG3 1878 / 6313 / 1; CHR0-3 32768 data.
Verification: map.validate ok; checkpoint pass-001 byte_identical=true (analysis/pass-001-verification.json).

### Reviewed regions
- Code: recursive descent from vectors + jump tables + observed NMI-hook edges + inspected helpers (see progress.md). Indirect jumps: $9249 jmp ($0533) NMI hook (values from ScreenDescriptors $babd bytes 6/7: $9ed7,$9eef,$ab90,$af64 — all observed and classified); six split tables at $a743,$b23f,$c87f,$d090,$e561,$e8e6 fully enumerated (counts from table adjacency / and-masks), all targets decode as code.
- Data: named tables (JT lo/hi, ScreenDesc*, FloorScriptPtr*, NextFloorTable, HexDigitTiles, JoypadBitMasks, ChrBankValues, SoundPtrTable_8072, CpuVectors), text records, sound data $8394-$90ab, level/room data $ed18-$fff9, CHR banks. Large blocks are generic Data: consumers only partially identified (L-004).

### Remaining unknowns (11 bytes) and why
- $93d7 (1): $20 between record table $939a (… $ff) and RandomShift $93d8; table record length unknown, so table-vs-orphan undecided (L-002).
- $964f (1): RTS directly after `jmp $96a3`, unreferenced (L-002).
- $9bf3-$9bf4 (2): two RTS after RTS at $9bf2, before HexDigitTiles (L-001).
- $b345-$b347, $b495-$b497 (6): `jmp $b0c6` copies immediately before JT_B23F handler targets, not table targets (L-003).
- $e7c0 (1): INY after `jmp $e7c5`, unreferenced (L-002).
Bare unreferenced return/jump opcodes lack sufficient structure under evidence-policy.md; left unknown.

### Lead outcomes
- No prior leads. New leads L-001..L-005 in analysis/leads.json.

## Round 2 disassembly pass-002 (checkpoint pass-002)

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).
Per bank: header 16 data; PRG0 4019 code / 4170 data / 3 unknown; PRG1 6196 / 1996 / 0; PRG2 6730 / 1462 / 0; PRG3 1878 / 6313 / 1; CHR0-3 32768 data.
Verification: map.validate ok; checkpoint pass-002 byte_identical=true (analysis/pass-002-verification.json).

### Lead outcomes
- L-002 verified: $93d7 (phys 5095) = button byte of final DemoInputScript pair (pair-aligned consumer, $93d6 duration, $93d8 code). Final-pair reachability not observed.
- L-003 verified: $b345/$b495 (phys 13141, 13477) duplicate `jmp RoomFrameTail` Code/Static. Structural evidence: exact gap decode, identical preceding jmp, no word/rts-1 pointers (analysis/pass-002/l003_verify.py), no data format. Reachability: unresolved, not claimed dead.
- L-010..L-013 verified: exact sub-region splits per analysis/redirect/r1-a1/split_proposal.json. Discrepancy noted: r1-a1 anim_extent.py as saved (+5 terminators) does not reproduce anim_extent.txt; independent consumer-derived re-check analysis/pass-002/anim_verify.py confirms the tiling (mismatches []).

### Remaining unknowns (4 bytes)
- $964f (1), $9bf3-$9bf4 (2), $e7c0 (1): unchanged; rejection review in analysis/handoffs/round-1-redirect.md stands (no new evidence this pass).

## Round 3 disassembly pass-003 (2026-12-01)

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).
(Rounded; 3 unknown bytes remain, status incomplete.)
Per bank: header 16 data; PRG0 4019 code / 4170 data / 3 unknown; PRG1 6196 / 1996 / 0; PRG2 6730 / 1462 / 0; PRG3 1879 / 6313 / 0; CHR0-3 32768 data.
Verification: map.validate ok; checkpoint pass-003 byte_identical=true (analysis/pass-003-verification.json, map sha256 bb8f758d...924e).

### Lead outcomes
- L-014 verified: sound_extent.py re-run (0 errors/overlaps, exact tiling; gaps = instrument records 27-28 inside SoundInstruments and $90ab generic). Region phys 932+3352 replaced by 15 Data/Static regions. 0 byte change.
- L-015 verified (independent review): structural Code/Static for $e7c0 `iny`. Constraints combined: (1) 3-byte piece format (L-011 tiling); (2) exact skip count from the dy byte = $e7c0 + @skipPiece, X test uses 1; (3) SprBaseYHi computed twice, never read (ybhi_refs.py) - missing Y-hi test; (4) no fill role for $c8; dense code neighbours. Reachability: unresolved, no reference (idiom_scan.py); not claimed dead.

### Remaining unknowns (3 bytes)
- $964f (L-016), $9bf3-$9bf4 (L-001): bare unreferenced `rts` opcodes; rejection review in analysis/handoffs/round-2-redirect.md stands (no orphaned-state/format constraint as for $e7c0).

## Round 4 disassembly pass-004 (2026-12-01)

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).
(Rounded; 2 unknown bytes remain, status incomplete.)
Per bank: header 16 data; PRG0 4020 code (3512 Obs / 508 Static) / 4170 data / 2 unknown; PRG1 6196 / 1996 / 0; PRG2 6730 / 1462 / 0; PRG3 1879 / 6313 / 0; CHR0-3 32768 data.
Verification: map.validate ok; checkpoint pass-004 byte_identical=true (analysis/pass-004-verification.json, map sha256 2df7962b...6281, 582 regions).

### Lead outcomes
- L-016 verified (independent review): $964f (phys 5727) `rts` Code/Static, region id 589, PRG ctx [0,1,2,3]. Re-ran r3-a1 span_scan/ptr_recheck/layout_scan with unchanged results; own byte check (jmp $96a3 at $964c, $60, @byFrame $9650; beq at $963b targets $9650). Decisive combination: byte is inside DrawHudStatus's own local branch extent (unique in PRG), no inline-data idiom anywhere in ROM, no fill/alignment/pointer role. Reachability unresolved (not Observed, not dead). Script analysis/pass-004/apply_pass004.py.
- L-001 rejected (independent review): $9bf3-$9bf4 stay unknown. Data-role negatives confirmed (HexDigitTiles anchored at $9bf5 by digit-0 tile $1b = QueueTwoDigits base; forward-only consumers; no reference; not fill), but these do not give positive code structure; bytes are outside any routine extent at a code/table boundary, rts;rts unprecedented in accepted code, and the ROM has orphan non-code boundary bytes ($90ab, $ffb5). Code vs orphan non-code remains materially ambiguous (evidence-policy: unreferenced return opcode insufficient on its own).

### Remaining unknowns (2 bytes)
- $9bf3-$9bf4 (phys 7171-7172, L-001): rejection review in analysis/leads.json (L-001 attempts, pass-004) and analysis/handoffs/round-4-disassembly.md.

## Pass-005 (2026-12-01): user-authorized Manual fallback, NOT evidence-backed

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). **Evidence-backed: 65550 / 65552.**
- $9bf3-$9bf4 (physical 7171-7172, region 590, ResidualBytes_9BF3) is generic Data with **unknown meaning** and Manual
  provenance (confidence 0.0). The user explicitly authorized this as a batch-only fallback for at most 10 residual bytes.
  It is not observed and not statically proven data. The L-001 ambiguity is unchanged: duplicate-RTS code versus orphan
  leftover was never decided by evidence. The L-001 rejection and the round-4 terminal review stay valid as historical
  evidence. No semantics are claimed.
- Checkpoint pass-005: maps/pass-005.json (sha256 4af27ccc...3f70), analysis/pass-005-verification.json ok/byte_identical.
  Script analysis/pass-005/apply_pass005.py.
