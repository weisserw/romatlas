# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 · Structural evidence

No incoming leads or historical rejections. Verified baseline, then [pass-001](pass-001-verification.json) with map and stock validation, regenerated assembly and byte-identical image. [Map](../maps/pass-001.json) records each physical boundary and rationale. All CPU addresses below use immutable CNROM PRG [0,1,2,3], file = CPU − $7FF0.

* [Static route](pass1/static.py) followed $8000 reset/IRQ and $B48B NMI with max_instructions 18000, no observed propagation. No diagnostics or exhaustion. [Listing](pass1/listing) has 6617 non-overlapping instructions, 14832 bytes, all official. [Remaining code](pass1/gaps) and [checks](pass1/classify.py) provide the other 607 bytes. Detached copies, selector wrappers, scoring and state transitions have specific register, memory and control contracts in map evidence. In particular $BBAD supplies zero to a live queue like $80B4, immediately after RTS. $BCF3 consumes the low nibble, pushes return words and executes RTS. All 16 words plus one resolve into matching channel handlers. Expansion register accesses pair with channel 8 and envelope/pitch helpers even though hardware use is unconfirmed. These inferences do not require natural calls.
* $B66F descriptors produce four exactly adjacent RLE streams ending at $BB43. High PRG from $C123 reviewed by absolute reads, tabular pointers, short repeating records and scans of apparent JSR/JMP operands. Apparent calls sit inside sound runs, repeated object records or tile quartets. No competing fetch or structural entry found. $D50F layouts fit 12 pointers at $80 spacing, $DB0F onward includes mixed parameters. Display directory at $DC02 includes $DE1D/$DEDD used with $C0/$20 loop bounds by $9A50, also $DEED and later stage arrays. Generic grouped display data makes no claim of disjoint individual source objects. Near $FFF6 the final patterned tile records and short suffix precede four exact read-back values then vectors. Mapper 3 and the header bound four PPU pattern banks independently.
* [Scenarios](scenarios.json) include exact button arrays, waits, patches, coverage gains, result frames and local snapshot paths. Zapper support absent. Corrected singular input experiment from clean title. Invalid trial names skill/field/menu/forest describe intentions only. First exploratory 110-frame run timed out and supplied no counted evidence. All retained progression segments finished. Artificial stage experiments patch the byte saved by PHA at $9726, not a return address. $97C5 restores it for stage setup. Early results requests can stall in setup. An active woods snapshot reached Game Over. For round wrap the reserve reload at $B3F6 explains the first prolonged tally. Clearing reserves and setting one unit yielded $22=40 and then the round 04 card. No unresolved structural ranges, withheld natural-use claims for detached paths. [Toolkit issues](toolkit-issues.md) NES-01 missing feature, NES-02 suspected mismatch, neither blocks classification.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| Storage | Inclusive physical hex | Code | Data incl. image | Classified | Unknown |
|---|---|---:|---:|---:|---:|
| Header | 00000–0000F | 0 | 16 | 16 | 0 |
| PRG0 | 00010–0200F | 8192 | 0 | 8192 | 0 |
| PRG1 | 02010–0400F | 6956 | 1236 | 8192 | 0 |
| PRG2 | 04010–0600F | 291 | 7901 | 8192 | 0 |
| PRG3 | 06010–0800F | 0 | 8192 | 8192 | 0 |
| CHR0 | 08010–0A00F | 0 | 8192 | 8192 | 0 |
| CHR1 | 0A010–0C00F | 0 | 8192 | 8192 | 0 |
| CHR2 | 0C010–0E00F | 0 | 8192 | 8192 | 0 |
| CHR3 | 0E010–1000F | 0 | 8192 | 8192 | 0 |
| Total | 00000–1000F | 15439 | 50113 | 65552 | 0 |

All 65 regions have Static evidence. 6897 instructions classified. Sampled instruction coverage in [scenarios](scenarios.json) was 3208 PCs / 6981 bytes natural, 3102 PCs / 6673 bytes artificial, 3929 PCs / 8587 bytes union. Only actual instruction starts counted, with decoded lengths for byte totals. No aggregate drops. Zero detail capacity intentionally discards event details.

## Redirect 1 · pass-001

[Full redirect handoff](redirect/r01-static/handoff.md) and [static checks](redirect/r01-static/check.txt) confirm an empty unknown complement, complete stream walk, metatile extent and no conflicting control edges. Added artificial return, interruption and restart [routes](scenarios.json). No structural proposals or newly accepted bytes. No new toolkit issues.
