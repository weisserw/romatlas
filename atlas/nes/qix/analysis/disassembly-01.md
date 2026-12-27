
## Round 1 · disassembly incomplete

ROM classification: 99.98% (131065 / 131088 bytes classified; 23 bytes unknown).

24223 code, 106842 data including header, 176 Static regions with evidence. 39 labels. Editorial pass pending. [Trace summary](summary1.json) and [contexts](fetch1.json) cover 4827 distinct physical opcode starts, 3852 with at least one non-artificial aggregate. Trace details discarded at capacity zero, no aggregate drops. Startup 180 traced frames timed out at 60 seconds in a separate probe. Fresh session used selective tracing.

Unknown physical intervals in hex, end exclusive

000B1..000B2, 004B8..004B9, 00CD6..00CD7, 012C8..012C9, 0133D..0133E, 01374..01378, 0161A..0161B, 01EB0..01EB1, 02C7B..02C7C, 03926..03927, 0434C..0434D, 044E4..044E5, 07DE2..07DE4, 07DFB..07DFC, 08015..08018, 0AE59..0AE5A, 0F558..0F559

|8 KiB bank|code|data|unknown|opcode starts|
|---|---:|---:|---:|---:|
|header|0|16|0|0|
|0|7187|994|11|1903|
|1|5967|2223|2|1106|
|2|3276|4914|2|639|
|3|4300|3889|3|894|
|4|0|8189|3|0|
|5|1249|6942|1|31|
|6|0|8192|0|0|
|7|1880|6311|1|241|
|8|0|8192|0|0|
|9|91|8101|0|0|
|10|0|8192|0|0|
|11|91|8101|0|0|
|12|0|8192|0|0|
|13|91|8101|0|0|
|14|0|8192|0|0|
|15|91|8101|0|13|

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical, map.validate passed. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm). No incoming leads. See [scenarios](scenarios.json) for modes, level transition, Spritz, cap and Game Over. One missing input validation/documentation feature, no blocker in [toolkit issues](toolkit-issues.md). Disk 21 GiB free, scratch absent.

[Static traversal](graph1.py) follows decoded control flow and separately supplied local entry contracts. Reset $FF90 static discover_context gave 17 candidates through first mapper write, no diagnostics. Identical page trailers all have reset vectors and copied RAM bootstrap. Its ROM source is structurally code, without claiming ROM execution. Control $0A fixes low PRG, $854B clocks upper page. $8003 and $8039 interrupt stubs, $8000 entry and low JMP slots root traversal. Upper 1 is gameplay, 2 title and overlays, 3 menu and audio. Rejected initial blanket page 3 at gameplay calls due to data collisions. Compare $A771 and page 1 $DD66 parallel call sequences versus explicit page 3 around $B185. Cross-checked all traced ROM contexts against graph. $FA64 indirect targets sampled by analysis.pointers and all reviewed against continuation contracts. Checked local references, repeated mask/record families, title and mode PPU transfers, FF runs and boundaries before [annotation](pass1.py). Generic blocks do not establish precise internal formats. Evidence for contiguous code regions describes structural roots, with execution contexts recorded separately. Do not rerun initial annotation on existing state.

Redirect should compare orphan RTS/RTI, EA and BRK-like boundaries with duplicated handlers, queue exits and nearby operand reads. Distinguish deliberate trap paths from intervening constants. Routine decoding alone does not settle isolated bytes.

[Coverage keys](coverage1.json) comprise 3852 ordinary and 4103 artificial opcode starts, overlapping physically. Stage cap and loss are artificial. Practice and 2P ordinary. Corrected initial hand count after computing internal map union. Scratch absent at handoff.
