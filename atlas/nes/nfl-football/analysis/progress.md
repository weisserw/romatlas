# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no checkpoint or prior leads. Baseline pending.

## Round 1 disassembly handoff — incomplete, pass-001b

ROM classification: 99.70% (130696 / 131088 bytes classified; 392 bytes unknown).

16 KiB physical page | Code | Other classified | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 0 | 16384 | 0
1 | 0 | 16384 | 0
2 | 0 | 16384 | 0
3 | 0 | 16384 | 0
4 | 3655 | 12547 | 182
5 | 3587 | 12616 | 181
6 | 8897 | 7487 | 0
7 | 16334 | 21 | 29
Total | 32473 | 98223 | 392

93 static annotations with evidence, confidence 0.99. Editorial review pending. [Baseline](baseline-verification.json) and initial [pass-001](pass-001-verification.json) byte identical. Corrected team data explanation after checking $83CB actually reads $B52C and expanded root evidence. Final [pass-001b](pass-001b-verification.json) map validated in RPC and checkpoint, byte identical SHA256 ea7a2542ae3abfae08453eeb602c25a9d57f92f1ca5360d49d7db88bf6853231. [Map](../maps/pass-001b.json), [assembly](../generated/pass-001b/game.asm), [internal](state.json). [Toolkit issues](toolkit-issues.md) — no toolkit issues found.

No incoming leads. [Scenarios](scenarios.json) records budgets, press and release replay, clock shortcuts, outcomes and evidence. Natural opening, menu and kickoff samples have 3112 distinct opcode starts combined. Adding artificial quarter transition windows gives 3989 starts (8284 instruction bytes), not a claim of full reachability. Zero trace detail retained by design, summary drops recorded in d1*.json but aggregate drops zero and no step timeouts on recorded route. $81=$12 is recognized by $C513. $C52F waits then calls $C800, selecting page 4 $85CF to increment $82, branching to $8882 for quarter 5. $998F in page 5 handles clock digits. Artificial states revealed the halftime and final screens and did not uncover further residual code.

[Static walk](walk1.py) and [gap checks](gaps1.py) use physical file offsets with 16-byte header. $CC25 maps page b to slots [2b,2b+1,14,15] through $FFF0,Y. Fixed code retains null lower slots where unconstrained. [Vector discovery](start1.py) yielded 36 candidates, 16 references, no diagnostics with initial slots [0,1,14,15]. Extended with actual fetch offsets, $C06B scheduler word and $822A audio dispatch. Walk follows conditional forks, fallthrough, jumps and calls, matching fixed-to-lower JSRs to explicit page selection. No overlapping decodes. Page 6 $8228 BPL follows LDX $3B and STA, so no fallthrough into $822A under masked channel offset. Sixteen low-nibble targets consume stream arguments or rejoin driver. Extra structural entries detailed in map evidence include task clear, decimal arrays, page wrappers and paired field tests. Page 4 $83E2 seen in live sample. Static roots do not claim execution. Matched patterns, indexed consumers, long legal-decode checks and aligned boundaries support non-code gaps. $CBCF copies 128 bytes per block to $2007 from pages 0–3. Repeated planar masks across blank and nonblank tiles support Image even outside exact proven upload slices. Screen, team, sprite, APU and motion blocks have internal subdivisions still unresolved. The map uses physical group boundaries without claiming each is one format.

Redirect questions, inclusive physical offsets. Page 4 $10917 ($8907) isolated RTS after unconditional jump. Check other returns and alternate paths for a contract. Pages 4/5 $13D94 and $17D94 are orphan $8E bytes identical to final operand of page 6 STA $8E, followed by duplicate decimal converter through RTS (classified $BD85–BDB7 with $01 input and $8E zero). $13DC8–13E7B and $17DC8–17E7B match page 6 $BDB8–BE6B exactly, including hardcoded JSR $BBFD which instead lands in screen data here. Resolve whether stale code fragments can be structurally bounded independently of active call viability. Page 7 $1FFE0–1FFFC ($FFD0–FFEC) resembles displaced duplicate of $FFB3–FFCF with return target adjusted and calls to $CC5C instead of $CC25. Current $CC5C is misaligned. Test relocation evidence and precise fragment bounds separately. No productive gameplay route apparent to resolve these questions. Review evidence before accepting fragments. No classifications based on unobserved status alone.

## Round 1 — commentary active
Input pass-001b. No numbered leads consumed or produced by disassembly. Residual questions above.

## Round 1 commentary handoff — pass-001b

