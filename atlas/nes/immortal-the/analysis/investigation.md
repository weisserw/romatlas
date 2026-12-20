# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly result — pass-001 (incomplete)

ROM classification: 99.99% (393197 / 393232 bytes classified; 35 bytes unknown).

1243 regions with evidence. 42821 code, 350376 data including header and CHR. Observed instruction spans 16616 bytes, sampled in natural and artificial scenarios.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2 | 0 | 8192 | 0
PRG 3 | 0 | 8192 | 0
PRG 4 | 0 | 8192 | 0
PRG 5 | 0 | 8192 | 0
PRG 6 | 0 | 8192 | 0
PRG 7 | 0 | 8192 | 0
PRG 8 | 0 | 8192 | 0
PRG 9 | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 644 | 3
PRG 13 | 7568 | 622 | 2
PRG 14 | 7825 | 364 | 3
PRG 15 | 6548 | 1617 | 27
CHR 0–31 each | 0 | 8192 | 0


### R1 methods and limits

No incoming or generated lead IDs. Initialized empty state loaded. Verified raw [baseline](baseline-verification.json), then [pass-001](pass-001-verification.json) via run.py after successful map.validate/save/export. [Scenarios](scenarios.json) records budgets, PC evidence, menu, transitions and artificial milestones. No inference of human access from RAM writes. The unrelated wall-time timeout probes at reset establish only short opening execution. [Toolkit report](toolkit-issues.md) has one nonblocking request validation issue. [Gameplay](gameplay.md) documents tested shortcuts.

[Vector probe](r1/probe.py) decoded actual $F6D6 init, $F84D save/PPU interrupt and $F750 RTI from fixed bank 15. Bounded discover_context static-only returned 16/95/1 candidates without diagnostics. [CFG](r1/cfg.py) merges accepted analysis.contexts roots by physical identity with direct flow using analysis.decode, stopping at returns and indirect branches and checking byte conflicts and unexpected encodings. The finite worklist visits each offset once, 19,261 instructions, only the two ambiguous BRKs withheld. [Seeds](r1/seeds.py) lists added contracts. Each PC JSON retains exact sampled PRG banks including temporary mixed windows. Fixed code uses only [null,null,14,15] as guaranteed view. $F9DE writes $86 and $87 register selectors then A and A|1, preserving upper slots. Pair views [0,1], [10,11], [12,13] supported by callers, fetched contexts, and no in-window code changing PRG slots directly. $9FFF instruction straddles slots 12/13, kept whole. An obscured switch context does not establish an external target. Distinguish wrapper-selected pair 10 display calls at $F0CF ff and $E942 from pair 12 game logic after restoration. Sound veneers at $8000–15 in pair 0 dispatch to APU state routines and the $4011 unpacker. No RAM execution used as ROM identity.

$DBC2 accesses selector streams at $80A7, indexes high/low return-minus-one and payload at $8002–4 with nonzero offsets 1 mod 3. RTS enters handlers that operate on task state, suspend via $DBF5 or end via $DBC2. $EED2 reads three parallel planes in pair 10 and switches to pair 12 before $EEF3 jumps through $07EE. Entries 1..61 have consistent object contracts (X, $043D, slot and property helpers) and continuation flow, including tiny tail shims. $C335 copies $34/35 to $04FC/D, passing selected object via X to indirect callbacks. Immediate setups include $A341, $A34E, $A8A3, $AB8B, $AFC1, $DC43, $BB5D, $A074. No claim all selectors occur.

Additional static slices use similarities to neighboring routines and state contracts, not legal decoding alone. $860B clears sound state and $4005. $A60E prints glyphs then enters navigation. $B29F calls the adjacent control helper. $8231 restores A and X before common task exits. $A011 prints eight bytes per line with incrementing pointer and Start loop. $A3B2-family arms set $46/$49 and jump to $A400. $AF45 gets an object property, displays its message, restores X and calls its sibling. $BBBE saves XY and four ZP fields then populates the free item slot, paralleling $BC0A. $C02A, $C03D/$C044 and $C095 access the surrounding $0478/$046C arrays with inverse transforms and field scans. $C874 sets message state before entering $C8E6. $D8A9 X-indexed clear mirrors Y-indexed neighbor. $DFD5 extracts high bits from $06FB and $E10B merges them into $06DA opposite $E102. $E0B7 reads $075C before paired setter. $F07C mirrors $F065 into $34/35. Static only unless a corresponding fetch is recorded.

[Map builder](r1/map1.py) records bounds, consumers and types. Checked reference operands in decoded flow, surrounding returns, selector streams, common layouts and uniform bank tails. PRG 0/1 has instrument and command patterns before the three packed DAC starts. PRG 2/3 uses stepped grids, long repeated indices and control records. PRG 4–7 share offset/count headers and recurring two-byte motifs, with repeated 1 KiB layouts in bank 7. No direct control paths or instruction conflicts support alternate code there. Generic data does not imply a single object. PRG 8/9 split-pointer resource pool mixes control text and binary records. PRG 10/11 and 12/13 contain indexed tables between code. PRG 15 has five palette sets and a dense mask-like tail. CHR image designation follows the iNES CHR allocation. Further meanings unresolved. Scripts are historical evidence against the original empty state, not resume commands.

