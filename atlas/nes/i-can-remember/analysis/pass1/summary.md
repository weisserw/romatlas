
## Round 1 disassembly · verified incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

85 Static annotations with structural evidence, 8158 code and 57393 data including Image, Text and Padding. Remaining unknown physical $360F (CPU $B5FF) only. Readability review pending.

|Unit|Code|Data|Unknown|
|---|---:|---:|---:|
|iNES|0|16|0|
|PRG 0|908|7284|0|
|PRG 1|3661|4530|1|
|PRG 2|3589|4603|0|
|PRG 3|0|8192|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|

Loaded empty store, inspected ROM and verified baseline once. Fixed mapper 3 slots [0,1,2,3], CPU minus $7FF0 gives file offset. Static discovery from reset $AEBC (SEI, VBlank waits, RAM initialization), IRQ $B714 (RTI), NMI $B711 (indirect unresolved in initial vector discovery, budget 12000). $B6F0 copies $B70D words to $030B/C selecting $B715 or $B7D4, both save registers and share RTI path. [Decoder](pass1/decode.py) and [closure](pass1/cfg.py) checked toolkit successors, gap boundaries, unexpected instructions, overlaps and sampled starts. [Annotation recipe](pass1/build.py) documents isolated structural entries (APU, PPU, serial writes and hex print) and data consumers. For historical reproduction only, build expects original empty store. All 27 RLE records produce 1024 bytes and abut. Indexed sound patterns, palette, card and text boundaries and planar CHR bank views inspected. No incoming leads.

Residual for redirect: $B5FB..FE is exactly the four CNROM selector values 0..3 accessed by $B5F3. Next $60 lacks direct incoming flow or even little-endian FF B5 word in PRG. $B600 starts coherent shadow restore entry to $B607, followed by serial write family. Assess whether related bank helper contracts independently support a no-op entry at $B5FF or data continuation. Isolated RTS versus literal remains ambiguous. No sampled conflict or runtime lead. Gameplay branches already structurally covered.

[Checklist](scenarios.json) links RAM, frames and trace summaries. Follow parent names from power, save snapshots at endpoints and restore parent on branches, apply listed edits before inputs. [Runner](r1.py) uses pairs of full button sets and frame counts, empty releases, negative signs denote tracing for absolute duration. 100M tick cap and 60s per segment, one boundary operation capped 1000 ticks/500 ms. Clear trace per endpoint. Early raw moves through push and select1 attempted singular button syntax, effectively empty as corrected in checklist. Superseded exploratory traced 100 frames timed out at 82 (30s) and single 1410-frame wait timed out (60s), replaced with windows. Clean [natural](pass1/natural.py) route reached name entry. Separate title delay edits then END cursor shortcut, level 1 and 3 boards, card reveals, completion flags through all three rounds, total and Hall of Fame. No natural win claim. Further mode permutations deferred as same covered graph. Trace detail intentionally discarded (capacity zero), zero aggregate drops, union 1295 instruction starts spanning 2851 bytes including artificial states. New starts per checklist in recorded order are separate from static gains.

Internal map.validate passed, state saved, current exported, stock validate and ca65 byte identity passed [pass-001](pass-001-verification.json) and [baseline](baseline-verification.json). [Toolkit report](toolkit-issues.md) has one confirmed documentation/API mismatch NES-1, no blocker.
