# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete. Commentary and editorial review pending. No incoming redirect leads and no failed leads to reopen. The union of ordered nonoverlapping internal regions spans [0,262160). All 496 carry structural evidence, 172 have labels. 23,168 code bytes (10,426 instructions), 238,992 non-code bytes including the header and CHR. 7,310 distinct sampled opcode starts cover 16,362 code bytes including operands. Of those bytes, 14,511 have natural observations and 1,851 were observed only after RAM edits. The remaining 6,806 code bytes are static. No raw fallback counted.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical against 38c3d949c70b20f1d24ab6e7e1e5775e64a12aa6c1a8efe23acad5414aa5ca24. Internal validate, save and export succeeded, followed by stock validate, generate and verify. [Checkpoint map](../maps/pass-001.json) SHA-256 c48552e1f706306488a2befb7cdbd1a197a53eb07f7381cd1c68f461999d565e. [Source](../generated/pass-001/game.asm) has no generation diagnostics. [Scenarios](scenarios.json) and [game notes](gameplay.md) record natural driving and edited progression through midgame, the last rally, weapon use, summary, victory and game over. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Physical 8 KiB unit|Code|Non-code|Classified|Unknown|Sampled code bytes|
|---|---:|---:|---:|---:|---:|
|iNES|0|16|16|0|0|
|PRG 0|0|8192|8192|0|0|
|PRG 1|1217|6975|8192|0|327|
|PRG 2|0|8192|8192|0|0|
|PRG 3|1779|6413|8192|0|1779|
|PRG 4|0|8192|8192|0|0|
|PRG 5|0|8192|8192|0|0|
|PRG 6|92|8100|8192|0|0|
|PRG 7|0|8192|8192|0|0|
|PRG 8|2560|5632|8192|0|1490|
|PRG 9|0|8192|8192|0|0|
|PRG 10|0|8192|8192|0|0|
|PRG 11|621|7571|8192|0|432|
|PRG 12|1490|6702|8192|0|1055|
|PRG 13|6769|1423|8192|0|6763|
|PRG 14|3917|4275|8192|0|2524|
|PRG 15|4723|3469|8192|0|1992|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|

### Physical evidence and control flow

[Vector discovery and object pointer probes](rally/static-discovery.txt) from [r1discover.py](r1discover.py) yielded 23 static candidates with no budget stop or diagnostics, all matched in the final instruction set. The reset vector at physical $2000C resolves to $CE7E, which polls vblank and establishes MMC1 control $1E via $F813. $D9E8 saves registers and pushes a return for the indirect $63 NMI handler. $DA4A is the RTI shared with IRQ. $F755 masks the 16 KiB pair index and $F84F writes its bits. Pair n means [2n,2n+1,14,15] for slots $8000 through $E000, confirmed for active contexts by the sampled traces. In fixed-only static views null low slots make no assertion about a transient selection.

[r1scan.py](r1scan.py) merges actual starts with manual roots and direct successors using the configured toolkit source's opcode table. [r1map.py](r1map.py) contains the annotation plan and exact boundaries as applied to the initially empty store. Do not replay this initializer over a populated map. No colliding instructions, unofficial paths or unresolved decoding stops. Static closure is structural. The reset setup resumes after the mapper writes in fixed ROM. Fixed callers establish pair 0 for screen services, 1 for the road display, 4 for sprites, weapons and sound effects, 5 for road sequence handling and 6 for raster output. In particular $D0A6 loads the ending, $D17D displays stats and $D3BC initializes the next rally. Display handlers are installed as immediate low/high bytes to $63/64. The adjacent $F827 and $F83B match the five serial bit stores and RTS of the other register writers, independent of callers.

Indirect handler validation combined scaled indices, paired reads, coherent field effects and matching return sites. Pair 4 uses $829A animation commands, $8A68 steering via a masked nibble, $8D1F weapon actions and $99DD audio writers. Fixed $DF93 holds 34 object handler words sharing slot state and pushed continuations $DF5A/$DF8B. $F335 has a null entry then 24 commands followed by a spawn helper. $F327 advances the event cursor by five. Return-only entries align to corresponding table targets at the ends of independently supported routines. No assertion that every selector occurs.

