# Redirect round 2, attempt r2-a1 (input checkpoint pass-003)

Target: the lone unknown byte, bank 5 physical 0x14254 (CPU $8244, PRG banks [10,11,14,15]).
Prior record: analysis/redirect/r1-a1 (immutable), handoffs round-1-redirect / round-2-disassembly:
"unreferenced RTS, no discriminating structure; missing fact: a reference".

Retry justification (evidence-policy "Revisit reasoning"): not an unchanged replay. Round 1 only
checked direct callers/branches. This attempt (a) re-examines the premise (can generic data or a
narrower code claim be supported by combined constraints instead of a reference?), and (b) runs
reference forms round 1 did not record: data words, immediate lo/hi pairs and RTS-trick pushes
for $8243/$8244, indexed/absolute bases that could reach $8244, (zp),y page bases, duplicate
copies of the surrounding bytes, a ROM-wide census of dead-after-terminator instructions and of
`jmp abs / rts` layouts, and a census of non-code regions sandwiched between code.
Expected discriminating result: any reference/consumer (decides role), or a ROM-wide idiom
precedent that is independent of the byte value. Stop condition: none found.

Scripts (read-only on ROM/map; run from the workspace root):
- census.py  -> census.json  dead-after-terminator census, `4C lo hi 60` patterns, $8243/$8244 words/imm pairs
- context.py -> context.json indexed bases reaching $8244; non-code regions between Code regions
- ptrscan.py -> ptrscan.json immediate pointer pairs / bank 5+fixed data words in $8145-$8244
- mazes.py   -> mazes-1.json, mazes-2-3-4-5.json, captures/maze*.png  (artificial maze 1-5 visits)

Results: see analysis/handoffs/round-2-redirect.md (rejection review) and analysis/leads.json L-013.
