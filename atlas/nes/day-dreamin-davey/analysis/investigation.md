# Investigation ledger

## Round 1 disassembly (2026-12-01, checkpoint pass-002)

### Architecture facts established
- MMC1, PRG mode 3 for the whole run: the only MMC1 control write is `LDA #$1E; JSR $FFDC` in the reset stub (control writes found only at file 0x3ffd5 and the 15 per-bank stub copies). $C000-$FFFF = fixed 8K banks 30/31; $8000-$BFFF = 16K bank n -> 8K banks 2n/2n+1.
- `SetPRGBank` $E337 (cache $05AD, serial write to $E000); constant setters $E335 (#$0C), $E342 (#$0E), $C6EA (#$0D). CHR register writers $E362 ($C000) / $E376 ($A000).
- Reset: vector $BFB0 in every 16K bank (identical stub; bank 31 copy at $FFB0 calls $FFDC) -> JMP $C000 -> `MainInit` $C6EF -> `MainLoop` $C74E (waits on $05CF).
- NMI $C009 -> $C8CF: pushes regs, JMP ($0091) (RAM vector; observed targets $C042, $C7E9, $F60C, $FE66).
- `FixedJumpTable` $C000-$C047 (24 JMPs) used by banked code.
- Dispatch tables with bounded extents (Data + targets decoded as code): `GameModeDispatch` $C7B9 (24, index $4D clamped <$18), `Mode06Dispatch` $C952 (16, ends at first target $C972), `CommandDispatch` $E3F9 (125, index $34; ends where entry 124 targets $E4F3 right after the table), sound op tables $FAD3 (8) and $FD20 (4) (each ends at its first target).
- JMP vector tables at $8000 of 16K bank 12 (20 entries, 8K bank 24) and bank 14 (40 entries, bank 28). Fixed-bank trampolines `JSR <setter>; JMP $80xx` enter them.
- Joypad poll in bank 26 at $864A ($4016 strobe 1 then 2; 8 reads into $00, previous in $01).

### Methods and evidence
- Observed: 9,421 unique ROM instruction addresses from traced windows (scenarios.json): boot, title, menu, stage 1 (new game), stages 2-10, final, credits. Dump: traces/obs-round1.json.
- Static: tools/build_code.py (local hypothesis generator; toolkit static discovery is unusable here, TK-003). Rules: follow branches/JMP/JSR with explicit bank context; continue after JSR only for callees that provably do not reach mapper stores and do not pull the return address, or for constant bank setters (new bank propagated); indirect JMP, mapper stores from the switchable window, unofficial opcodes and data barriers stop. Overlapping static decodes are discarded. All code regions are validated by map.load/map.validate decoding with explicit views.
- Data: (a) header/CHR by iNES structure; (b) per-bank reset stub padding/vectors; (c) gaps whose first byte is the base of an absolute-indexed read from decoded code in the same effective bank, with no control-flow target inside, truncated before any 64-byte window that looks code-like (tools/build_data.py, analysis/round1/data_gaps.json); (d) $C088-$C6E9 block by inspection + indexed reads; (e) uniform runs >=32 identical bytes (non-instruction content).
- Code bytes: 29,151 (Observed 20,312; Static 8,839). Static code is not claimed reachable.

### Unresolved / rejected
- Banked JSR continuations to $8000-window callees not followed (L001). Indirect dispatch tables in banked code not bounded (L002). Fixed-bank fragments unreached (L003).
- Banks 0, 4, 6, 8, 14, 16, 18 (8K) fully unknown; most of 2-23 unknown: look like level/map data, but no consumer evidence collected yet (L004). Not classified to avoid speculative bulk data claims.
- Truncated data gaps (L005) may continue as data.
- No rejection of any lead this round (all leads are new).

### Rejection review
Not applicable (no terminal handoff; easy-gain pass).

## Round 2 disassembly (2026-12-01, checkpoint pass-003)

### Lead verification (structural evidence vs reachability kept separate)
- Data leads L008-L013, L016-L018: re-checked independently with scratch copy analysis/round2/vdata.py — sample header chains from $FE42/$FE5A, message pointer extent (min target = table end $81CA, text ends at code $ABBD), song/sfx pointer ranges, $FF fills at L011/L013/L018 ends, PPU-stream chain ending exactly at $B4B2, no overlap with code or between proposals. Applied only to unknown bytes (analysis/round2/build2.py). Static provenance; consumer reachability as in redirect notes.
- L015: trav from 35 JT slots + 68 in-bank targets of the 69-word table; redirect omitted entries 52 and 64-67 (now included: same LDX $052E object-handler idiom, decode cleanly, end in RTS). Fixed-bank JSRs only to bank-restoring FixedJumpTable services.
- L019: bank $0E trav reproduced (2972 insns, no conflicts). $91E5 table actually 16 words (entries 8-10 were found as pointer words to unknown fragments $93F6/$9405/$93E6 by a word search; word 16 = $0807 ends it).
- Fixed bank: tables $F1F5 (index ($4C&3)*2, 4 words) and $F6D7 (ObjType*2, 16 words; word 16 = $0000) bounded from their LDA tbl,X/STA $30/$31/JSR->JMP ($0030) consumers; targets traversed (analysis/round2/trav2.py, travF.json). Trampolines (JSR $C6EA/$E342; JMP JT slot) classified as Static code.
- JSR continuations (L001) decoded where the post-JSR run decodes exactly to the next classified code.
- Residual generic data: gaps read by absolute(-indexed) operands of classified code or visibly non-code (BRK/KIL/unofficial runs, ASCII text bank $0D $B7A2-$BA95, palettes, arithmetic tables). Lists in analysis/round2/build3.py, build4.py.
- No new static code was observed executing in the traced exit window (expected; reachability of static code still unclaimed).

### Unresolved
- 345 bytes (analysis/round2-residual.txt): code-like fragments without any found caller (JSR/JMP operands, branch, word/word-1 pointers searched over whole PRG) and five lone RTS bytes after JMP/RTS. Kept unknown: legal decoding alone does not prove code (L020).
- Stage clear not reached; progression seems script/item driven (L021).

### Rejection review
Not applicable (non-terminal easy-gain pass).

## Round 3 disassembly (2026-12-01, checkpoint pass-004)

Input pass-003 (345 unknown, analysis/round2-residual.txt); state restored, all existing regions preserved (pre-edit copy analysis/round3/state.pass-003.json). Annotations: analysis/round3/apply_r3.py (region ids 1550-1568). No gameplay or emulator runs this pass (saved r2-a1 evidence reused; no unknown bytes depended on new gameplay).

### Lead verification (structural evidence vs reachability kept separate)
- L022 (137 B, fixed bank 31, Code Static): independently re-decoded installers: $DF89/$E573 LDX #$62 LDY #$F4 JSR $C76A; $CBEA LDX #$FE LDY #$F4 JSR $C76A; $F5F5 LDX #$66 LDY #$F5 JMP $C76A; $C76A = STX $91/STY $92 (NmiVector, used by JMP ($0091) at the NMI vector). Handlers decode with 0 unofficial opcodes; $F496 is JSR'd from $F46A/$F500 and falls into classified $F4AA; $F591 (JSR $C6EA = LDA #$0D/JMP $E337; JMP $8557) is JSR'd from $F57A and ends at classified data $F597. Execution: artificial scenarios only (r2-a1 E4 logs) - recorded in evidence text, provenance Static, natural reachability not claimed.
- L023 (197 B, Code Static conf 0.85, reachability unknown): $87B6, $89AD-$8A1B, $8C23, $A036, $8DEB, $B687, $D626 re-decoded; boundaries = classified terminator before, own RTS/JMP or exact fall-through into a classified entry after; contracts match neighbouring routines (see leads.json L023). Competing data reading would need byte sequences that coincidentally form complete contract-consistent routines; no consumer reads them.
- L024 (3 B Data): PalCyclePtr consumers read Y=0..2 only; bounded by RTS $F3D5 / code $F3D9.
- L025 (8 B Code Static conf 0.5): see rejection-style review below.

### L025 review (narrow claim)
- Claim: each of $A98D, $9B2B, $BF01, $EFDE, $F03B (RTS) and $A8A9-$A8AB (JMP ($0030)) is a duplicated routine terminator (code byte group, no known entry).
- Evidence: adjacency to a classified terminal instruction of the same idiom; exact duplicate for $A8A9; no absolute/indexed read base covering any byte (r2-a1 absrefs.py); next object independently anchored (classified code at $A98E/$A8AC/$F03C; consumer table bases at $9B2C/$BF02/$EFDF, so the byte is outside those tables' indexed range); in-ROM precedent: duplicate RTS $9451 (bank 28) already classified Static code in round 2. deadrts.py census: of 7 unreferenced $60-after-terminator bytes, the only one classified data ($A503) is a consumer read base - a discriminating property absent here.
- Competing interpretation: one-byte unused filler/data. It has no consumer, format or fill-pattern support; code vs data is not materially ambiguous in a way any available evidence could discriminate further, and the duplicate-terminator idiom is the better-supported structural role. Recorded low confidence; reopen if a reader is found.

### Result
0 unknown bytes. Code 38,275 (Observed 20,312 / Static 17,963), Data 212,218, Padding 11,667, Image 131,072. Per-bank: analysis/round3-stats.txt (all banks 0 unknown).

## Round 4 disassembly (input pass-004, output pass-005)

Input state restored (pre-edit copy analysis/round4/state.pass-004.json); all other regions preserved. No emulator runs (redirect r3-a1 artificial-shop evidence reused; no open question needed runtime). Scripts: analysis/round4/verify.py (own 6502 decoder, independent of r3-a1 trav.py), analysis/round4/apply_r4.py.

### Lead verification (structure vs reachability separate)
- L026 verified. Structure: ShopBuy reads ItemHandlerTable $B519/$B51A,X ($B490/$B495) into $30/$31 and dispatches JMP ($0030) at $B4D4; 25 words -> 18 distinct targets all in $B54B-$B5FB. Recursive decode: 98 insns, 0 unofficial, closed branches, 203/204 B; uncovered $B5E7 = RTS after JMP $B605 (L025 idiom, kept in block); ends RTS $B616 before classified $B617; externals JMP $B75D (classified bank-27 code), JSR $C033 (fixed). Table side bounded: other readers $B4D7/$B4DD/$B500 all in classified code; table ends exactly at first target $B54B. Bank context: bank 27 in $A000 slot (ShopBuy region context [26,27,30,31]). Reachability: artificial purchases only (r3-a1 E1/E2); natural not claimed.
- L027 verified (medium). Structure: routine stores #$7D/#$B9 to $8E/$8F, 8 outer x 8 inner loop advancing ($8E) by $10 per row = exactly the 128-byte table $B97D-$B9FC; 68 insns, 133/133 B, closed branches, ends RTS $BA81 before classified $BA82. Reachability unknown (no caller in r3-a1 searches; no new search).
- Competing reading (generic data) for both ranges: rejected - a full, closed, official-opcode decode whose entries (L026) come from a consumer-anchored dispatch table, or whose pointer/loop bounds exactly match the adjacent table (L027).

### Result
0 unknown. Code 38,612 (Observed 20,312 / Static 18,300), Data 211,881, Padding 11,667, Image 131,072. Per-bank: analysis/round4-stats.txt.
