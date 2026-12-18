# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 — pass-001, incomplete

No incoming lead IDs. [Scenarios](scenarios.json) record branches, button releases, trace windows, budgets, RAM and register edits. Local r1/*.contexts preserve actual fetch contexts for each sampled window. [Game notes](gameplay.md) distinguish manual suggestions and ROM tests. NES port input accepts a complete buttons array, so preliminary singular button attempts were neutral. The initial 180-frame full trace timed out, superseded by five boot frames and separate short samples. Trace detail was limited to Frame with zero capacity. Frame detail was intentionally discarded and aggregate overflow was not observed. Failed or interrupted requests provided no accepted evidence. No assumption that every played frame was traced.

### Structural review

Here page means a 16 KiB PRG page, file offset 16 + page × 16384 + (CPU address & $3FFF). The fixed last page spans $C000–FFFF, normal selected pages use $8000–BFFF with effective slots [2p,2p+1,14,15]. Fixed-only static views can omit the lower pair. Each page has matching reset prefixes and a vector cluster. Under an alternative upper window the prefix is the same SEI, INC $C001, NOP template, with the mapper write potentially switching to the resident copy. The matching reset vectors target $C000. Only the fixed copy is confirmed at boot. Reset writes control $1E. $C07E masks A, saves $0364 and serializes the page number. $C5A1–C64F switches through that helper and dispatches to three-byte service slots. $C20B enters NMI and redirects to $8103 when $030F is set. $C292 is IRQ return.

[Discovery](r1/discover.py) checked 223 candidates within a 50000 budget, no diagnostics or exhaustion. [Walk](r1/walk.py) extends through the toolkit decoder's successors, repeated service entry contracts and separately reviewed routines in [extra](r1/extra.py). Physical boundaries checked for overlaps. Neither a mapper call nor a fixed-page jump to a selectable window supplied a guessed successor. Page 4 $840D pulls the JSR return word to index inline targets with 2A+1. Protect $82E8, $845D, $8853 as tables. Handler bodies share the scene and actor state contracts and converge back on the interpreter or return. Page 2 uses indexed JMP indirect via $A0 at $AFAD and $B079. Page 6 subtracts $F7 and indexes $82F7 via $62. The suspect page 2 $8106 JMP $AF00 would enter the operand at $AEFE. The JMP stub is structurally present, but that destination was rejected. Page 0 $8106 is a parallel null slot, not proof that $0000 executes.

Gap inspection used direct operand references, nearby immediate pointer setup, JSR/PPU/OAM loop and RAM-store motifs, duplicate queue-management bodies, and data patterns ([gap scan](r1/gaps.py), [annotation rules](r1/apply.py)). This found detached but coherent queue copies in pages 1, 2, 3 and 7, the $D182 presentation with $D44A DMA and $D55E palette services, the $C40E signature path and $8644 sound-page interrupt stub. Static only where not fetched. Tile-plane uploads use Y-wrap and X page limits. $8B1C in page 3 advances by 24-byte text rows. The sound page $84BE builds $8679 + 10A, with song records 1–6 selecting low resources and 7–15 the resident $D700 onward. Generic blocks cover mixed packed data and local lookup groups when no exact subdivision was needed. No blanket interpretation of unexecuted regions as data.

### Progression and residuals

Page 0 $A789 transfers menu choices to $03A8/9. Page 2 $999A and $99C8 subtract $03A0 from $03A3 with zero saturation. $9AE5 carries stage 10 into the next shop. $C5F9 decrements the shop during the interlude, then restores it. After a real Shop 59 start, the artificial counter clear reached [closing scene](r1/end3.png), and setting $A2 to the explicit page 4 $811A exit value reached [scores](r1/exit1.png) with shop 6. [Earlier stage](r1/early1.png) and [next stage](r1/early3.png) exercise B to skip cash-in. $B7C6 and $A3B2 in page 2 support the [helper test](r1/helper1.png). A fresh attempt from the helper snapshot sampled [assisted input](r1/assisted.png). The [credits probe](r1/credits.py) reached the bank 3 presentation after deliberately skipping $8122 because $C180 calls the suspect slots. [Log](r1/credits.log) and [garbled screen](r1/credits.png) establish a renderer attempt only. Preliminary operation caps of 100 and 1029 missed the intended breakpoints, then the final script bounded stepping to the exact PC. More ordinary stacking did not identify a new system. No ready leads left.

All 27 gaps are individual $60 values. Some immediately follow sized payloads such as page 2 $9FCE+48, $AA00+12, $B0C1+32 and page 3 palette rows. Others sit between returns or before loops. Isolated RTS decoding and lack of observed fetch do not decide the role. Redirect should compare duplicate implementations, entry references and shared exits with targeted RAM and register preconditions. Check both the missing return hypothesis and explicit data trailers separately by family. For the questionable initializations distinguish the slot itself from its destination. No terminal exhaustion decision. See [checkpoint verification](pass-001-verification.json), [source](../generated/pass-001/game.asm), and [toolkit report](toolkit-issues.md). No toolkit issues found.
ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).

849 regions with evidence. Code 27602, data including text, graphics, header and padding 103459. Observed instruction bytes 7758.

| Physical 8 KiB bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 281 | 7910 | 8191 | 1 |
| 1 | 1510 | 6682 | 8192 | 0 |
| 2 | 672 | 7518 | 8190 | 2 |
| 3 | 1256 | 6936 | 8192 | 0 |
| 4 | 5719 | 2465 | 8184 | 8 |
| 5 | 5441 | 2748 | 8189 | 3 |
| 6 | 2948 | 5238 | 8186 | 6 |
| 7 | 2913 | 5273 | 8186 | 6 |
| 8 | 2114 | 6078 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 742 | 7449 | 8191 | 1 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 1143 | 7049 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 2863 | 5329 | 8192 | 0 |
| 15 | 0 | 8192 | 8192 | 0 |

Unknown physical offsets in hex, each a single $60 byte

001EA 0426A 05B7C 0816E 085D2 08A3D 091DE 0956E 0960A 09667 0A00E 0A655 0AA1C 0B0F1 0C93B 0CB13 0D145 0DE2C 0DE6B 0DE80 0EABE 0F134 0F182 0F256 0F29C 0F2B8 15E1C

3720 sampled opcode starts, 2118 natural and 1602 assisted only.

## Round 1 • redirect

[Detailed handoff and compact review](redirect/r1-boundaries/review.md), [exact 27-gap complement](redirect/r1-boundaries/audit.txt), [four lead records](leads.json), [progression checks](scenarios.json). R1-award-read ready for independent assessment. Ordinary Down reads physical 09667 in a four-byte copy spanning an instruction. No seventh digit row inferred. Assisted credits entered the overlapping instruction stream, reached a zero-filled RAM target with a shortened wait, and the restored title pattern bypass still failed visually. Other exit and payload conventions blocked after reference, template, schedule and selector review. No map changes. No toolkit issues found.

## Round 2 — pass-002, incomplete

**R1-award-read** rejected as a basis for static Data at physical [09667,09668), CPU $9657 in [4,5,14,15]. The read is verified. Rechecked [saved trace](redirect/r1-boundaries/timing.log) against the ROM for four read/write pairs at 52504235 + 21i and 52504241 + 21i, i=0..3. Natural Down with X=$18 and Y=0 at $961E copies $60 AD E6 03 to $03F8–FB. Keep this behavior. No execution at $9657 follows from the read.

Independent check against [rows](redirect/r1-boundaries/controls.txt) and [source](../commentary/source/game.asm) PlayLockLeading, PlayAwardDigit, PlayApplyAwards and PlayRefreshScore. For selectors n=1..6 each four-byte row at $963F+4(n−1) equals the reverse of the first four bytes at $96B1+8(n−1). All eight computed drop selectors 7..14 break that invariant and contain nondecimal values. Their separate score rows encode 1..8. Even the first byte for 7 would need to be zero to match. $97BF and $97D4 return before the transfer jumps. No identified test assigns special meaning to the first byte. This resolves the display extent only.

The generic non-code claim fails independently. The very same natural copy reads all of LDA $03E6, called at $9658. As a second static control, selector 13 would copy STA $03E7 and $60 at $9672, a proven RTS targeted by $9668 and reached by fallthrough. No natural selector 13 claim. The copy gives no preference to a separator over a detached RTS. [No supported incoming control](redirect/r1-boundaries/audit.txt) and the precise one-byte gap constrain the alternatives without discriminating between them. See [other post-data returns](redirect/r1-boundaries/review.md), especially the targeted $86D4. No change to the code, data or unknown boundaries. Reopen with distinct entry evidence or a separate consumption or layout rule that distinguishes the singleton. No unchanged replay needed.

Reused [progression and presentation checks](scenarios.json) through later shop, helper, terminal scores and both assisted credits attempts. Other three leads remain blocked on their recorded evidence. Map validated and saved. [Pass-002 verification](pass-002-verification.json) byte-identical. [Per-bank counts, exact gaps and sampled execution](r1/counts.md) recomputed with r1/stats.py and identical to pass-001. No toolkit issues found ([report](toolkit-issues.md)).

ROM classification: 99.98% (131061 / 131088 bytes classified; 27 bytes unknown).
