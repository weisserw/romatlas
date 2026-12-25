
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
