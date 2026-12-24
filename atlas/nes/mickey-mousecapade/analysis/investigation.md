# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded percentage. The one-byte gap is physical [0x7058,0x7059), PRG 3 CPU $F048, fixed CNROM [0,1,2,3]. No incoming leads. [Internal state](state.json), [current map](../maps/current.json) and [pass-001 map](../maps/pass-001.json) identical at handoff. map.validate, stock map validation, generation and byte comparison passed for [pass-001](pass-001-verification.json) and [raw baseline](baseline-verification.json). [Rebuilt local source](../generated/pass-001/game.asm). All 121 regions carry Static structural evidence. Commentary and readability review pending.

| File section | Code | Non-code incl. Text/Image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 0 | 8043 | 149 | 8192 | 0 |
| PRG 1 | 6647 | 1545 | 8192 | 0 |
| PRG 2 | 2534 | 5658 | 8192 | 0 |
| PRG 3 | 1664 | 6527 | 8191 | 1 |
| CHR 0 | 0 | 8192 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 |
| Total | 18888 | 46663 | 65551 | 1 |

[Runtime checklist](scenarios.json) and [manual notes](gameplay.md). Controller-only title, Fun House and all four built-in shortcuts reached five distinct stages. The short chord failed, the 40-frame hold succeeded. [Boss](r1/boss830.png), [ending](r1/ending1039.png) and [game over](r1/gameover929.png) via separate RAM edits. No register edits. Retained sample union covers 3,140 starts / 6,276 instruction bytes, of which controller-only samples cover 2,957 / 5,883 and artificial samples 1,749 / 3,467 with overlap. Every retained start matches a mapped instruction. Lower bounds from 40 sample windows, first 1,000 only on Fun House and Castle action pages. Zero aggregate drops, deliberate capacity-zero detail drops, no cited sample hit budget. Remaining fights, item routes and post-ending screens not pursued after obtaining the distinct stage systems and terminal sequences. No evidence they would distinguish the isolated audio byte. Snapshots and selected captures local in r1/. Free space 23 GiB, scratch 6.3 MiB.

[Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Static evidence and handoff

No lead IDs supplied. [Vector starts](r1/static.json), [extended starts](r1/extended.json) and [references](r1/allrefs.json) use decimal CPU addresses. Subtract $7FF0 for physical PRG file offsets. [Discovery](r1/static.py) from $8000/$8003/$8078 found 7,448 starts / 15,396 bytes under a 20,000 instruction budget. Only unresolved indirect target $BCA7. [Extension](r1/extend.py) produced a combined 9,013 starts / 18,888 bytes with no overlapping instructions. [Map builder](r1/buildmap.py) records exact gaps, boundaries and contracts. This is an initial-state recipe, guarded against reuse on a populated map.

* $8B71..7B selects a little-endian address via object type at $073A,X and calls JMP ($000E). The 75 two-byte entries $BC11..BCA6 end at that trampoline and correspond to six parallel 75-byte fields starting at $BA31 plus the script words at $CB79..CC0E. Handlers return through the caller, share RTS stubs or operate on coherent indexed object state, including calls to $B4A6, $B530, $B548. The property high nibble at $BBA8 selects 0..11 through $964F and $9818. Both push paired return words in high/low order. The twelve-word spans end immediately at the incremented destinations $967C and $9845.
* $ECC2 checks offset below $44 before another high/low push. $EC28..6B gives 34 matched effect vectors, ending at the recurring timer stub $EC6C. $F13B..43 uses inverted stream bytes doubled for eight return slots $F144..53 before $F154. Verified coherent parameter reads, channel state updates, stream advance and exits at incremented destinations. This does not assert that every possible command or object index occurs. Direct static contracts for the additional wrappers and helper entries are attached individually in the map.
* Generic constants checked against references, surrounding routines, repeated pairs or small-value runs, and conflicting control flow. Exact internal schemas left open where unnecessary. Sprite base $DF71 synthesized near $8590, pointer/transform directory to the first record $E0CB. $C279 attribute lookup, repeated tile layouts, object scripts, music and homogeneous suffix separated in the map. CHR bank 1 contains non-pattern tables via PPU $1400, as $DF0F explicitly selects bank 1. Banks 0/2/3 exhibit common planar tiles and stage-specific patterns. No PRG aliases into CHR.
* Redirect question R1-AUDIO. [Source lines 9106–9136](../generated/pass-001/game.asm#L9106) show $F03F initializes X, calls $F0E4, increments X and tail-jumps there at $F045. $F049 starts the NMI music service. The intervening $60 has no ordinary predecessor. Direct references absent. Raw 48 F0 pairs at $B167 and $B187 fall in structured record data. No 47 F0 return word found. Is there an independently supported return contract, computed entry or structural convention discriminating an RTS stub from a one-byte non-code remnant? Check the sound driver's alternate entry and stack conventions. Neither a legal sole opcode nor an unobserved execution establishes the role. This is an easy-gain handoff, no terminal rejection. Broader editorial labels and comments for the full source remain for commentary.

### Round 1 commentary — pass-001

All current regions explained in the [verified listing](../commentary/source/game.asm) and [review records](../commentary/review.json). See [compact commentary handoff](../commentary/progress.md). The source resolves three anonymous tile arrays via immediate pointers and separates 16-pixel groups at $C379 from 32-pixel groups at $C779. R1-AUDIO remains physically [0x7058,0x7059). See [counterexamples and stack contracts](../commentary/uncertainties.md) including the two five-byte event records. No structural map edits or ready lead changes.

### Round 1 redirect — pass-001

[Complement, neighbors, disposition and rejection review](redirect/r1-audio/review.md) on unchanged state 93dc7bb6. Sole residual R1-AUDIO [0x7058,0x7059), CPU $F048 PRG 3 [0,1,2,3]. Code versus data unresolved. No ready leads.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This count includes one user-authorized exception. Evidence supports 65,551 bytes independently (18,888 code and 46,663 non-code, all Static). The exact pass-001 physical complement was [[28760,1]], within the ten-byte limit. State, current map and pass-001 matched 93dc7bb6 and the original 65,552-byte ROM matched workspace SHA-256 before and after.

Only file [28760,28761) = [0x7058,0x7059), fixed PRG 3 CPU $F048 [0,1,2,3], received generic Data via map.annotate (Manual, ID 122, confidence 0). Meaning unknown. The user waived structural proof for this byte only. The $60 between the $F045 tail jump and $F049 service could be a redundant RTS or non-code. No execution or non-code inference follows. [R1-AUDIO review](redirect/r1-audio/review.md) remains unresolved on the merits. No ready [leads](leads.json), no new experiment or reopening. Reused [progression](scenarios.json) through the artificial ending.

| Section | Static | Manual exception | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 16 | 0 | 16 | 0 |
| PRG 0 | 8192 | 0 | 8192 | 0 |
| PRG 1 | 8192 | 0 | 8192 | 0 |
| PRG 2 | 8192 | 0 | 8192 | 0 |
| PRG 3 | 8191 | 1 | 8192 | 0 |
| CHR 0 | 8192 | 0 | 8192 | 0 |
| CHR 1 | 8192 | 0 | 8192 | 0 |
| CHR 2 | 8192 | 0 | 8192 | 0 |
| CHR 3 | 8192 | 0 | 8192 | 0 |

Prior 121 regions unchanged. Internal validation, current and checkpoint map validation and [byte-identical rebuild](pass-002-verification.json) passed. [State](state.json), [current](../maps/current.json) and [pass-002](../maps/pass-002.json) match 59648016. [No toolkit issues found](toolkit-issues.md). Hand off pass-002 for commentary.