Physical $C010..$C06B inclusive in pair 3 is structurally a packed sample routine. $8000 loads an immediate pair and calls the exact bank service, $8005 takes X as sample index, reads $80D9 delays and $80A7/$805C paired pointers and counts, preserves the source byte across two nibble writes to $4011, carries the pointer, tests both count bytes and loops. The final pair-zero call and aligned RTS complete a conventional epilogue directly against its length block. The service actually replaces the low window, so neither local post-call continuation follows from this image's mapper behavior. The body and epilogue are structural inferences from the complete routine contract, independent of original link location or live use. Review this distinction in commentary. No RAM upload or natural invocation is inferred.

Non-code evidence includes the four-screen loader at pair 0 $BD42, two nametable copies at $BEB2, horizon page pointers at pair 5 $8B80, 16-byte location records at $FC14, timed animation controls, OAM coordinate/tile triples with $FF delimiters, music durations and pitch patterns, repeated perspective ramps, palette quartets and long uniform tails. Checked adjacent indexed references, interval ends and competing legal runs (r1scan.check). Remaining long candidate runs in the data are repetitive masks, word directories, coordinate arrays, note pairs and text without coherent control flow. The iNES CHR section has paired bitplanes in 32 physical 4 KiB pages including one uniform $FF page. Exact local fill purpose, some sprite and sound directory extents and individual artwork uses are unresolved.

$D409 loads the event base from pair 5 $89A8 and $F2EB selects the corresponding pair from $F587. Across rally indices 0 through 50, sorting distinct starts by pair yields 23 intervals in pair 1 through $B8EF exclusive, 15 in pair 2 through $B6E2, 13 in pair 5 from $8CEC through $AA2E. Every interval has five-byte alignment, ends with a zero record and contains only command IDs 0 through 24. Additional pointer-like values after index 50 may subdivide the final interval. No extra playable rallies inferred. The terminal zero of the distinct road sequence ($14 plus $16 at pair 5 $B9F4) enters $BA5E. $BB11 checks $6D for $FF to distinguish victory from stats.

### Replay details

[Scenario list](scenarios.json) uses decimal frame durations, hexadecimal RAM addresses and values, T for traced intervals and a dash for all buttons released. Each interval replaces the complete controller-1 mask. Snapshots in rally/ use lowercase names with .snap. [RPC helper](r1.py) and [opening](rally1.py), [last rally](rally2.py), [natural driving](rally3.py), [finishes](rally4.py) (arguments 4 and 50), [weapon, midgame and win](rally5.py) (arguments mid and win), [loss](rally6.py) preserve exact inputs. Frame calls have max_operations 100000000 and timeout_ms 60000. All reached requested budgets. Clean unpatched menu frame 265 uses [0,1,14,15], driving frame 1000 uses [2,3,14,15]. Restore clears aggregate timeline and reasserts buttons. Later edited snapshots inherit the recorded patch chain. $FAD4 reads the selector array at $73+X with X=1 before $D3BC. $8CAA dispatches on $AA and $8DE0 tests B and consumes $0266. $8A40 checks stopped speed, $CFA6 examines remaining credits and $68 gates transition delay. The score screen and final message are confirmed visually.

Each context JSON stores trace.summary plus rows of space, physical file offset, CPU alias, four effective banks and aggregate hit field. The classification uses distinct starts only. Capacity zero deliberately drops detail, with aggregate_dropped zero everywhere. Windows separated by untraced play do not imply direct edges. No budget-stop or context mismatch. First-pass screenshots, replayable routes and evidence are local. Remaining work is commentary across the complete source and independent editorial checks.

## Round 2 · pass-002 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural pass complete. Input pass-001. Four [redirect leads](leads.json) verified as Static refinements to established data. No new bytes, code changes or reachability claims. Checked [redirect results](redirect/r01-contracts/handoff.md) against the instruction consumers and repeated [structure checks](redirect/r01-contracts/check.py). [Independent checks and annotation script](r2map.py) applies once on pass-001. Pair p denotes [2p,2p+1,14,15].

