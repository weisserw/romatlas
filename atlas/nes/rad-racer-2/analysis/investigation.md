# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly · pass-001

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

| Physical bank | Code | Noncode | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 2 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 3 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 8192 | 0 | 0 |
| PRG 5 | 2440 | 5752 | 8192 | 0 | 1902 |
| PRG 6 | 4520 | 3672 | 8192 | 0 | 2347 |
| PRG 7 | 4404 | 3788 | 8192 | 0 | 2833 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 11364 | 119724 | 131088 | 0 | 7082 |

No incoming leads. Initial vector traversal in context [0,1,6,7] yielded 23 static candidates with no diagnostics. [Contextual traversal](d1/graph.py) extends using observed physical instruction roots, official branch targets, local calls and sequential flow. [Annotations](d1/apply.py) give each physical interval and rationale, also preserved in the [checkpoint](../maps/pass-001.json). Replaying annotation requires the empty initial state. Never reset current work to rerun it. Each emitted instruction length checked with analysis.decode. No overlapping instruction boundaries or unofficial paths encountered.

* PRG 6/7 occupy $C000 and $E000. Reset $F2C7 clears MMC3 select. $F08C and $F091 select registers 6/7, and direct IRQ/NMI writes also keep PRG mode clear. Static fixed-slot views intentionally leave switchable slots unknown. Three cross-window call sites are reset $F2E6 and two sound updates $C105/$F773. They explicitly select bank 5 at $8000 before $8000/$8003. Trace confirms [5,1,6,7]. In bank 5 the two indirect jumps use indexed dispatch. $8211 consumes 32 words at $8214 for opcodes $E0..FF. All 32 targets implement parameter updates, sequence reads, loop/branch logic or channel exit using shared offsets and $81FC continuation. $85C3 targets $85DF/$861A twice in its three words, matching the phase reader. Natural selection of every handler remains unresolved.
* PRG 0/1 have aligned ascending, graded and binary grids, HUD rows and short repeated records. $D46C forms $A000 plus absolute input times 128. Banks 2–4 include eight stage strips, maps, stage event pages, text and credits. $F19E switches bank and writes the source pointer through $2007 to the length in $35/$36. $EF06 places the last $40 bytes of bank 5 in the map attribute area. PRG 5 streams contain repeated commands, note bytes, envelope sequences, pointers and zero tails. In fixed code gaps, paired pointers and four-byte mirrored sprite records dominate. Apparent JSR at physical AC51 lies in music commands, and JMP shapes at D8A8/D8FC repeat at tile and attribute positions in four-byte records. Physical D478..D47B is weaker semantically but $A8 00 / $58 00 match the immediately preceding lateral constants, between RTS and $D46C with no incoming code edge. No named consumer assumed. Header and separate pattern backing follow iNES size fields. Generic fields retain uncertain meanings.
* [Scenario log](scenarios.json) links sampled roots as file offset, CPU address and effective four-slot array, final state and frames. Zero detail capacity intentionally drops all event detail. Aggregate drops zero across saved windows. 3394 accepted unique ROM opcodes, 463 only from RAM-edited branches. Earlier 3 s full tracing probe timed out. First full title capture abandoned due to client pagination loop, then fixed by stopping at total. Earlier button/pressed calls supplied no buttons under the NES schema. These menu attempts remained on title and are recorded with corrected effective releases. Use [fast.py](d1/fast.py) and [rpc.py](d1/rpc.py) with full buttons arrays.
* $C247 increments $12 modulo 16 on B release. $C253 checks mask $50, sets $0A stage and $0F practice bit. Natural [Stage 8](d1/final.png) reached [race](d1/lastdrive.png). Artificial $12=$0C at boot selects [Stage 5 night](d1/night.png). $F3B6 branches on $3A and zero $5F to timeout, tested from turn. $F3C1 checks $4C to enter $F3F6. Setting $4C=1 and $5F=0 from lastdrive led through the [finish](d1/goal.png), stage increment at $F46B, $0E ending mode and [congratulations](d1/end.png), with observed $F495 and $FA00. Intermediate transitions inferred from code outside sampled windows. No arbitrary register edits needed.

[Verification](pass-001-verification.json) passed internal and portable validation and whole-file rebuild. No residual classification ranges. Full commentary and editorial review pending. See [toolkit report](toolkit-issues.md), no toolkit issues found.

### Round 1 redirect

[Decision record, recipes and residual questions](redirect/r1/README.md). Historical pass-001 provenance unchanged. Artificial checkpoint and credit hold supplement the first round. No structural leads or residual gaps.
