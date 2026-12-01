# Investigation ledger

## Round 1 disassembly (checkpoint pass-001)

Game: Cybernoid: The Fighting Machine (Acclaim 1989), mapper 3, PRG fixed ($8000-$FFFF = physical
PRG 8 KiB banks 0-3, context prg_banks [0,1,2,3]). Vectors: RESET $8000 (jmp $8006), NMI $8003
(jmp $8821), IRQ $0000.

### Code
- Static closure: analysis.discover_context (max_instructions 100000, use_observed) from $8000/$8003
  plus 20 indirect-jump table targets and 9 unreferenced fragments -> 7931 instructions, 18302 bytes,
  no overlaps; diagnostics only the 3 `jmp (zp)` dispatch sites ($F679, $FD8B, $FEF1), whose tables
  were decoded by hand (see below). Artefact: traces/round-01/discovery-disc4.json.
- Observed: 6877 unique opcode addresses (traces/round-01/coverage-offsets.json) over the scenarios in
  analysis/scenarios.json (many artificial RAM-warp states; Observed != natural reachability).
  Only 6 observed opcodes were outside first static closure ($FF84-$FF92, a dispatch target).
- Unreferenced fragments classified Static code (coherent, fill their gaps exactly, end in rts/jmp
  or fall into established code): $849B, $88F4, $8C4C, $8EB5, $9455, $94A5, $AB94, $B7E8-$B86E,
  $FC6B; plus dead branch $9DA9 (after `lda #0; beq`). Reachability unresolved.
- Checked for JSR-inline-data / pla-pla return discards and pha/pha/rts dispatch: none found.

### Data
- Indirect tables (exact extents from parallel lo/hi base spacing and adjacent established code):
  SoundCmdPtrLo/Hi $F73F/$F749 (10 entries, cmds $60+); Dispatch539 A $FD8E/$FD94 (6, index $0539),
  B $FEF4/$FEF9 (5, index $0539-1); NotePeriodLo/Hi $F753/$F7B3 (96 entries each, ends at $F813).
- All other PRG gaps: generic Data split at code-referenced start addresses (refs from abs/indexed
  operands). Bounded code-likeness scan (analysis/scripts/round-01/codescan.py: >=6 official-opcode
  instructions ending rts/rti/jmp with plausible operands) found only byte-pattern artefacts
  ($C445, $C64D, $D3B4, $DED6, $FA1F, $FA6B - repeated operand bytes, inspected and rejected as code).
- $FFBB-$FFF9: 63 x $00 padding; $FFFA-$FFFF vectors.
- Header (16 bytes) Data; CHR 4 x 8 KiB Image (PPU-only CHR ROM).

### Unknown (6 bytes) - lead L001
- $92E0-$92E2 (60 60 60 after jmp), $9E88 (60 after rts), $FC1E-$FC1F (60 60 after rts).
  Unreferenced RTS bytes: code vs fill ambiguous; not classified.

### Useful RAM (debugger-confirmed, see analysis/gameplay.md)
$0016 room (1..$4D), $00BD room-transition request, $06D5 lives tile ($F6+n), $0729 game-over
threshold, $06D8-$06DA time digits, $0734/$FB joypad, $07/$08 ship X/Y, $0539 dispatch index.

## Round 2 disassembly (pass-002)

- L005 verified/applied: $F2A7-$F2B2 (file 0x72B7-0x72C2) Data -> Code/Static, two routines
  `ldx #$13|#$14 / jsr PrintString $B794 / rts` (TextPtr 19 'MUSIC', 20 'SOUND EFFECTS', PPU $21A2;
  the only selectors of entries 19/20). Region ids 452 ($F2A7) and 497 ($F2AD). No caller known.
- L001 accepted after review: $92E0-$92E2, $9E88, $FC1E-$FC1F -> Code/Static (standalone rts,
  confidence 0.6), ids 498-500. Not Observed; reachability unresolved; not claimed dead. Review and
  reasoning: analysis/handoffs/round-02-disassembly.md. The round-1 "Unknown (6 bytes)" section above
  is superseded (record preserved).
- Unknown bytes: none. ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).
- No gameplay this pass (no unknown ranges remain; round-1/redirect scenario coverage reused).