Current-source readability complete. [Progress and build history](../commentary/progress.md), [reading copy](../commentary/reading-after.asm), [inventory](../commentary/review.json), [fresh verification](../commentary/verification.json). All 99 entries and 504 units reviewed, including 395 code units. Byte-identical SHA256 ea7a2542ae3abfae08453eeb602c25a9d57f92f1ca5360d49d7db88bf6853231. No final editorial audit. Static source review reused pass-001b and the existing scenarios. No new runtime claims, confidence changes, structural edits or numbered leads. No toolkit issues found ([report](toolkit-issues.md)).

Classification unchanged at 32,473 code, 98,223 other classified and 392 unknown bytes. [Redirect questions](../commentary/uncertainties.md) cover physical $10917, $13D94, $13DC8–13E7B, $17D94, $17DC8–17E7B and $1FFE0–1FFFC inclusive. The copied distance logic and displaced wrapper deserve separate tests for fragment structure and call validity. Team rating semantics and the exact roles of some events, motion commands and graphics remain uncertain.

## Round 1 — redirect active
Input pass-001b and round 1 commentary. Six residual intervals.

## Round 1 redirect handoff — pass-001b

[Residual review](redirect/r1-cuts/findings.md) and [leads](leads.json). Replaced call viability criterion with fragment alignment, local data flow and displacement tests. R1-distance and R1-wrapper ready together. 387 Code and 4 Data proposed Static, zero accepted here. Six ranges still unknown (392 bytes) pending independent review. Page four $10917 remains ambiguous even after comparison with six other jump-return sites. No promising additional discriminant identified. [Scrimmage](gameplay.md) reached first down and revised defense naturally. 1870 physical starts sampled, 733 additional over d1 windows (4722 combined), all within walk1. No toolkit changes or new issues. Classification and rebuild unchanged.

## Round 2 — disassembly active
Input pass-001b, R1-distance and R1-wrapper.

## Round 2 disassembly handoff — incomplete, pass-002

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Rounding only (99.99923715366776%). Physical 16 KiB pages after header.

Page | Code | Other classified | Unknown
---|---:|---:|---:
Header | 0 | 16 | 0
0 | 0 | 16384 | 0
1 | 0 | 16384 | 0
2 | 0 | 16384 | 0
3 | 0 | 16384 | 0
4 | 3835 | 12548 | 1
5 | 3767 | 12617 | 0
6 | 8897 | 7487 | 0
7 | 16361 | 23 | 0
Total | 32860 | 98227 | 1

Resumed pass-001b. All 99 [internal annotations](state.json) have evidence, six added Static at 0.99. [Checks](d2.py), [RPC validation](d2.log), [map](../maps/pass-002.json), [assembly](../generated/pass-002/game.asm), [verification](pass-002-verification.json). Byte identical SHA256 ea7a2542ae3abfae08453eeb602c25a9d57f92f1ca5360d49d7db88bf6853231. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Both leads](leads.json) verified structurally using independent byte checks and [redirect evidence](redirect/r1-cuts/findings.md). No retry unless overlapping use emerges. Reachability unresolved.

* R1-distance pages 4 and 5 [8,9,14,15] and [10,11,14,15]. Data $13D94 and $17D94, matching the orphan STA operand at the start of a 232-byte alignment with page six. STX would consume an established load. Code $13DC8–13E7B and $17DC8–17E7B inclusive. Independent walks from $BDB8 and $BE28 span exactly 96 instructions per copy between prior RTS and FF. The possession forks compute mirrored target differences in $00/$01 with +/-60 or goal clipping. Divisor six matches page six Divide. End traversal at $BE25 since $BBFD here starts with zeros. The suffix converts $01 by accumulating tens and six per upper nibble unit and caps both digits at nine.
* R1-wrapper fixed [null,null,14,15]. Data $1FFE0–1FFE1 after RTS matches detached JSR operand. ROL overlaps relocated JMP. Code $1FFE2–1FFFC mirrors $FFB5–FFCF exactly after adding 29 to the restore destination and 55 to both page calls. $FFD2 assumes saved $019D, $FFD5 saves $90 itself. Both restore at $FFE4. $CC5C lies inside LDA $29, so do not propagate intended page six to $9FB1.
* Remaining $10917 page four $8907. QuarterOverlay branches around the gap to $8908 or $891F or jumps to $8942. [Six control sites](redirect/r1-cuts/check.txt) with JMP followed by RTS instead branch to the return. The byte might be a vestigial terminator or detached residue. Neither role has an independent anchor. Changing quarter cannot create that edge. Revisit with an aligned template or indirect return contract. Commentary should explain both new fragments including caller assumptions and retain the uncertain seam.

