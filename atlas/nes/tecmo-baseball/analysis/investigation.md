# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001

[Pass counts and verification](progress.md) • [exact gaps](p1/unknown.json) • [runtime evidence](scenarios.json). No supplied lead IDs. ROM classification: 93.36% (122381 / 131088 bytes classified; 8707 bytes unknown).

Page p means 16 KiB, effective banks [2p,2p+1,14,15]. Fixed page 7 has low slots deliberately unspecified on common routines. Startup [0,1,14,15] has reset $FF00, control $0E, jump $C100. NMI $C103 and IRQ $C106 are matching JMP stubs. [Toolkit discovery](p1/discovery.json) from these four roots budget 1000, 46 static candidates and zero diagnostics. [Extended graph](p1/graph.py), [decoder](p1/read.py) and [map plan](p1/build.py) are historical from empty state. Do not reapply to existing map.

* NMI $C18F scales $1D by two to read $C1A0 words. Seven handlers select pages via $C727 before calling, converging on $C1FB. $C73F writes five serial bits to $FFFF. Fixed wrappers also switch before calling. Graph follows direct calls, continuations and branches, stops at jumps/returns and separates 38 dispatch arrays including $9546 on page 4. Paired loads before indirect jumps, adjacent word runs, aligned handlers and state updates constrain arrays. Page 2 $80AC ends before an isolated RTS. $B4B2 and $B929 have parallel twelve-word lists followed by matching helper code. No conflicting instruction overlaps found. The graph.py standalone summary precedes $9546 traversal and extra routines. Build checks discovery lengths, trace addresses and slots. Extra routine evidence includes shift arithmetic and symmetric pad inputs. Natural use open.
* [Gap inspection](p1/gaps.py) and [instruction screening](p1/probe.py) supported comparisons against operands, neighbors and repeated layouts. $C2DE/$C2E3 streams 16 pages via ($1B), overlapping CHR RAM uploads on pages 0 and 1. Page 1 $A100 transfer also copies title code. Generic regions include palettes, sprite groups, tile strings, word ramps and curves. Exact organization open. Fixed $E000..FEFF resembles DMC data given alternating-bit bias and page 6 $A4D2 writes, sample assignments unproven.
* Each trace detail buffer had zero capacity by design, aggregate drops zero. Startup timeout and singular-input mistake superseded by [clean replay](p1/game.py) and [NES-01](toolkit-issues.md). All four trace windows fall within static graph. Edits start from [pitch snapshot](p1/pitch.snap). At $A3CA, $21>=8, $22 odd and $347>$348 trigger series win count and result mode. [Game over](p1/after.png) and [title](p1/finish.png) confirmed. Alternative mode and field tests also stayed inside the graph.

### Redirect questions

1. Page 4 $B142..BEFF matches page 5 exactly through field code and data. Page 3 $B04E..BEFF matches page 2 except $B80C and $B812..14, starting at operand of $B04D after page 3 $B046 indexed values. Page 3 $8080..80FF mirrors page 2, cutting a dispatch array. Page 1 $ADF0..B0FF matches page 2 $84F0..87FF except $B06F, beginning mid-LDA and referring to unrelocated addresses, also within PPU transfer. Align complete blocks and records, test external call contracts under actual destination contexts. Unclear how much is truncated residual code versus coherent entries. No corresponding play route identified. Page 2 $BEB2..BEFF shows repeated ten-glyph runs intermixed with instruction tails past intact $BEA8 string. Compare narrower spans.
2. $BF00 and $BF80 copies, fixed $FF80, and $8080 on pages 4..6 contain mapper control sequences. Evaluate high-slot alias before and after INC reset separately. $FF00 copy could transition to fixed page during RMW, and $FF80 variants program $0A then jump $8100. Need split view and physical role proof. Only page 7 $FF00 assigned.
3. Single-byte RTS/NOP gaps pages 2,3,5 at routine seams. Check analogous null handlers and alternate entries. Ordinary handoff with productive research left.