### R1 exact unresolved file intervals, hexadecimal half-open

- [19361,19364) 00 01 00 between return and coroutine waits. No direct index found. Compare embedded subroutine parameters or dispatch offsets, short pattern ambiguous.
- [1BBF1,1BBF2) and [1BC31,1BC32) repeated 00 after inventory overflow JSR $EF54, itself RTS. BRK would skip the next STX opcode on RTI. Review nonreturning error intent versus record trailer or stale error data.
- [1D5C6,1D5C7), [1E2BE,1E2BF), [1EF63,1EF64), [1F0DE,1F0DF), [1F9E5,1F9E6) isolated RTS adjacent to other exits. Look for indirect stubs or independent slot organization.
- [1D5E4,1D5E6) LDY #0 candidate bypassed by search loop. Store tail pops saved registers, entry would require stack precondition.
- [1FAE8,1FAFF) possible ninth parameter then stale wrapper. Compare $FAB4, note both $F9FD calls land in operand bytes, displaced by $1F from $F9DE. Similar duplicated parameter arrays at $FAD0/$FAEF. Review structure independent of runnable validity.

Further play unlikely to separate these isolated cases. Investigate local structure and possible alternate entries in redirect. This is an easy-gain handoff, not a terminal rejection review.

## Round 2 disassembly — pass-002 incomplete

ROM classification: 100.00% (393231 / 393232 bytes classified; 1 bytes unknown).

1252 annotated regions. 42829 code and 350402 data. Observed spans unchanged at 16616 bytes. [Scenarios](scenarios.json) reused across natural play, later certificates, artificial final encounter with corrupted room graphics, epilogue, completion and separate demo credits. No new execution needed to discriminate these structural questions.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2–9 each | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 647 | 0
PRG 13 | 7570 | 622 | 0
PRG 14 | 7828 | 364 | 0
PRG 15 | 6551 | 1640 | 1
CHR 0–31 each | 0 | 8192 | 0

[Independent review and exact bounds](r2/review.md) and [lead history](leads.json). Verified R1-FULL paired BRK, R1-STACK index reset, R1-HOOK clustered RTS, R1-VOICE displaced copy data, R1-TASK small constants. R1-EXIT verified three of four RTS with analogous called stubs between routines. Only file 0x1F9E5 fixed $F9D5 remains blocked between debug RTS and mask table, where padding competes. No reachability inferred. Next commentary should update affected source including stale overflow and page comments, then redirect should review that single exception against independent layout evidence.

map.validate OK, state saved and [export](../maps/pass-002.json) verified by run.py checkpoint pass-002. [Byte-identical result](pass-002-verification.json) for [assembly](../generated/pass-002/game.asm). [Toolkit issues](toolkit-issues.md) unchanged, one missing request validation feature NES-01, nonblocking.

## R2a redirect

[Reassessment of C2-MASK](redirect/r2a/findings.md) narrows R1-EXIT to the sole pass-002 gap [0x1F9E5,0x1F9E6), bank 15 $F9D5 between diagnostic exit and bit masks. Proposed Static redundant RTS for independent review. All counts unchanged.

## Round 3 disassembly — pass-003 structural classification complete

ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

1253 evidence-backed regions, 42830 code and 350402 data. Observed spans unchanged at 16616 bytes. Reused [scenarios](scenarios.json) through later certificates, artificial final responses with damaged graphics, epilogues, completion and demo credits. No additional play could distinguish a redundant exit from a spacer through a known route.

Bank | Code | Data | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
PRG 0 | 1590 | 6602 | 0
PRG 1 | 137 | 8055 | 0
PRG 2–9 each | 0 | 8192 | 0
PRG 10 | 6063 | 2129 | 0
PRG 11 | 5545 | 2647 | 0
PRG 12 | 7545 | 647 | 0
PRG 13 | 7570 | 622 | 0
PRG 14 | 7828 | 364 | 0
PRG 15 | 6552 | 1640 | 0
CHR 0–31 each | 0 | 8192 | 0

[R1-EXIT verified](r3/review.md) at fixed $F9D5 [0x1F9E5,0x1F9E6) as Static redundant RTS by comparison with called exits and variable mapper/table alignment. Entry unresolved. [Lead history](leads.json) closed. [Checks](r3/pass3.py) preserve all prior regions. map.validate OK, state saved and exported, [pass-003 map](../maps/pass-003.json) matches state and [assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json). [Toolkit report](toolkit-issues.md) retains NES-01, one nonblocking missing request validation feature. No new issues.

Next update commentary including the former unknown before BitMasks. Current-source review and final editorial verification remain outstanding.