[Scenarios](scenarios.json) reuse d1 natural and artificial windows and the saved defensive revision. Correction to redirect replay script only: [original log](redirect/r1-cuts/route.log) and scenarios correctly show eleven 120-frame waits after 2707. route.py contains five, so insert six more before the chord for the saved 4027 milestone. [New branch](d2replay.py) uses five, thus chords during earlier play. At frame 3662 force final quarter expiration, then test Start after waiting 490 frames to clear the $FF sleep. [Log](d2replay.log), [fetches](d2return.json), [setup confirmed](d2return.png) at 4301. Capacity zero discarded 1060858 details by design, no aggregate drops or missed frame counts. 1068 physical starts, 222 additional, combined 4944 starts / 10238 instruction bytes including artificial paths. All within previous static walk. Restart loops to game type. No further progression or alternate rule linked to the seam.

## Round 2 — commentary active
Input pass-002, preserve round 1 before refresh. Carry R1-distance and R1-wrapper decisions.

## Round 2 commentary handoff — pass-002

[Current-source review](../commentary/progress.md) complete, 100 entries and 508 units with no readability deferrals. [Round 1](round-1/commentary/) preserved. Distance fragments, wrapper and related constants updated. [Verification](../commentary/verification.json) byte identical, reading copy refreshed. No toolkit issues found. Final acceptance pending. [One unknown](../commentary/uncertainties.md) at $10917 remains independent of commentary. No new reachability evidence.

## Round 2 — redirect active
Input pass-002 and round 2 commentary, residual physical $10917.

## Round 2 redirect handoff — pass-002 incomplete

[Rejection review](redirect/r2-stack/review.md), [lead history](leads.json). One unknown $10917 [8,9,14,15], CPU $8907. Checked stack saves, indirect dispatch, cross-page JSR returns, relocated instruction patterns and data alignment. No discriminating role or useful revised method. Zero proposed or accepted bytes, no ready leads, no new execution. [Progression](scenarios.json) through final and replay reviewed. [Toolkit report](toolkit-issues.md), no toolkit issues found. Coordinator review pending.

## Final commentary acceptance — pass-002

[Editorial notes](../commentary/progress.md), [audit](../commentary/audit.json). All 100 regions and 508 units passed. Fresh rebuild byte identical and reading copy refreshed. Replaced numeric work and highlight aliases, retained routine line references. Physical $10917 remains unknown. Map and state unchanged.

## Round 2 terminal coordinator handoff — incomplete ROM, pass-002

ROM classification: 100.00% (131087 / 131088 bytes classified; 1 bytes unknown).

Rounding hides physical $10917, CPU $8907 on [8,9,14,15]. The 99 evidenced regions partition 32860 code and 98227 other bytes without overlaps. The remaining byte is $60. I checked [the rejection review](redirect/r2-stack/review.md) against [direct targets](redirect/r1-cuts/check.txt), [layout](redirect/r2-stack/layout.txt), [stack walk and bank results](redirect/r2-stack/test.txt), the probe and the current QuarterOverlay, CallQuarterOverlay and AdvanceQuarter source. The overlay uses a normal page wrapper and jumps beyond the byte. The closest quarter test branches +3 to a return while this one branches +27 to a panel initializer. A shared quarter comparison does not independently explain the extra return. No page supplies the needed JSR at $8904, and the five exceptional saves in the balanced-call model lead to stack switches rather than a return through $8906. This limits specific entry hypotheses without proving non-code. Unlike the accepted detached operands, this byte consumes no established neighbor if decoded, and unlike the relocated code it lacks an aligned continuation explaining its presence. Neither alignment of the next routine nor absence of a caller distinguishes a leftover return from a spacer. No supported next test or ready lead remains. Reopen on independent evidence of a transfer, data use or matching structure. [Both R1 leads](leads.json) verified in pass-002, none added in R2. No blocker.

[Scenarios](scenarios.json) distinguish normal scrimmage from assisted halftime, final and replay. Combined 4944 instruction starts and 10238 instruction bytes. See [gameplay](gameplay.md) for US identification and controls. [Current map](../maps/current.json), [state](state.json), pass-002 and frozen inputs match by digest. [Checkpoint verification](pass-002-verification.json) and [editorial audit](../commentary/audit.json) both byte identical. Independently checked the full partition of 100 reviewed entries and 508 units, source digest and [reading copy](../commentary/reading-after.asm). [Remaining uncertainties](../commentary/uncertainties.md) include copied code reachability. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both redirect plans and conclusions, first commentary handoff and uncertainties, and first disassembly report. Four omissions cover only superseded instruction copies and a scratch duplicate of the pass-002 handoff. Checked all 20 Markdown paths against the archive selection rules. No archive, cleanup or publication performed.