[Verification](pass-001-verification.json) byte-identical, internal and exported map validated. Per-bank pass-001 counts below in bytes. Header separate 16 data.
| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 0 | 8144 | 48 |
| 2 | 0 | 8192 | 0 |
| 3 | 452 | 6908 | 832 |
| 4 | 5631 | 2559 | 2 |
| 5 | 4485 | 3581 | 126 |
| 6 | 6847 | 1216 | 129 |
| 7 | 1680 | 2702 | 3810 |
| 8 | 5588 | 2580 | 24 |
| 9 | 0 | 4626 | 3566 |
| 10 | 6664 | 1502 | 26 |
| 11 | 6634 | 1510 | 48 |
| 12 | 3299 | 4869 | 24 |
| 13 | 1204 | 6940 | 48 |
| 14 | 3883 | 4309 | 0 |
| 15 | 24 | 8144 | 24 |


## Redirect r1-copies

[Pass-001 ledger, comparisons and limits](redirect/r1-copies/handoff.md) and [six proposals](leads.json). Compare static roles independently of execution, particularly $8080 control transitions and the mixed message tail. Four unproposed singleton seams remain. No map updates.

## Pass 002 · incomplete

ROM classification: 100.00% (131084 / 131088 bytes classified; 4 bytes unknown).

51,707 code and 79,377 data including the separate 16-byte header. The percentage rounds up. All 426 regions have Static evidence. Preserved all 333 earlier regions and accepted 93 additions from [six verified leads](leads.json), +8,703 bytes. No new execution claims. Reused [broad gameplay](scenarios.json) through artificial series victory and title return. Accepted samples unchanged at 1,369 opcodes covering 2,834 bytes including 1,962 natural. No remaining progression obstacle tied to a gap. Replaying other controller modes or forcing lone opcodes would not distinguish the candidate roles.

[Validation and counts](p2/results.txt) • [frozen map](../maps/pass-002.json) identical to [internal state](state.json) and [current export](../maps/current.json) • [verified source](../generated/pass-002/game.asm) • [byte-identical report](pass-002-verification.json), ROM SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. [Toolkit issues](toolkit-issues.md) has one suspected documentation bug NES-01, workaround available, no blocker or new findings.

| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 48 | 8144 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 500 | 7692 | 0 |
| 4 | 5632 | 2559 | 1 |
| 5 | 4563 | 3629 | 0 |
| 6 | 6928 | 1263 | 1 |
| 7 | 4138 | 4054 | 0 |
| 8 | 5612 | 2580 | 0 |
| 9 | 2410 | 5782 | 0 |
| 10 | 6688 | 1502 | 2 |
| 11 | 6682 | 1510 | 0 |
| 12 | 3323 | 4869 | 0 |
| 13 | 1252 | 6940 | 0 |
| 14 | 3883 | 4309 | 0 |
| 15 | 48 | 8144 | 0 |

[Independent destination decoding](p2/review.py) uses pass-001 and [saved reference descriptions](p2/parallels.json) from commentary. The [redirect comparisons](redirect/r1-copies/results.txt) reproduced exactly before edits. Low views [2p,2p+1,14,15], fixed high page with low unspecified. [Mapper transitions and boundaries](redirect/r1-copies/handoff.md) checked against the configured mapper. Static encoded fragments only. Foreign low targets and successful startup remain open. No unchanged retry needed.

* R1-field verified (+3518). Retouch comparison uses A, branches through three bases or clears restrictions. All 138 branches and 63 local jumps/calls land at destination instructions. Preserved miniature record cuts and arithmetic contracts, split shared 55-byte suffix after catch pair.
* R1-results verified (+3684). Two residual operands after stamina ramp, ORA consumes A. Verified 52 branches, 62 local calls/jumps and 58 aligned words across nine dispatchers. $B80B sets delay $64 then stores sound 1 and rejoins stage transition.
* R1-selection verified (+129). Scaled phase and stage loads plus immediate RTS convention at ten other dispatches support both null slots despite no selecting word. Last page 3 low byte stands alone.
* R1-transfer verified (+784). Page 1 serial select, $A100 plus sixteen Y wraps at $C2DE to roster start proves pattern source through $B0FF. Unrelocated calls and truncated instructions support displaced menu remnants.
* R1-message verified (+156). Three tails align with ten-glyph repeats per page. First two set length ten for $C855. Third stores A and calls $C843, lineup wrap with X, so infer only surviving instructions. Sound-like suffix generic.
* R1-reset verified (+432). Compared all 18 sequences to fixed reset and serial model. $0E preserves low page, $0A changes view before final loop exit. $8091 differs on page zero. No local final JMP execution inferred.

