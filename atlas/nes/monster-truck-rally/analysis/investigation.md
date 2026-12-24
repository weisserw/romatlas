# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly — pass-001c
Baseline inspected and verified once. Empty leads.json, no inherited IDs. [Scenarios](scenarios.json) contain input, snapshots and gains. Local d1/*.run hold recipe, ending state, trace summary and physical ROM fetch offsets. Detail capacity zero intentionally drops detail, accepted aggregate drops zero. First all-event startup probe hit 10 s at 28 frames (title.ppm), excluded. Two initial coverage requests exceeded pagination limits, so race/events snapshots were retained but their traces excluded. Hill long attempt interrupted, repeated in shorter chunks. play.py enables instruction aggregates on + segments, clears between routes, steps up to 31000*n+30000 ticks in 60 s per segment. Initial menu and select boot steps used same budgets. Reassert buttons on import. No ROM edits.

R1-CFG verified. Physical CPU address minus $7FF0, mapper 3 fixed [0,1,2,3]. analysis.pointers on $800A file yields NMI $C00B and reset/IRQ $B9A7, matching DMA/RTI and SEI/stack/vblank setup. Static discover_context 16000 budget yielded 1260 candidates and indirect stop $B45D. [cfg.py](d1/cfg.py) independently expands analysis.decode successors from these entries, saved accepted fetches and [dispatch roots](d1/roots.py) within fixed PRG. [Listing](d1/listing) stars sampled instructions. Zero conflicting boundaries, only official operations. Exclude fallthrough into status data at $9EA5 after nonzero LDA/BNE, likewise $9E8E. Menu callbacks validated via $B9EA RAM JMP opcode install, $E10E setup, $E189 horizontal, $E1EA vertical and $E219 action copies at descriptor offsets 0,8,2,4. $9385 selects submenus 1..7 and $BD86 selects results. Handlers return or tail-transfer with menu state. $B451/57 parallel arrays dispatch sound handlers with same indexed channel stores and shared continuations. RAM $0433 itself never classified. Static-only alternate entries include $9E8C loading status 1 into shared $9E78 compare/store, $C1C8 parallel coefficient pointer setup mirroring $C1B4, $CC0E X counted $2007 fill, $CC21 Y repeats X=60 frame waits, $D3B7 initializes X for adjacent sprite clear. No caller claim.

R1-DATA verified. [Gap inspection](d1/gaps) before data edits and [build.py](d1/build.py) list boundary evidence. Compared adjacent control flow, indexed reads, menu layouts, recurring sequences and code markers throughout long intervals. Large $8000/$9EA5 spans contain patterned tile runs and translations, precise internal partition unresolved. $D2EA/F2 add offsets at $C01F to $F8D6 for sprite tuples. $F6C3 loads track pointers, $CEAC writes matching bank bytes. CHR classified as cartridge graphics section, no individual tile usage asserted. Structural roles and region evidence recorded via map.annotate, static only outside sampled code.

R1-PLAY verified partial. $9BC2 preserves event for Rally $AD=10. $D851 compares laps $03E4+x against $07A5. $BD74 waits on $BF9B so cleared five sound bytes after marking both finished. $9BDE uses heat counts $9C13, increments $0792 and returns zero at 10. Artificial final Combo as Rally reached that terminal path and Select returned to menu. Early Hill shortcut stalled in normalization loop, unconfirmed second event. Avoid repeating with zero timer. No additional code incentive for further race permutations.

R1-RTS deferred to redirect. File $7848 and $7F74 (CPU $F838 and $FF64) isolated $60 each, following unconditional transfer or return. No direct incoming edge or clear non-code run. Check alternate entry references, pointer arithmetic or shared routine epilogue convention independently before deciding. Decoder alone insufficient.

## Round 1 disassembly handoff — incomplete
ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Code / data / unknown by 8 KiB PRG bank, followed by header and CHR

- 0 — 2027 / 6165 / 0
- 1 — 2863 / 5329 / 0
- 2 — 6833 / 1359 / 0
- 3 — 6376 / 1814 / 2
- Header — 0 / 16 / 0
- CHR 0 through 3 each — 0 / 8192 / 0

614 regions with evidence, 18099 code bytes. Execution sample 4426 distinct ROM instruction starts (3543 natural, 883 additional artificial), 9695 instruction bytes. Full editorial review pending. No prior leads. See [investigation R1](investigation.md), [routes](scenarios.json), [listing](d1/listing) and [map builder](d1/build.py). Natural Combo, Rally Hill Climb and builder. Artificial tug and terminal Rally results returned to menu. Redirect should review isolated $60 at physical $7848 and $7F74 before inferring code. No remaining easy direct paths.

Internal map validated and saved, [current map](../maps/current.json) validated and [pass-001c](pass-001c-verification.json) rebuilt [source](../generated/pass-001c/game.asm) byte-identically, ROM SHA-256 e50c59d6e7347fbe7c63ef0b46aa1eba525d35e8545bdb00c66d060d022be703. Earlier pass-001 and duplicate pass-001b superseded by corrected sprite offset label. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## R1 redirect — pass-001c
[R1-RTS review and progression findings](redirect/r1-contract/review.md). Both singletons remain ambiguous. Zero proposals and no productive remaining avenue identified. [Updated routes](scenarios.json) include the corrected Hill transition and Draw Bridge position shortcut.

## Pass-002 conclusion

The user explicitly authorized a batch exception to structural proof for the entire remaining physical complement `[[30792,1],[32628,1]]` in decimal offset and length pairs. Both bytes are $60 in fixed PRG bank 3. At CPU $F838 the ramp jump bypasses the byte. At CPU $FF64 the sprite loop has already returned, and apparent references are packed movement values. The [rejection review](redirect/r1-contract/review.md) leaves a spare byte and a redundant return plausible at each location.

Regions 615 and 616 record generic Data with Manual provenance and zero confidence. Their meanings and possible execution remain unknown. The [map](../maps/current.json) covers 65552 bytes, including 65550 evidence-backed bytes and these two exceptions. The [checkpoint](pass-002-verification.json) tests fidelity only. No additional reachability or structural evidence was obtained.