## Round 3 disassembly handoff — pass-003 complete under user exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural proof covers 131087 bytes. One byte is classified by explicit user batch authorization only. Before annotation the [loaded state export](d3-loaded.json), saved state, current map and [pass-002](../maps/pass-002.json) independently yielded exactly `[[67863,1]]` (physical decimal offset and length). This is [$10917,$10918), page 4, CPU $8907 with [8,9,14,15]. The [terminal review](redirect/r2-stack/review.md) found QuarterOverlay skips $60 and neither stack paths nor layout distinguish a leftover RTS from detached residue. Its meaning remains unknown. Applied only map.annotate ID 100, generic Data, Manual, confidence 0, no label or execution view. The 99 prior annotations remain unchanged.

16 KiB page | Code | Other classified including exception | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
0 | 0 | 16384 | 16384 | 0
1 | 0 | 16384 | 16384 | 0
2 | 0 | 16384 | 16384 | 0
3 | 0 | 16384 | 16384 | 0
4 | 3835 | 12549 | 16384 | 0
5 | 3767 | 12617 | 16384 | 0
6 | 8897 | 7487 | 16384 | 0
7 | 16361 | 23 | 16384 | 0

[State](state.json) and [current map](../maps/current.json) validated and match the [checkpoint map](../maps/pass-003.json). [Assembly](../generated/pass-003/game.asm) [verified byte identical](pass-003-verification.json). [Both prior leads](leads.json) remain verified with none ready. No new execution or redirect work. [Previous scenarios](scenarios.json) covered 4944 starts and 10238 instruction bytes including artificial paths. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 commentary handoff and final editorial acceptance — pass-003

[Editorial record](../commentary/progress.md) and [audit](../commentary/audit.json) cover all 100 regions and 508 units with no deferred ranges. Fresh verification byte identical. [Reading copy](../commentary/reading-after.asm#L2124) refreshed. OpenSecondHalf and SelectQuarterPanel distinguish the paths past the one [manual Data exception](manual-fallback.md). Its role remains unresolved. No map or evidence changes.

## Round 3 redirect closure — pass-003

The [checkpoint](../maps/pass-003.json) matches the current map and [byte-identical verification](pass-003-verification.json). Rechecked the partition of 131,088 bytes with zero gaps or overlaps. Evidence supports 131,087 bytes. The [authorized Manual Data exception](manual-fallback.md) covers only $10917, CPU $8907 on [8,9,14,15]. [QuarterOverlay](../commentary/reading-after.asm#L2124) skips $60. The [prior stack and layout review](redirect/r2-stack/review.md) still leaves RTS versus residue and reachability unresolved. Both [leads](leads.json) remain verified, none ready or reopened. No new experiments, proposals or accepted bytes in redirect.

## Round 3 terminal coordinator handoff — pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Coverage is complete under the [authorized exception](manual-fallback.md). The 99 unchanged evidence-backed regions cover 32860 code and 98227 other bytes. The sole addition is Manual Data at physical decimal `[[67863,1]]`. Its role remains unproven. The [review](redirect/r2-stack/review.md) still applies. The comparison branch skips 27 bytes here versus three at the return example, and the stack check supplies no entry. Neither result proves a data role. No new execution, changed lead decisions or further research.

Independently validated [state](state.json) and [map](../maps/current.json), matched both frozen inputs and [pass-003](../maps/pass-003.json), checked the source changes against round 2 and confirmed contiguous coverage of every byte by 100 reviewed regions and 508 units. [Checkpoint](pass-003-verification.json) and fresh [strict editorial audit](../commentary/audit.json) both rebuilt byte identically. The [reading copy](../commentary/reading-after.asm) matches current source. See [uncertainties](../commentary/uncertainties.md) and [lead history](leads.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Checked the archive.py selection rules against all 26 Markdown paths. [Options](../archive-options.json) retain ten additional documents including both prior commentary handoffs and the fallback record. Seven omissions are duplicate instructions and the scratch handoff. Nine paths are handled by the toolkit. Preserved the NFL profile after checking [gameplay sources](gameplay.md) for the US year and foldout playbook. Ready for archive. No archive, cleanup or publication performed.
