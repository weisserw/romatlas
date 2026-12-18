# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 — Genghis Khan NES

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural classification complete for this pass. Readability, editorial review, full gameplay and compatibility are separate. No incoming leads. The initialized empty internal store was loaded, [baseline](baseline-verification.json) was verified once and no baseline regions were imported. [Internal state](state.json) and [portable map](../maps/current.json) passed validation. [pass-001 verification](pass-001-verification.json) confirms byte-identical [source](../generated/pass-001/game.asm) from the [frozen mapping](../maps/pass-001.json). Map SHA-256 05d15acc772f959b1efd59889a332f1ffd1dbfc18ac88b2a547aa82ffbe3820f. Input/rebuild SHA-256 ada7066d9e71a81310fff78bc7037126798018a69dc2b92382c3cbdcd9b243b3.

[Counts](r1stats.py) use the sorted physical intervals, checked for exact adjacency. All 2,254 regions have evidence. Native code 10,348 bytes. Non-code 251,812 bytes includes Data 251,266, Text 498 and Image 48. This includes interpreted program streams as data for the 6502, not passive assets. No unknown complement. Static and observed provenance remain distinct. See [investigation](investigation.md) and [replay checklist](scenarios.json). Natural accepted opcode starts numbered 1,275 at startup and 341 additional during World Conquest setup. Artificial victory contributed 204 further starts and unification one more. Union 1,821 starts covering 3,997 native instruction bytes, 477 artificial-only. These measurements cover four short trace windows. No aggregate loss. Zero-capacity detail was intentionally discarded.

The remaining task is full source commentary and independent structural review, including the interpreter boundary model, null module headers and asset pools. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no blocker or confirmed bug.

| 8 KiB PRG | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 339 | 7853 | 8192 | 0 |
| 1 | 111 | 8081 | 8192 | 0 |
| 2 | 342 | 7850 | 8192 | 0 |
| 3 | 78 | 8114 | 8192 | 0 |
| 4 | 330 | 7862 | 8192 | 0 |
| 5 | 135 | 8057 | 8192 | 0 |
| 6 | 324 | 7868 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 183 | 8009 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 362 | 7830 | 8192 | 0 |
| 11 | 247 | 7945 | 8192 | 0 |
| 12 | 9 | 8183 | 8192 | 0 |
| 13 | 0 | 8192 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 0 | 8192 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 0 | 8192 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 0 | 8192 | 8192 | 0 |
| 20 | 21 | 8171 | 8192 | 0 |
| 21 | 0 | 8192 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 0 | 8192 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 0 | 8192 | 8192 | 0 |
| 26 | 12 | 8180 | 8192 | 0 |
| 27 | 0 | 8192 | 8192 | 0 |
| 28 | 1289 | 6903 | 8192 | 0 |
| 29 | 0 | 8192 | 8192 | 0 |
| 30 | 2878 | 5314 | 8192 | 0 |
| 31 | 3688 | 4504 | 8192 | 0 |

### Evidence and handoff

[Static checks](r1batch.py), [native ranges](r1native.py), [pattern review](r1scan.py) and [RPC driver](r1.py) document the pass. The annotation script is for the original empty store and must not be applied over the saved map. File offsets are 16 + 16384 × page + CPU address modulo 16384. A switchable page n means [2n,2n+1,30,31]. Fixed-only views leave the first two slots unresolved. $C000 establishes MMC1 control $0E and serializes the PRG selection. $C5F0 changes the lower slots. This is not a claim that arbitrary writes preserve every slot.

* Pointer hypotheses at physical $4000A lead to $C0D9, $C000, $C14B. NMI pushes and restores registers, reset initializes MMC1 and stack, interrupt dispatch examines stacked P. Discovery from these plus $EF85 returned 57 candidates, no diagnostics, budget 5000, static only. All starts matched the reviewed native ranges. Direct native branch and call destinations align, including all 33 three-byte interrupt jump slots at $C185. Initially linear $C2EC produced a misaligned branch. $C29D consumes exactly six indexed bytes after RTS, leaving the next service at $C2F2. The $C7F4 pattern upload, $EE51 translation tables, split dispatch tables, extension handler words and $FDDC text are separate barriers. NMI switches to page 14 then calls $8000. Its audio update code is delimited by RTS and the $8509 duration reads.
* All 986 JSR $EF85 stubs follow a module header, a VM return ($CF) or an absolute VM jump ($D6 plus target). The interpreter takes two return words, saves the frame, adds a signed displacement, and dispatches at stub+5. $EFC9 takes the next byte from ($06),Y with Y zero, assembles a target through $F788/$F888 and jumps indirectly. $F6D7 restores a saved frame and increments its saved native return before jumping. $F31D loads a new VM IP. $AC/$E9 dispatch via $F2B9/$F2DC to callable addresses. A raw scan between first and last entries in page 0 gives 974 compatible call-word hits vs 28 other byte matches, so scan hits alone are not boundaries. Page 4 VM calls to $EEF3 also push page 5 addresses such as $946B, $924F, $8D50 and $9941, each independently identified as a VM stub. Bank 0 $8000 reaches $81D8 directly. Null $4C/$0000 slots follow the same repeated module layout but have no valid module destination, classified as header data. This is not an assertion that RAM address zero cannot execute.
* Script regions claim non-native data including local operands and switch tables. Their final bounds are terminal VM returns followed by distinct message, number or graphic pools, or $EDC3 native frame-copy code. Review of long legal-looking alternatives found interleaved VM calls at page 0 $AE3E, a name/word sequence at page 1 $B4C6 and VM branches at page 2 $AC3D. Graphics alternatives show repeating masks, small runs and plane patterns. The page 7 records include names and fixed-width fields. Pages 8/9/B/C include planar and packed content. Page E $8605 onward mixes a null slot, sequence pointers, terminated sound records, graphics and repeated tile maps. These pools are non-code without inferring exact asset or instrument layouts. Uniform FF tails are generic data. All recorded ROM fetches fit the independent native model. Absence of execution was not the criterion.
* [Startup](r1startup.json), [World](r1traceWorld.json), [forced victory](r1artVictory.json), [forced transition](r1artUnify.json) store context-root hits and summaries. The two artificial tests substitute the VM IP at dispatch to reuse the no-argument calls at $B1F6/$B1E6 to $B01B/$B07C in the already initialized bank 0. They bypass the comparisons of $7B7A to $FE/$FD. [Victory](victory.png) shows the year and name. [Horseback](unification.png) shows a partial overlay. The normal order rotation and game date continued to change, but direct ownership edits are unavailable because the NES debugger only writes internal RAM. Do not infer an intact ending return or battle state from this substitution. The remaining war path needs attacker and defender preparation in the campaign model. Further arbitrary VM entry would bypass that preparation. This limits gameplay claims only.

No prior lead IDs to accept, reject or retry. Remaining uncertainties concern meanings, normal reachability and commentary. No toolkit modifications.
