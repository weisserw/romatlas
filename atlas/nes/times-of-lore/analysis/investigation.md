# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 · incomplete

ROM classification: 99.99% (131080 / 131088 bytes classified; 8 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2536 | 5653 | 8189 | 3 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2225 | 5964 | 8189 | 3 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29747 | 101333 | 131080 | 8 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and rebuilt byte-identically. Pass map SHA256 49a29438bb39686a641877acc07cd753d06f1db3bc2a8ce68c213ce32dcf33c5, [internal](state.json), [export](../maps/current.json), [frozen checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). 208 annotated structural regions, all Static. No incoming leads. No editorial review claimed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Vector and bank dispatch analysis plus local record and lookup inspection. [Scenarios](scenarios.json) link physical opcode aggregates with effective banks. Unedited routes sampled 3,455 unique opcode starts spanning 7,222 instruction bytes. Combined with artificial branches, 5,624 starts spanning 11,738 bytes. Encountered inn, menu, world, two dungeon layouts, later interiors, Abbot removed by Sphere, medallion pickup, ending including final loop, and death. [Gameplay](gameplay.md) and [ledger](investigation.md) retain recipes and open questions. Exact unresolved file intervals inclusive are $002DF–002E1, $0AAC2–0AAC4, $1F1F3, $1F728. Redirect should evaluate the alternate tail contracts and check indirect selection before deciding the two standalone returns.

### Evidence and methods

Physical offsets include 16-byte header. CPU addresses in this section use UxROM 16 KiB selectors b mapping to [2b,2b+1,14,15]. Fixed code uses null low slots where callers vary. [graph.py](graph.py) and [checkg.py](checkg.py) preserve candidate roots and [classify.py](classify.py) the pass decisions. Historical scripts assume an empty starting store for classification. Do not reapply over current state. map.load restored the initialized empty state. NMI C26B saves registers, reset C000 disables rendering and waits on vblank, IRQ C30B resets stack and jumps to C0B9. analysis.discover_context with all three roots, [0,1,14,15], use_observed false, max_instructions 5000 returned 37 visited, no diagnostics. Conservative mapper invalidation motivated local expansion across fixed addresses. Bounded direct CFG with toolkit opcode modes from these three roots identified 9,897 bytes fixed. Reject unofficial/BRK paths and overlapping starts. No instruction collisions in accepted set. C037 and C2C4 select b0 before 8000/8003. C311 saves previous selection, C316/320/32A load b5/6/2, C337 and C340 recover results and restore bank. Low targets resolved under those contracts and in-line mapper stores such as D142 and D1EE. CF8C selects b5 through menu processing, including D0xx and D3xx calls operating on the same item and conversation arrays. Returning to low code depends on preserved or restored bank. This closure yielded 22,032 bytes.

Additional entry evidence includes matched wrappers (FC15, FC78, FCAB, CF51, E460), C92E four JMP stubs to scrolling paths, C388 stack reset and incrementing sound command loop, DC30 calls two immediate returns. Inn trace supports C73E player position calculation. Area43 supports EA21 actor timer. Audio indirect jumps through F0 at 812F and 84BA use LE destinations at 8135 and 8AB4. Channel handlers edit 0700+x, consume stream via FD and converge on 8113 or unwind saved return. Sound selectors load F0/F1 and channel X for 8345/89BB. Menu 9F63/A051 indexed by 58 stacks high then low for RTS, two 7-way tables bounded by handlers. A910 scans sign-terminated 05BE, A92B compacts 05CE, A1F1 pickup path calls D17B and waits for input before FCAB. D3D6 and E5FB/E64A/EDC7 use split return targets plus one. E676/EE80 are immediate returns demanded by default entries, adjacent distinct handlers update per-actor fields, bounding boxes and visibility. F635 and F6A4 use indexed F66A/F687 bounds with carry result from FA29. AA00 origin calculation, AA66 tile checks and AC24 use paired RAM fields and A900 properties. All regions retain Static provenance even if sampled. References and endpoint review in classify.py include small lookup barriers, large data bank windows checked by block patterns and searches for code signatures and calls to fixed code, tiled graphics and screen runs, audio envelopes, character and ending strings, trailing FF runs. Generic Data makes no more precise format claim.

### Experiments

[probe.py](probe.py) uses configured serve, unit frame, max_operations 100000000 timeout_ms 60000 per segment. Preliminary 220-frame full trace at 30000 ms timed out at 93 frames on copyright, discarded before fresh start. Instruction tracing capacity 0 intentionally drops all detail. No aggregate drops. Saved JSON includes contextual roots and summaries, cumulative within each branch. Use recorded sample windows only for opcode coverage. Earlier disabled intervals or next PCs supply no coverage. Clear trace before alternative restores. All step calls reassert inputs. Initial title route is neutral until frame 2029. inn.bin at 2617 has released controls and [12,13,14,15]. Branches use the clean snapshot and [trips.py](trips.py), numbers decimal except $hex.

Trip starts with trace.clear and restore inn. All writes use emulator.memory.write, space ram. Trip(99) zeros $052E health. Trip(-1) changes stacked return $01FE to AA FC so the pending frame wait returns to FCAB rather than C11F. The ending uses its own stack and B52E initialization and never returns. For other trips retain return bytes 1E C1 at $01FE, complete one operation (1000 tick bound, 5000 ms), emulator.registers.set stack FD and PC as below, bypassing the wait while supplying the main continuation. Each trip then steps neutral 3/3 and 75. Effective contexts per fetch in scenario JSON.
- Trip(-2) C656 rebuilds world without coordinate conversion. Trip(-3) C637 uses 814B inverse entrance coordinate conversion and fixes the mixed map.
- Nonnegative area IDs except 99 go into $D9. C61D sets mode 1 and calls b6:8000, which loads XY and DA from 8065+5*ID. For 29 and 30 mirror C483 by writing $D8=03, $7A=00, $04DF..04E1=00,00,00 and entering C626. C471 limits entrance matching to 46 records. ID 5 was singled out by the D9 checks in 8D0B and 9000. A32F requires item 0A and nearby actor 36 via A40D. Replacing a byte in 05CE failed, corrected using AD08's explicit 05F3 pointer after restoring near. [Sphere](sphere.png), [defeat](pickup.png), [medallion](get.png), [epilogue](questend.png), [final](lastpage.png). Natural quest access unproven. No need to repeat long gameplay for the four residuals.

### Open questions for redirect

- b0 CPU 82CF is a third consecutive JMP 8113. The last preceding table target 82CC is supported. Check for a separate command alias or dispatch-adjacent stub contract at 82CF, including whether an extra slot beyond 8135's twenty pairs is possible. Redundancy suggests code but the interpreter's Y and stream continuation precondition deserves independent review.
- b2 AAB2 looks like PLP SEC RTS following PLP CLC RTS and PLP RTS. AA81 saves carry with PHP, explicit branches already cover the other two exits. Evaluate whether the third exit implements the remaining result under that same stack contract, independent of selection. No ordinary incoming edge found.
- Fixed F1E3 and F718 each contain 60. The former follows an RTS ending a coordinate calculation, the latter lies between four six-byte position arrays and TAX at F719. No direct transfer in graph. Search split/stacked address references and table boundaries, accounting for target minus one. Neither a lone return nor an absence of calls resolves code vs data.

### r01-exits • pass-001 redirect

[Four dispositions and rejection review](redirect/r01-exits/review.md), [scan](redirect/r01-exits/results.txt), [source lines](redirect/r01-exits/excerpts.txt). Correct AA81 to AA96 for PHP. Alternate tails R01-A/B proposed Static independent of selection. No supported distinction for standalone 60 bytes R01-C/D after checking split dispatches, resource aliases, rectangle indexing and other immediate returns. No unchanged retry warranted.

## Round 2 · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29753 | 101333 | 131086 | 2 |

[Independent checks](pass002.py) and [results](pass002-check.txt) from pass-001. The initial scratch assertion for A omitted the low window base subtraction. Corrected before applying any annotations. Static analysis only. [Prior gameplay evidence](scenarios.json) including the edited ending loop remains unchanged. Deferred routes have no known mechanism to distinguish either singleton. No execution or natural entry newly established.

- R01-A verified at file $002DF–002E1, CPU $82CF [0,1,14,15]. With X restored at $812C, Y at the operand, the jump matches the $EB handler at $82CC for every Y. It preserves stack and X, reads the next event at Y+1 and advances to Y+2 modulo 256. Three exact jumps converge on $8113 immediately before the multiplier called at $8727. The cursor contract and independent upper bound favor an alternate skip over padding. No command $E0–FF selects this copy.
- R01-B verified at file $0AAC2–0AAC4, CPU $AAB2 [4,5,14,15]. After PHP at $AA96, the right test balances its optional Y save and call. PLP SEC RTS restores status then forces carry, completing clear, preserve and set for either saved carry. $FC26 saves results through bank restoration for BCS at $C757. Calls from $AA91 and $AAA6 fix $AAB5 as the next entry. This exact stack and result convention supports code over a literal. Branches select only the other exits.
- All adjacent handlers and downstream continuations already classified. [R01-C/D](redirect/r01-exits/review.md) stay blocked in [null,null,14,15]. File $1F1F3 ($F1E3) follows a complete return, file $1F728 ($F718) follows the sixth element of the fourth pickup array. Neither single $60 distinguishes code from detached data. Preserve the rejection review unless new control or layout evidence emerges.

210 Static regions. All pass-001 regions preserved. map.validate succeeded. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA256 dbcdf78705807655f4bbee1fcff314b026d9c73365a44ab025e1ee015b7a3483. [Fresh verification](pass-002-verification.json) rebuilt [source](../generated/pass-002/game.asm) byte-identically. Commentary refresh pending for the two new labels SkipSoundArgumentAlt and ForceTileCarrySet, then redirect review. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · pass-003 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1210 | 8190 | 2 |
| Total | 29753 | 101333 | 131086 | 2 |

**R02-E verified, correcting pass-001.** Only evidence in regions 177 and 178 changed via map.annotate, fixed [null,null,14,15]. [Independent check](pass003.py) and [results](pass003-check.txt). Replay at $EDC7/$EDCB pushes high then low from the nine split pairs at file $1EE7E–$1EE8F. RTS adds one. Slots 0, 2 and 5 give $E676, slots 3 and 4 give $EE81. The earlier statement that defaults demand $EE80 is false. None of 0–15 gives that address, including the seven hypothetical overruns. Index 6 branches away before TAX. [Direct edge review](redirect/r02-boundaries/results.txt) and the generated source supply no direct selection.

Retain file $1EE90 ($EE80) as Static code. The live and replay interpreters put a continuation ($E604 or $EDD5) below the target, pass A as operand and Y as slot, and share seven of nine command destinations. Live and behavior tables both encode $E676. Both blocks end in RTS immediately before a separately selected TAX handler ($E677 or $EE81). This precise parallel supports an alternate no-op return over an isolated literal. Selection remains unresolved. All handlers and continuations already classified. Commentary should qualify IgnoreInitialCommand and identify the shared default.

[R01-C/D review](redirect/r02-boundaries/review.md) remains applicable. File $1F1F3 ($F1E3) follows a balanced return. File $1F728 ($F718) follows the fourth six-entry column. Neither has a matching dispatch contract or a data pattern distinguishing the isolated $60. Reopen only with independent layout or transfer evidence. [Prior scenarios](scenarios.json) include the assisted ending loop. Deferred routes lack a mechanism to distinguish these bytes. No new execution. Unedited coverage remains 3,455 starts / 7,222 bytes and combined coverage 5,624 starts / 11,738 bytes.

210 Static annotations. map.validate succeeded. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-003.json) SHA256 2f94b26c80013714cef58c42a57f0b6b2c4ed70a34b651441618481ee18b2619. [Verification](pass-003-verification.json) rebuilt [source](../generated/pass-003/game.asm) byte-identically. [Report](toolkit-issues.md) — no toolkit issues found.

