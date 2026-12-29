# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.


## D1 | Spy Hunter | pass-001

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

| File part | Code | Data incl. image | Classified | Unknown | Fetched instruction bytes incl. operands |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| PRG 0 | 6928 | 1264 | 8192 | 0 | 3577 |
| PRG 1 | 7029 | 1163 | 8192 | 0 | 3236 |
| PRG 2 | 3167 | 5025 | 8192 | 0 | 1595 |
| PRG 3 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 0 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 8192 | 0 | 0 |
| Total | 17124 | 48428 | 65552 | 0 | 8408 |

Loaded initial empty internal store, inspected immutable input and ran [verified baseline](baseline-verification.json) once. Checked internal map.validate, saved [state](state.json), exported [current](../maps/current.json) and validated stock [pass-001](../maps/pass-001.json). [Generated source](../generated/pass-001/game.asm) rebuilt byte-identically to the original SHA-256 per [report](pass-001-verification.json), map SHA-256 1d226721f5eb32cbf5df7f228ba559f051b5e0e9dabb859ae647ba78e2786ac7. Verified all 655 nonoverlapping classifications have structural evidence, exactly contiguous from file 0 through 65551. High confidence in structural classes. No incoming lead IDs, failed leads or pending redirect requests. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Structural pass complete. Source commentary, independent review and editorial work outstanding.

### Structural evidence

All addresses below are CPU hex in fixed [0,1,2,3], offset = CPU − $7FF0 for PRG. Four CHR banks reside separately at file $8010..$1000F, PPU image storage from iNES and CNROM latch $898F with matching ROM bus values. No use claim per tile. At $FFFA NMI $8861 saves registers, drives DMA and restores via RTI. Reset and IRQ $8100 initialize stack, PPU and RAM. Static discovery initially produced unofficial LAS, XAA etc. from false fallthrough after $8A7E. Discarded that interpretation. $8A7E doubles A, pulls JSR return, reads word at return + 1 + 2A and jumps via ($00). Barriers $8410/$8AD8/$8AEB/$8B67/$8BFD have 11/7/7/8/6 words ending at independently linked instructions $8426/$8AE6/$8AF9/$8B77/$8C09. $8B58 wraps eight frames and $8BF6 tests six. Entity handlers return to the shared $8426 loop or common update path. Sprite handlers set offsets, tail-call rendering or progress animation. Selectors and natural use remain separate.

[Graph](d1/graph.py), [static traversal](d1/static.py) and [annotation record](d1/build.py) document the original empty-map pass, not a replay against an annotated store. With validated handler roots, discovery yielded 8197 instructions. Eleven additional static entries supply 111 instructions, with individual contracts and exact endpoints in build.py, notably $8E48/$8E72 phase changes sharing RTS, $CF48/$CFD9 preparatory calls matched to the row renderer, $D236/$D270 alternative tile output matching $D24C. No callers asserted. Final discover_context max_instructions 20000, use_observed false, pages of 1000, 8308 instructions with no budget stop, five expected inline barriers and one indirect jump $8A91. Every direct successor checked against instructions or those barriers. All observed opcodes align. No overlapping decoding. 

[Format checks](d1/formats.py) walk 28 sound pointers, 27 distinct channel lists, 43 stream starts, final FF ending at $CDA0 exclusive, aligned loop targets, and course commands $D84D..$DBE7 with aligned branch destinations. F7 transition descriptor size supported by $D53E and neighboring entries. $88B2 establishes bases for row, tile, attribute, terrain and palette banks. $D194, $D288 and $D306 establish indexed strides. Other data from indexed reads and repeated sprite, motion, fade and PPU records has evidence per region. Exceptions to semantic precision include $A0AA words pointing to code within a motion directory, unconfirmed selection, and the extra palette-like tail $FF30..$FFC4. After direct reference and neighbor review, alternating or repeated bytes at $8004..$80FF, $FD58..$FD6F and $FFC5..$FFF9 classify as generic data. No fill purpose inferred.

### Reachability and handoff

[Scenarios](scenarios.json) specify per-segment replay in [play.py](d1/play.py). Each array is frames, full port 1 buttons (omission releases), optional trace enabled default false. Each object is decimal backing RAM address to byte. Steps use max_operations 100000000, timeout_ms 120000. Restore named file via snapshot.import or continue directly, clear trace and reassert input. [entry.py](d1/entry.py) saves a clean pre-loader branch point. Each segment links local same-build snapshot, frame, RAM, state and hit counts. All completed scenario segments stayed in budget. Zero detail capacity discarded 1723690 instruction details on purpose, zero aggregate drops. A preliminary 140-frame, 20-second traced startup probe timed out and was discarded. probe.py sampled initialization timing from drive. No register patches.

4105 distinct opcode fetch sites, 8408 bytes of instruction spans. Ordinary play 3117 sites / 6308 bytes, RAM-assisted only 988 / 2100. Static only 4203 / 8716. See [gameplay](gameplay.md) for controls and branching. Natural drive and scoring, later bridge roads, river, three weapons, timed attack setup and Game Over sampled. $D4DA/$D46B confirmed course and CHR handling on edited routes. No full loop, unassisted dock transfer or exact revision claim. Unconfirmed airborne sprite, actual selection of every table entry and natural use of uncalled routines need no further disassembly for this pass. Next phase should review the entire current listing, especially isolated contracts, inline barriers and descriptor banks. 