[Seam checks](p2/seams.txt) from [script](p2/seams.py) leave four singletons by file offset and page. 37400 (2 $9208), 50715 (3 $860B) and 84243 (5 $8903) follow JSR/RTS with another $60. The two page 6 parallels are near copies of one another with direct callers to the second RTS. No common dispatch layout here. A redundant function exit and a leftover byte both fit. 82210 (5 $8112) is $EA between terminal JMP and explicitly targeted $8113. Alignment intent and alternate entry unresolved. No local/fixed word including return-minus-one, direct high alias call or supported index identifies these. Nearby indexed bases on pages 2 and 3 require indices well beyond the adjacent tables. No basis for declaring generic data or inferring execution. Revisit with independent layout or entry evidence.

## r2-exits · pass-002 redirect

[Rejection review and ledger](redirect/r2-exits/handoff.md) compare terminal returns, jump slots, NOP placement and contact-window domain. No positive structural proposal or fresh gameplay route. Four singletons remain ambiguous.

## Pass 003 · disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Before editing, the [pass-002 report](pass-002-verification.json), frozen map, internal state, export and ROM hashes matched. The exact complement was four one-byte gaps, within the ten-byte limit. The user explicitly authorized generic Data of unknown meaning for these four physical file offsets only, waiving structural proof for them. Added Manual IDs 427–430 via map.annotate, without labels or execution views. The 0.5 confidence marks unresolved ambiguity. All 426 Static regions remain identical. All 430 regions have evidence notes. Of 79,381 data bytes including the 16-byte header, four rely solely on this exception. Code remains 51,707 bytes.

[Previous review](redirect/r2-exits/handoff.md) and [comparisons](redirect/r2-exits/results.txt) still apply. CPU aliases use effective PRG slots in ascending CPU order.

* 37400, $9208 [4,5,14,15]. Name printing already returns. A spare return and a residual byte both fit.
* 50715, $860B [6,7,14,15]. The contact test returns and the bounded bands start one byte later. Spare return versus remnant remains open.
* 82210, $8112 [10,11,14,15]. The jump selects $8113. A skipped NOP prefix and spacing both fit.
* 84243, $8903 [10,11,14,15]. Catch paths share the preceding exit. An extra return and a remnant both fit.

No lead changes. All six [R1 leads](leads.json) remain verified and r2-exits produced no proposal. Reused [gameplay](scenarios.json) through artificial victory and title return. No new execution claims or inputs. Prior samples span 1,369 opcodes and 2,834 instruction bytes, including 1,962 natural bytes.

| Physical 8 KiB | Code | Data | Unknown |
|---|---:|---:|---:|
| 0 | 0 | 8192 | 0 |
| 1 | 48 | 8144 | 0 |
| 2 | 0 | 8192 | 0 |
| 3 | 500 | 7692 | 0 |
| 4 | 5632 | 2560 | 0 |
| 5 | 4563 | 3629 | 0 |
| 6 | 6928 | 1264 | 0 |
| 7 | 4138 | 4054 | 0 |
| 8 | 5612 | 2580 | 0 |
| 9 | 2410 | 5782 | 0 |
| 10 | 6688 | 1504 | 0 |
| 11 | 6682 | 1510 | 0 |
| 12 | 3323 | 4869 | 0 |
| 13 | 1252 | 6940 | 0 |
| 14 | 3883 | 4309 | 0 |
| 15 | 48 | 8144 | 0 |

Internal map.validate passed before and after edits. [Saved state](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match SHA-256 c8f7a0ffab807fe2db8613d58b9f292c97db0204da9137e3c19871e665b7e758. [Generated source](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) with ROM SHA-256 b319f1e86f626c90a122388f3d807c26d87d2cf7c9f1b358dc00289ec0aa571b. [Toolkit report](toolkit-issues.md) retains NES-01, one suspected documentation issue with a buttons-array workaround. No new issue or blocker. Next review the full current source and update the four boundary notes before final editorial acceptance.

The exact user-authorized exception in decimal physical file offset and length is `[[37400,1],[50715,1],[82210,1],[84243,1]]`. The four Manual assignments close map coverage only. The structural evidence still covers 131,084 bytes.

[Round 3 closure](redirect/r3-closure/handoff.md) confirmed the partition and retained the prior rejection findings. [Editorial acceptance](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) completed the pending review at pass-003.