## Round 4 · pass-004 · disassembly complete under batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic Data with Manual provenance and unknown meaning only for the exact pass-003 physical complement [[127475,1],[128808,1]], subject to a ten-byte cap. Verified two bytes, then added regions 211 and 212 via map.annotate. All 210 Static records unchanged. Manual confidence 0.5 reflects the unresolved interpretation. In fixed bank 15 [null,null,14,15], R01-C at file $1F1F3 ($F1E3) follows a balanced return and R01-D at $1F728 ($F718) follows four pickup columns. Either $60 might be a standalone RTS or a detached literal. The [prior review](redirect/r03-review/review.md) stands. No further research or execution. Unedited coverage remains 3,455 starts / 7,222 bytes and combined 5,624 starts / 11,738 bytes.

| Physical 8 KiB | Code | Data incl. text and padding | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 2539 | 5653 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 2228 | 5964 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 715 | 7477 | 8192 | 0 |
| 11 | 3483 | 4709 | 8192 | 0 |
| 12 | 4579 | 3613 | 8192 | 0 |
| 13 | 1640 | 6552 | 8192 | 0 |
| 14 | 7589 | 603 | 8192 | 0 |
| 15 | 6980 | 1212 | 8192 | 0 |
| Total | 29753 | 101335 | 131088 | 0 |

Internal and exported validation passed. [State](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-004.json) share SHA256 5b0f433c0b1819457af23f4033ec6c33178773dfcb9efccbea9e23e55a7f47a3. [Verification](pass-004-verification.json) rebuilt [source](../generated/pass-004/game.asm) byte-identically. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary should retain both uncertainties.