* **r01-events** Reading forward through two zero records from each base gives 23, 18 and 13 streams for pairs 1, 2 and 5. Each ends at the next start or pool boundary. Command 15 advances twice by five via $F53D and $F327. EventBanks now spans [128407,128461), ending at the first of 22 rows of 13 bytes selected via $F6DB/$F6F1. Slots 51–53 have no matching road entries. RouteChoices triple 50 is all $FF followed by a zero triple.
* **r01-screens** $FCDA selects pair 0 for four pages from $9010 to PPU $2000. The $CF56 path through $BDCC copies four from $9C40 to $2400. Mark [4128,5152) and [7248,8272) Image. The four $BDC0 words exclude [7232,7248), retained as palette-like Data.
* **r01-sprites** In pair 4 the two pose loads set frame and shape set. All 96 pairs select non-null slots 0–3 of sets 16–27. Twenty directories with size lists and 338 terminated piece lists exactly partition [72404,81563). Null slots 4–8 in sets 16–27 and 9–18 in set 29 have no corresponding extra sizes. ExpandSprite indexes sizes directly by frame.
* **r01-DAC** Pair 3 [49260,49410) split into counts, apparent selectors, sources and delays at 49310, 49335 and 49385. Simulating DEC/BPL for all 25 counts gives exactly the word count. Adjusted source spacing minus count is 1 in 22 cases, -5999 at 16 and +6001 at 17. Pair switches replace the post-call bytes at $8005/$805B with offsets 81941 and 107. Reader of the apparent selectors and actual playback backing remain unresolved.

Restored, annotated, validated, saved and exported the internal map. Stock validate, generation and [verification](pass-002-verification.json) passed. [Checkpoint](../maps/pass-002.json), state and current all hash to 487bb2e546afab6c24c7c7d79448d7737d65d1ba71a5b7d000ab71b4183ae7b9. [Assembly](../generated/pass-002/game.asm) rebuilt byte-identically against the original 38c3d949…ca24. All 500 sorted regions abut from 0 to 262160 with evidence, 176 labels, 23168 code and 238992 non-code bytes. No raw gaps. [Prior scenarios](scenarios.json) cover driving, weapons, middle and final rallies, victory and game over. No distinct boss or credits path established. No replay or new patches needed for these structural questions. Sampled coverage unchanged at 7310 starts spanning 16362 bytes, including 1851 bytes seen only after edits. New selector or consumer evidence would be needed to extend the use claims. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Scratch 496 KiB with 21 GiB free.

|Physical 8 KiB unit|Code|Non-code|Classified|Unknown|Sampled code bytes|
|---|---:|---:|---:|---:|---:|
|iNES|0|16|16|0|0|
|PRG 0|0|8192|8192|0|0|
|PRG 1|1217|6975|8192|0|327|
|PRG 2|0|8192|8192|0|0|
|PRG 3|1779|6413|8192|0|1779|
|PRG 4|0|8192|8192|0|0|
|PRG 5|0|8192|8192|0|0|
|PRG 6|92|8100|8192|0|0|
|PRG 7|0|8192|8192|0|0|
|PRG 8|2560|5632|8192|0|1490|
|PRG 9|0|8192|8192|0|0|
|PRG 10|0|8192|8192|0|0|
|PRG 11|621|7571|8192|0|432|
|PRG 12|1490|6702|8192|0|1055|
|PRG 13|6769|1423|8192|0|6763|
|PRG 14|3917|4275|8192|0|2524|
|PRG 15|4723|3469|8192|0|1992|
|CHR 0|0|8192|8192|0|0|
|CHR 1|0|8192|8192|0|0|
|CHR 2|0|8192|8192|0|0|
|CHR 3|0|8192|8192|0|0|
|CHR 4|0|8192|8192|0|0|
|CHR 5|0|8192|8192|0|0|
|CHR 6|0|8192|8192|0|0|
|CHR 7|0|8192|8192|0|0|
|CHR 8|0|8192|8192|0|0|
|CHR 9|0|8192|8192|0|0|
|CHR 10|0|8192|8192|0|0|
|CHR 11|0|8192|8192|0|0|
|CHR 12|0|8192|8192|0|0|
|CHR 13|0|8192|8192|0|0|
|CHR 14|0|8192|8192|0|0|
|CHR 15|0|8192|8192|0|0|

Next phase is full commentary review on pass-002, including the four revised layouts. The prior commentary remains intact. Editorial audit pending.
