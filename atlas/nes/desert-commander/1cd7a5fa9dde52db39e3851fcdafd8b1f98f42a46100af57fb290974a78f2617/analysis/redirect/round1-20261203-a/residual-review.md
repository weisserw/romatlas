# Localized residual review

The actual unknown complement is still 73155 bytes. Proposals cover 73144 pending bytes and retain these 11. This is not a terminal exhaustion audit.

* Physical 9720 (PRG1 CPU A5E8), 84172 (PRG10 CPU 88BC), 84229 (PRG10 CPU 88F5), and 104226 (PRG12 CPU 9712) are isolated RTS bytes after terminal jumps or before independently supported entries. Corrected ending/combat/tactical graphs show no direct caller or branch to them. This excludes ordinary fallthrough as the proof route, not code itself. A standalone return and non-code/padding remain competing interpretations. Arbitrary PC injection would establish neither intended structure nor natural reachability.
* Physical 100081..100084 (PRG12 CPU 86E1..86E4) is LDY #0 / RTS beside two similar known return arms. Actual branches select 86E4/86E7, not 86E1; see corrected tactical graph and victory-predicate decode. Repeated return shape suggests a third arm but supplies no discriminating caller, typed entry or control contract.
* Physical 131078..131082 (PRG15 CPU FFF6..FFFA) repeats NMI address E8E9 twice immediately before the hardware vectors. Reset's SEI/write/JMP E800 ends at FFF6. Hardware vector reads start FFFA. Repetition and adjacency suggest redundant pointer words, but four bytes alone do not strongly distinguish that from non-entered instructions. No fill or original generator is asserted.

These are localized missing constraints, not rejections of neighboring tables or data. No justified discriminating runtime test currently survives: arbitrary successful execution would merely show legal decoding. Independent disassembly may revise these judgments with a supported new constraint. Six ready combined leads remain; overall work should continue through review.
