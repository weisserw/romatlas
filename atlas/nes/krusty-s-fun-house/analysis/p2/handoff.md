 
## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (393227 / 393232 bytes classified; 5 bytes unknown).

34,121 code and 359,106 data. All 1,372 regions carry evidence, 280 labels. Static additions only. [Scenarios](../scenarios.json) reused through sections three and five, room 14, pause and congratulations. Same 6,119 sampled opcode positions covering 13,400 bytes including edits, 13,394 marked Observed. No separate boss identified or new state discriminating the five gaps. Repeating door inputs or injecting a return PC would not resolve their role. Commentary and editorial review pending on new source.

Both [leads](../leads.json) verified against [r1](../redirect/r1/handoff.md). [Independent review](../p2/review.py) checks the frozen complement, instruction starts, slot identities and neighbors. [Application](../p2/apply.py) verifies exact instruction tiling, preserves 13 alternate BIT entries in notes and records bounded role evidence. Prior regions preserved. r1-flow +16074. Checked extra roots and predecessor stream including C0 mode at F9C0/F9F8, R6/R7 returns FA13/FA27 and $0301/$0300 shadows. E.g. 868B selects PRG3 for A935 then restores R7, CD8C selects 12 for A3C8 and restores R7, 8213 selects 2 for A781, 9F21 pairs 21/22. FAC7 uses caller stack, FB37 preserves A, no inline argument consumption apparent. 823E has CMP flag contract, repeats A781 and 8571 and joins saved R6 tail. FACA mirrors FAC7 with second pointer, 9E2F duplicates JMP FACD trap stubs. No reachability inferred.

r1-tables +23570. check.py output matches [log](../redirect/r1/check.log). Reviewed indexing, boundary bytes and same-bank references. 32 object kinds with parallel bank and split handler arrays, 101 frames, ten tile descriptors and 44 terminated audio lists. Kept mixed runs generic where only repeated layout was clear, including PRG3 A987 palette groups, long zero fields and sequential tiles. Fixed references spanning switched windows require selector checks, e.g. FA6C accesses PRG0 D3AF after FA55, not PRG22 tile data. Reopen accepted ranges only on contradicting flow or extent evidence.

[Residuals](../p2/unknown.txt) physical half-open. PRG3 A54B after A54A RTS, 12 ADEE after JMP A69E, 30 8153 after JMP FAC1, 31 FADC after JMP FB37 are $60. Comparable JMP A69E then RTS at A543 and A9A1 has explicit branches into RTS. Here no direct entry or contiguous pointer word. Redundant return vs single literal or separator unresolved. PRG12 A3C7 $64 after RTS would consume the A3C8 LDA as unofficial NOP operand. That disfavors ordinary code but overlapping entry and a one-byte literal both lack support. Redirect could compare split vectors and producer fields against these precise boundaries, or assess whether local function-end patterns independently constrain return bytes. Avoid repeating word search alone.

map.validate, save and export succeeded. [Checkpoint](../../maps/pass-002.json) SHA256 2c32b25b8048ff6538b45fa8219ec8228eba4ada4bc649fb83be25bdf91e319f, [source](../../generated/pass-002/game.asm), [byte-identical verification](../pass-002-verification.json). [Report](../toolkit-issues.md) — no toolkit issues found.

|Storage|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3689|4503|8192|0|
|PRG 1|1093|7099|8192|0|
|PRG 2|2559|5633|8192|0|
|PRG 3|2267|5924|8191|1|
|PRG 4|0|8192|8192|0|
|PRG 5|0|8192|8192|0|
|PRG 6|0|8192|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|0|8192|8192|0|
|PRG 9|0|8192|8192|0|
|PRG 10|0|8192|8192|0|
|PRG 11|1541|6651|8192|0|
|PRG 12|4753|3437|8190|2|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|0|8192|8192|0|
|PRG 19|0|8192|8192|0|
|PRG 20|0|8192|8192|0|
|PRG 21|3335|4857|8192|0|
|PRG 22|981|7211|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|0|8192|8192|0|
|PRG 27|0|8192|8192|0|
|PRG 28|0|8192|8192|0|
|PRG 29|0|8192|8192|0|
|PRG 30|6709|1482|8191|1|
|PRG 31|7194|997|8191|1|
|CHR 0–15 each|0|8192|8192|0|
