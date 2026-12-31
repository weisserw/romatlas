# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001, first disassembly

No incoming lead IDs. Verified [raw rebuild](baseline-verification.json) once. Used the configured binary, API discovery, emulator capabilities, mapped decode and physical reads. [Scenario index](scenarios.json) links the traces, frame checks, budgets, patches, restore points and gains. Natural activity through title, Start and desert pause produced 7,571 distinct instruction bytes. Artificial routes added 8,029 distinct instruction bytes after overlap. Aggregate drops zero, detail capacity zero, no step budget stops. Total accepted ROM starts 7,132. Extra $7413 and nearby PRG RAM activity in visitRocks2 has separate storage identity. No RAM PC was translated to an immutable offset.

### Structural review

- [Vector discovery](pass1/vectors.json) and analysis.pointers at file $2000A resolve $E003/$E7B0/$E000 in bank 15. Reset disables display, sets the stack and selects MMC3 mode $40, fixing 14 at $8000. IRQ and NMI redirect through $031A and $0318. $FB97 selects $A000 via $47, $FBA8 selects $C000 via $46. [Control flow](pass1/cfg.py) starts at vectors, accepted starts and reviewed contracts. It follows immediate branches, returns from ordinary JSR, direct calls and jumps in the same window or fixed pair. Switchable cross-window edges were resolved separately from wrappers and state. The trace files retain full slot contexts. Null slots in static views make no claim. No illegal alignment or overlap survived. The RAM banked flight overlay is compressed data at $B0B6 in bank 2, with [bitstream length check](pass1/packed.py) from $A36B and $E9A7. The transfer does not create an immutable RAM execution view.
- [Dispatch contracts](pass1/tables.py) use scene operand lengths and command address pairs from bank 0 $A07B/$A089, the event jump $B561, split object and contact tables, nested condition dispatches and matching handler bodies. $8AE4 maps 1 and 9. $8B24 takes a command from ($36),Y and uses split destinations. $8ED4 takes the next operand as a byte offset in $BF68 into bank 1. The 48 handler triples consistently supply bank 9 routines and a parameter before the address-only suffix. $8EF0 restores X from $0726 and loops. The isolated $D2C6 jump is the same three-byte handler return to this established continuation between two unconditional jumps. No claim of entry there. Other static paths include independent IRQ/NMI prologues and matching RTI or shared tails, $9810/$9924 selecting bank 1 and using $BE68/$BEE8 to initialize script cursors, and bank 12 $D932 via bank 2 $A08A with all three $A57B bank choices equal to 12.
- Static slices with less direct entry evidence include bank 0 $A6B9 invoking the same cleanup as $A69E and falling into the skip path, bank 3 $B439 setting paired pointers and sharing RTS, $BBBF rebuilding player state from $9AB1, $9DBC setting both flags before return and bank 2 $AC26/$AF6D saving Y to $F6 and returning carry results like neighboring handlers. $AEC2 jumps via $F7. These claims depend on local contracts, independent endpoints and matching state, without assumed natural callers. Other cross-bank handlers have explicit bank calls, e.g. $8121 selects 6 for $DF92 and $AA6B selects 7 for $CABD.
- [Boundary review](pass1/check.py) after closure scanned remaining spans for sustained official decoding, hardware and state accesses, branches and calls. Checked candidate code islands, direct operands and indexed base references, sampled runs and endpoints, arrays and text. Sustained incidental decodes resolve into pointer highs, repeated tile bytes, ASCII or compressed streams. Generic data covers clear non-code such as grouped fields, script streams and mixed graphics records. Grouping makes no assertion of one exact schema. [Annotation definitions](pass1/map1.py) separate identified roles, including the hardware vectors, event table, script and dispatch arrays, screen directory, character strings and compressed screens. $E3F6 selects 13 for $D9F5 onward, with four adjacent source/length pairs of arrays for $E4B3–$E552. The bit reader confirms the nine $B649 screen lengths and stage streams. In bank 10 the $A430 stream stops precisely before $A4BB. CHR is PPU pattern storage by header, with no claim of live selection for every tile.

### Residual handoff

All 13 gaps below contain $60. None is an accepted fetched start, direct branch/call destination or absolute operand of mapped code in its presumed CPU view. Some little-endian pairs occur in unrelated scripts, streams or across instructions. This does not decide no-op entry versus data. $B53E, $A4BB, $9BAD and $FD06 border data, including the measured end immediately before $A4BB. Remaining cases include double RTS and single RTS after unconditional transfer. A matching vector contract, alternative alias, split address reference, synthesized return address or independent record boundary could distinguish these. Leave isolated legal decoding unresolved. Repetitive stage play offered diminishing gains with no targeted route to them. No lead rejected on reachability alone. Next step is full commentary, then redirect should check these possibilities against the mapped callers and competing data roles.

[Verified pass-001](pass-001-verification.json), [frozen map](../maps/pass-001.json), [local source](../generated/pass-001/game.asm). Incomplete. [Toolkit report](toolkit-issues.md) has one confirmed NES input schema mismatch with a workaround, no blocker.
ROM classification: 100.00% (262147 / 262160 bytes classified; 13 bytes unknown).

| Physical region | Code | Data incl. image, text, padding | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 3881 | 4310 | 8191 | 1 | 339 |
| PRG 1 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 2 | 3875 | 4317 | 8192 | 0 | 1547 |
| PRG 3 | 2319 | 5872 | 8191 | 1 | 712 |
| PRG 4 | 459 | 7733 | 8192 | 0 | 344 |
| PRG 5 | 506 | 7686 | 8192 | 0 | 484 |
| PRG 6 | 81 | 8111 | 8192 | 0 | 0 |
| PRG 7 | 3649 | 4542 | 8191 | 1 | 1910 |
| PRG 8 | 802 | 7390 | 8192 | 0 | 772 |
| PRG 9 | 5627 | 2565 | 8192 | 0 | 1536 |
| PRG 10 | 968 | 7221 | 8189 | 3 | 784 |
| PRG 11 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 12 | 56 | 8136 | 8192 | 0 | 0 |
| PRG 13 | 817 | 7375 | 8192 | 0 | 224 |
| PRG 14 | 7422 | 767 | 8189 | 3 | 3329 |
| PRG 15 | 7563 | 625 | 8188 | 4 | 3619 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 8 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 9 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 38025 | 224122 | 262147 | 13 | 15600 |

Unclassified single bytes, hexadecimal file offset (bank, CPU view)

- `019C5` (0, $B9B5)
- `0754E` (3, $B53E)
- `0F16D` (7, $D15D)
- `144CB` (10, $A4BB)
- `148D4` (10, $A8C4)
- `14995` (10, $A985)
- `1CA0F` (14, $89FF)
- `1DBBD` (14, $9BAD)
- `1DD61` (14, $9D51)
- `1E43A` (15, $E42A)
- `1E4EF` (15, $E4DF)
- `1ED4B` (15, $ED3B)
- `1FD16` (15, $FD06)

## Redirect r1-entry

[Review](redirect/r1-entry/review.md) and [internal complement](redirect/r1-entry/closure.txt#L46) refine the isolated return question. Type 63, stacked returns, RAM vector and stream checks did not distinguish independent stubs from data. No new gameplay experiment justified. See [lead dispositions](leads.json).
