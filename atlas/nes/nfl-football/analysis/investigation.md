# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Round 1 redirect handoff — pass-001b

[Residual review](redirect/r1-cuts/findings.md) and [leads](leads.json). Replaced call viability criterion with fragment alignment, local data flow and displacement tests. R1-distance and R1-wrapper ready together. 387 Code and 4 Data proposed Static, zero accepted here. Six ranges still unknown (392 bytes) pending independent review. Page four $10917 remains ambiguous even after comparison with six other jump-return sites. No promising additional discriminant identified. [Scrimmage](gameplay.md) reached first down and revised defense naturally. 1870 physical starts sampled, 733 additional over d1 windows (4722 combined), all within walk1. No toolkit changes or new issues. Classification and rebuild unchanged.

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

Round 2 redirect pass-002. [Stack and template tests](redirect/r2-stack/review.md) leave $10917 ambiguous between RTS and detached residue. No supported revised test.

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
