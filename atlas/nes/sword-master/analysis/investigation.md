# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Pass 001 results

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

|Physical unit|Code|Other classified|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|4677|3514|1|2095|
|PRG 1|0|8192|0|0|
|PRG 2|0|8192|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|2130|6061|1|1965|
|PRG 5|3630|4561|1|0|
|PRG 6|5376|2813|3|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|0|8192|0|0|
|PRG 12|1|8190|1|1|
|PRG 13|7680|509|3|613|
|PRG 14|5948|2237|7|929|
|PRG 15|7890|300|2|3532|
|CHR 0–15 each|0|8192|0|0|
|Total|37332|224809|19|9135|

4390 distinct physical instruction starts in [scenarios](scenarios.json), 9,135 bytes observed including artificial scenarios. Static code 28,197 bytes. All 585 regions have structural evidence, 74 have labels. Editorial review pending. No incoming leads. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical. Internal validation and portable map validation passed. [Map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [flow](pass1-flow.json). Incomplete. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence for pass 001
All intervals are physical including the header unless CPU notation is given. [Candidate review script](class1.py) and [instruction index](pass1-flow.json) retain offset to [CPU address, PRG slots, predecessor or root tag, length]. An observed start can also acquire a static predecessor tag during traversal. Use the map for provenance and the saved scenario contexts for exact observations. Each map view selects one supporting context per alias. Fixed code uses null for unspecified switch slots. Do not replay these one-pass scripts against a later map.

* Inspection and baseline confirmed PRG $10–2000F, CHR $20010–4000F. NMI/reset/IRQ at E100/E000/E175 have register saves, hardware initialization and interrupt returns. Static analysis.discover_context with 5000 budget, [0,1,14,15] and no observations returned 38 candidates with no diagnostics or truncation. Subsequent analysis.decode traversal combined those vectors, physical fetches and supported bank contracts. Followed local direct control and fixed targets with no cross-switch guesses. Fallthrough of FF66 sleep resumes via FF3F. No inline arguments at its call sites. FF7D uses ECA2/X words, constructs synthetic return frames so add one to analysis.pointers hypotheses. Even indices 00 through 10 lead to coherent main, display, background, demo, player, object, pause and wait routines. Encoded start of last wait coincides with end of table.
* FFD1 writes MMC3 using $84 and $85. E19C sets R6/R7=4/5 for the three audio entry jumps. 826F masks four bits before consuming the 16 command targets at 8283. All handlers update channel state, consume commands or rejoin the sequencer. Sample setup at 82A3 and 87B5 explains packed C000 data through C780 inclusive. The sample ranges overlap and cover the full interval together. No inference of playback for the duplicate. The music stream spans the nearby bank boundary. Historical code in bank 5 begins at the exact matching TXA of bank 0 A457. Later duplicated handlers survive at offset +1B45 of banks 0 and 5 and +1020 of bank 6. All such instructions were compared against bank 13 with aligned boundaries, not treated as executed.
* F947 selects bank 0 at A000 and uses A000 for screen loading. EDCE player task calls its colocated A9E7 and subsequent helpers with R6/R7=7/0. Early player templates, indexed demo input lengths and masks, staff text and cleared variables have separate map evidence. A7AC/TX replay resets timing and A7BC loads $4B. FAB2, FAC4 and FAD6 select banks 3,2,1 then FAE5 follows doubled indices and pointer chains. Repeated signed offsets, tile and attribute fields support sprite data. Banks 7,9,10,11 were checked for repeated screen or gameplay grids, ascending tile runs, shared tails and selector-dependent consumers including $06C0 at A000. Generic bank classification does not assert one common format or precise boundaries for embedded subarrays. Bank 12 contains palettes, spawn groups, object parameters and a dispatch table. Type-specific handlers read fields around 91CE–94F7. Tail from 996D starts with F12B gauge lookup. No collision with observed code. CHR geometry and bitplane repetitions support image backing without assuming every tile is displayed.
* CD54 and CEF1 set [12,13,14,15]. CFA8 and CFD7 walk $0400–05FF in 16-byte slots via $98 and call D04F. Negative and nonnegative types independently index two 128-word arrays at 986B and 976B. The little-endian words go to $60 and JMP ($60). Table targets have compatible slot accesses, shared movement routines, combat calculations, state transitions, returns and repeated default RTS at 996C. D035 is an alternative subtract-$40 dispatcher. D8BF sets up an inline record pointer for C9C5. The standalone EECF pad test updates resources and returns, ED77 calculates PPU address from row, F43C sequences palette delays. Static classification does not imply natural calls. Debug display code in bank 6 has string addresses matching the A000 window, repeated matching PPU field writers, controller masks and slot access. Some historical calls no longer resolve correctly in this build. Do not follow stale targets such as E79C into other instructions. Duplicated setup in bank 14 is structural only. JSR E7C1 / RTS at C792 and 1C792 matches repeated endings like CFAE+16 ($CFBE) immediately before equivalent screen setup.
* [Scenario checklist](scenarios.json) counts only physical instruction fetches. Actual trace details dropped by design at capacity 0. Each retained summary shows zero aggregate drops, no budget stop used as evidence. Startup tests also included 150 neutral traced and 180 neutral untraced to inspect initial state. Both were superseded by frame-tagged checkpoints using emulator.framebuffer. An early pagination attempt was interrupted and corrected to stop at total. One longer batch ended after frame 143, another after producing the town screenshot. Replayed only the missing town sample to retain contexts and verified matching RAM. Controller forest yielded 6,995 observed bytes through combat. Stage samples then diminished to 0–2 new bytes on the last three. CF15 advances $9A/B by eight, checks $0672/73 when $06C5=0 and CF41 creates a slot. Final record $8928 produces the mage. E8DF tests clear, E93D branches on stage 6, EBEA calls DEAA then DD15. $00 is main task delay and DEE2 waits for $0443=D0. These shortcuts exposed the duel and STAFF sequence, not natural victory. Continued generic play is unlikely to resolve disconnected fragments.

### Remaining claims for redirect
Nineteen unknown bytes, with no incoming lead IDs. Physical offsets in hex. Candidate isolated RTS bytes at C29, 822A, AC29, 1A390, 1A6EB–1A6EC, 1C89F, 1C8B8, 1D075, 1D086, 1DB07–1DB08, 1F170 and 1F1D6 follow transfer or return instructions. Especially compare repeated collision loops at C88C/C8A5 and sibling indirect dispatch tails at D062/D073 against independent routine layouts. Distinguish a redundant exit convention from a spacer or detached slot. The observed flow jumps around them. No target or fallthrough currently justifies each individual RTS. At 1997B the 256th pointer ends just before EA, then the explicit default target is RTS at 1997C. Test deliberate alignment versus a NOP entry. At C791 and 1C791 the $07 likely survives from STA $0703,X preceding the repeated JSR E7C1 / RTS, but the opcode and low byte coincide with DMC area. Compare multiple field writers to assess what can be claimed about a partial operand. At D02E–D02F the suffix after debug text is $60 $00 before a copied instruction stream corresponding to B020. Compare bank 13 B01E and the local text terminators before accepting a truncated immediate or spare return. These are historical layout questions, not reachable stage selectors.

## Pass 002 results

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

|Physical unit|Code|Other classified|Unknown|Observed bytes|
|---|---:|---:|---:|---:|
|Header|0|16|0|0|
|PRG 0|4678|3514|0|2095|
|PRG 1|0|8192|0|0|
|PRG 2|0|8192|0|0|
|PRG 3|0|8192|0|0|
|PRG 4|2131|6061|0|1965|
|PRG 5|3631|4561|0|0|
|PRG 6|5376|2815|1|0|
|PRG 7|0|8192|0|0|
|PRG 8|0|8192|0|0|
|PRG 9|0|8192|0|0|
|PRG 10|0|8192|0|0|
|PRG 11|0|8192|0|0|
|PRG 12|2|8190|0|1|
|PRG 13|7683|509|0|613|
|PRG 14|5954|2238|0|929|
|PRG 15|7892|300|0|3532|
|CHR 0–15 each|0|8192|0|0|
|Total|37347|224812|1|9135|

Incomplete. The percentage rounds up. R1-01 through R1-06 verified with 15 static code and three static data bytes, bringing static code to 28,212 bytes. R1-07 remains blocked at physical $D02E in PRG 6, CPU $B01E with [null,6,14,15]. [Lead outcomes](leads.json), [review](investigation.md#pass-002-evidence), [annotations](class2.py). No change in fetch coverage or reachability. Reused [seven-stage progression through credits](scenarios.json), including artificial encounters and ending. Remaining gameplay alternatives cannot distinguish a panel exit from an overlay remnant.

All 585 prior regions preserved, 601 total. Internal validation and export passed. [Checkpoint map](../maps/pass-002.json) matches the internal store. [Generated assembly](../generated/pass-002/game.asm) validated and [rebuilt byte-identically](pass-002-verification.json). Commentary should update the former gaps, preserve the actual default target at $996C and keep the one raw byte separate from the operand at $D02F. Editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Pass 002 evidence

Reproduced the [bounded comparison](redirect/r1-tails/comparison.txt) with no differences. Rechecked [banked contexts and source locations](leads.json) against the prior flow index, ROM and commentary. Locations below are physical hex unless described as CPU. The [redirect record](redirect/r1-tails/review.md) supplies the reference exclusions. The earlier uncertainty about incoming edges remains. The new basis for classifying exits is alignment to independent code structures, with the actual destinations checked separately.

* R1-01 verified. At 1C89F and 1C8B8 the copied scan lengths, substituted box numbers and self-loop addresses predict exactly the position of the first scan's BEQ exit. At 1D075 and 1D086 both indirect jumps have the same stack contract and complete the same 17-byte dispatch template ending in the BMI exit of the biased version. The differing absolute table operands and branch skips preserve that endpoint. Arbitrary spacing explains neither set as well.
* R1-02 verified. 1A390 and 1A6EB–EC end the short-timer paths in the same position relative to the 31-tick branches. The latter jump to CPU A369 replaces the inline reset, and both retain the double exit seen independently at 1A6CE. 1DB07–08 complete the triple before the exact seven-byte type test shared with 1A613–1A61C. The two spare slots have counterparts separately identified by branch and dispatch at 1A614–15. The weaker 1F1D6 follows a call and return, skipped by both release tests and enclosed by distinct latch write paths. Checked all mapped JSR/RTS/RTS starts. Nine independently preserve the second exit, including CAE0 and 1D9CB outside the main actor bank. Those have explicit edges unlike this byte. The same call and exit layout within a bounded selection routine, the local parallel HighlightItem call and return before WrapSelection and no consistent alignment among these gaps favor spare code over a one-byte data separator. No additional pause path inferred.
* R1-03 verified. C29 and AC29 represent one design. The common scroll path completes the quarter-step calculation and returns after the bank write. The next entry at CPU AC1A begins facing logic. 822A ends the rest case at the exact skip to format selection, with timer paths converging on CPU 8468 RTS. A duration jump without the spare byte resumes decoding instead. At 1F170 the loop's BEQ and JMP choose the same terminator and padding as the preceding gauge writer. Opponent setup is separate. All three tail-called exits retain the caller's stack, and 1B1A5 and 1B364 independently show the same jump then return arrangement. Spacing is possible in isolation but lacks a consistent boundary rule or data consumer across these internal code paths.
* R1-04 verified with lower confidence. 1997B is the only EA in the entire bank, exactly between the two complete 128-word domains and a no-effect return. Both sign paths double to even offsets 00–FE. Subtracting 40 and rejecting negatives bounds the biased variant to the middle 128 words. All 122 defaults bypass the NOP. The independent exits at B8D and 1AB14 demonstrate the same two-byte inert sequence with opposite parity. Other mapped data-to-code boundaries show no EA separator pattern. Alignment to an even default is possible but handler destinations use both parities and gauge tiles start odd. The isolated opcode at this specific compatible return and lack of any remaining record slot favor NOP. No claim about timing or a caller entering there.
* R1-05 verified. Physical 89B6 and 89BB give CPU C480 + 30×10 and C280 + 50×10 respectively in hex, both ending at C780 inclusive. C791 and 1C791 preserve only the high byte beyond the sample image. The intact panel stores at CC5E and CFBB begin with 9D, but both fragments have 00 in the corresponding position. SLO would absorb the matched JSR opcode. Generic data only, without extending playback.
* R1-06 verified. D02F begins the exact FE1-byte match through the bank end. 1B02E sets A to zero before INY and two stores, but D02E cannot supply that instruction. BRK would skip the increment. The orphan zero is data independently of the preceding byte.
* R1-07 carried. D02E sits immediately after two double-FF labels. At CD60–CDC0 ten analogous labels also use double FF, and the next byte starts a controller test directly. This excludes a required extra terminator but gives no matching post-text RTS. The previous panel already returns before its template, and the bank 13 match begins only at the following byte. Unlike the enclosed exits above, no matching instruction group or shared exit contract extends to this position. A separate return and a remnant from another overlay are both credible. Reopen on evidence of an equivalent panel ending or a bank-six entry, not forced execution of the byte. No productive continuation identified in this pass.

### Redirect 2 • pass-002

[R1-07 rejection review](redirect/r2-panel/review.md) tests the additional overlay, equivalent post-data exits, alternate CPU aliases and scene map selectors. The one $60 at physical D02E still fits either a detached RTS or a noninstruction remnant. No executable continuation or repeated data pattern settles it. [Artificial loss and Game Over](redirect/r2-panel/coverage.txt) adds execution evidence only. No ready leads.

### Pass 003 · manual exception

The user authorized generic Data of unknown meaning at physical $D02E alone. [R1-07](redirect/r2-panel/review.md) remains unresolved on structural grounds. [Pass-003 handoff](progress.md#round-3--pass-003-disassembly-handoff) records the exact complement, bank counts, unchanged execution evidence and verification. No new lead tests.
