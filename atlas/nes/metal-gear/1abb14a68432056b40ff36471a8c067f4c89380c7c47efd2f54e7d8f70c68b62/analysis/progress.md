# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized workspace 1abb14a6, no baseline or incoming leads. Separate disassembly worker starts with inspect and baseline.

## Round 1 · pass-001 · disassembly incomplete

[Raw baseline](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) both returned byte_identical=true for the initialized SHA-256. Internal map validated with map.validate and was saved as [state.json](state.json). The [export](../maps/current.json) and [frozen map](../maps/pass-001.json) agree. Checkpoint map SHA-256 9ea5ac47ec7d04900e2d5d59c82ced0e06f6bc106a0573f6d31c344c3cae07ec. [Rebuilt ca65 source](../generated/pass-001/game.asm). No incoming leads. No toolkit issues found in [the report](toolkit-issues.md).

[Routes, patches, gains and captures](scenarios.json) include idle demo, new game, parachute sequence, jungle movement, equipment, radio and password entry. Artificial branches used the validated late password, the normal area loader for the tank, computer and final boss, then the ending radio and title return. [Gameplay research](gameplay.md). A second password failed validation. Repeating it unchanged is unlikely to help. No direct register edits needed. Trace detail was deliberately discarded at capacity 0, no aggregate drops or budget stops. Exact contextual starts retained in pass1/*.json. Use [api.py](pass1/api.py) load(name) after quick() to restore local snapshots, then trace() and step(frames,*buttons). Input uses the full buttons array each time.

[Scan](pass1/scan.py) and [annotations](pass1/apply.py) document the initial pass. Do not rerun the initial writes on later state. Reset $C001 waits for vblank, NMI $C06C saves registers and services DMA, IRQ $C0B7 is RTI. Static-only vector discovery returned 24 candidates without diagnostics. The additional traversal uses accepted starts and direct control flow with inspected bank contracts. The scripts use 16 KiB page numbers b for convenience. Effective 8 KiB slots are [2b,2b+1,14,15]. Fixed-only static views leave the switchable pair unresolved. $C932..$C94A selects pages 0..6. Page 6 hosts sound and default gameplay helpers. $F642 selects 0 for room specials, $F490 selects 2 for encounter dispatch, $FB98 selects 2 for selectors below 3 and 0 otherwise. $C6B7 pulls the return address to dispatch via inline words, and $D545 consumes a five-byte inline record. Neither returns to inline data. Additional $C885 quadrant and APU indirect targets checked against computation, storage operands and returns. Static entry contracts and deliberate stop points are in the scan and region evidence. Alternative entries include $D97C with a push balancing $D980, and $DC54 with an X-indexed actor contract matching adjacent handlers and $DE40. No natural caller asserted.

[Gaps](pass1/gaps.py), [cross-check](pass1/check.py) and [branch audit](pass1/audit.py) supported manual review before annotation. Graphics directory words, PPU lengths and adjacent boundaries agree for all 51 transfers across pages 0..3. All 256 room pointers align to the 48-byte records consumed by nested 6 by 8 loops. Other data includes encoded dialogue, sprite groups, UxROM identity bytes and repeated audio streams. Each generic range records the pattern or consumer without assuming an exact format. Examples of false fallthrough removed include page 0 $B425 (LDX #$FC forces BNE, then $F604 reads $B427 as a coordinate) and page 2 $B974 (LDA #0 forces BEQ, then $B912 indexes seven thresholds). The $60 data byte at page 0 $B427 is a counterexample to classifying every apparent return.

Only physical $1C438 and $1F5A1 remain unknown, fixed $C428 and $F591 respectively. Each is a singleton $60 after a tail JMP ($C425 to $C365, $F58E to $C546) before independently supported code. No direct target or fetched start. A redundant return, unused constant and alignment byte cannot yet be distinguished. Redirect can compare branch tails or indirect entry conventions for an independent structural reason. Avoid treating an isolated opcode as proof. Next phase is full current-source commentary. Rounded percentage below does not establish completion.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

983 evidence-bearing annotations, 205 labeled. {'Data': 52495, 'Text': 14414, 'Code': 25777, 'Image': 38400}. Data below includes Text and Image. Editorial review pending.

|Physical 8 KiB bank|Code|Data|Classified|Unknown|Observed code bytes|
|---|---:|---:|---:|---:|---:|
|iNES|0|16|16|0|0|
|0|0|8192|8192|0|0|
|1|2740|5452|8192|0|522|
|2|0|8192|8192|0|0|
|3|42|8150|8192|0|42|
|4|0|8192|8192|0|0|
|5|3101|5091|8192|0|380|
|6|106|8086|8192|0|0|
|7|1668|6524|8192|0|610|
|8|721|7471|8192|0|136|
|9|967|7225|8192|0|38|
|10|0|8192|8192|0|0|
|11|1076|7116|8192|0|153|
|12|2314|5878|8192|0|1793|
|13|0|8192|8192|0|0|
|14|5804|2387|8191|1|2978|
|15|7238|953|8191|1|1971|
|Total|25777|105309|131086|2|8623|

4217 unique observed instruction starts (3053 natural including demo, 1164 additional artificial only). Static inference covers the other 8469 starts.

## Round 1 · commentary in progress

Input pass-001, no incoming leads. First pass percentage reported before commentary. Review all classified ranges and note the two unresolved singletons.

## Round 1 · commentary complete for pass-001

No incoming or new ready lead IDs. Frozen map and state unchanged. All 985 regions reviewed, including the two unexplained $60 values retained as Unknown at physical $1C438 and $1F5A1. [Source scope and handoff](../commentary/progress.md), [questions for redirect](../commentary/uncertainties.md), [inventory](../commentary/review.json), [fresh byte-identical build](../commentary/verification.json), [refreshed reading copy](../commentary/reading-after.asm). Current-source readability is complete. Final audit pending. Next phase is redirect.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

## Round 1 · redirect in progress

Input pass-001 and verified commentary 7467b04b. No incoming ready leads. Review two residuals and connected evidence under the current rejection policy.

## Round 1 · redirect r01-fixed-tails · incomplete

Input pass-001 and commentary 7467b04b unchanged. [Exact complement and rejection review](redirect/r01-fixed-tails/review.md) and [audit results](redirect/r01-fixed-tails/results.txt) compare post-JMP returns, data envelopes, stack producers, dispatch and CPU aliases. Added blocked [R1-C428 and R1-F591](leads.json), no ready leads. Zero proposed and accepted bytes. Physical $1C438 and $1F5A1 remain ambiguous despite strong local resemblance to RTS. [Room $EF](redirect/r01-fixed-tails/transition.txt) tested an independent ending selector through a patched boundary, confirming existing static code. Frozen pass-001 counts above remain separate. No toolkit issues found in [the report](toolkit-issues.md). Coordinator rejection review pending.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

## Round 1 · coordinator rejection review · final acceptance pending

I inspected [the review](redirect/r01-fixed-tails/review.md), [scan implementation](redirect/r01-fixed-tails/audit.py), [actual results](redirect/r01-fixed-tails/results.txt), [transition trace](redirect/r01-fixed-tails/transition.txt) and corresponding source. The two ResumeExistingRoom paths join the JMP at $C425. Both reward paths rejoin the JMP at $F58E, including the forced branch with A=$70. Neither transfer pushes a continuation. In contrast, the filters before $C53E branch directly to the adjacent RTS and the isolated $D97C PHA supplies the following PLA. Thus a static role can be supported without an observed caller. The nine referenced comparison returns favor an RTS reading but are selected from discovered code and establish no rule for otherwise unsupported trailing slots. No matching word, bounded dispatch, indexed read or page-7 selection resolves either singleton. The short stack scan does not exclude arbitrary calculated addresses. The coordinate example rules out opcode-only reasoning, not every return. Neither byte has independent non-code pattern evidence either. The ending transition confirms the existing selector without bearing on either tail. No concrete revised inference or discriminating test remains for R1-C428 or R1-F591. Accept terminal incomplete pending final editorial and verification checks. No new pass or lead consumption.

## Round 1 · final editorial acceptance complete

Pass-001 unchanged. [Editorial findings](../commentary/editorial-audit.md) integrate R1-C428 and R1-F591, both still blocked. No new leads or classification changes. [Final audit](../commentary/audit.json) passed 985 regions and 1,376 review segments, rebuilt byte-identically and refreshed the [reading copy](../commentary/reading-after.asm). Source hashes b99ff9af and 6f92cc46 are recorded in [verification](../commentary/verification.json). No pending editorial work. Structural result incomplete.

## Round 1 · terminal handoff · classification incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

The percentage rounds up. [Pass-001](pass-001-verification.json) remains final with 25,777 code bytes and 105,309 data bytes. Unresolved physical $1C438 and $1F5A1 are [R1-C428 and R1-F591](leads.json). The [rejection review](redirect/r01-fixed-tails/review.md) and coordinator assessment above leave no ready proposal or productive pending test. Reopen on a discriminating entry, reader or layout contract. Execution counts above describe pass-001, with the later artificial ending test recorded separately in [scenarios](scenarios.json).

Configured store and map validators both returned ok. The checkpoint, current map, state and commentary baselines match. The rerun of the redirect scan matched its saved results. Checked the [audit](../commentary/audit.json) against both current source hashes and the input hash, the reading copy against fresh expansion, and the complete ordered review partition. [Commentary handoff](../commentary/progress.md) and [editorial assessment](../commentary/editorial-audit.md) are final. [Archive options](../archive-options.json) select both additional Markdown documents, the plan and rejection review. No unrecognized scratch Markdown remained. Game metadata passed the NES profile check. No toolkit issues found in [the report](toolkit-issues.md). No archive or publication performed.

## Round 2 · pass-002 disassembly handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The user authorized generic Data for at most ten residual bytes in this batch only. Restored state matched pass-001 and the current map. Its exact complement was two one-byte ranges in fixed PRG banks [?, ?, 14, 15].

| Lead | Physical inclusive | Bank | CPU | Manual region |
| --- | --- | --- | --- | --- |
| R1-C428 | $1C438–$1C438 | 14 | $C428 | 984 |
| R1-F591 | $1F5A1–$1F5A1 | 15 | $F591 | 985 |

Both $60 values follow unconditional jumps. [Prior review](redirect/r01-fixed-tails/review.md) found no independent entry or reader distinguishing RTS from spare data. Both [lead hypotheses](leads.json) remain blocked pending a discriminating contract. The user override closed the map gaps only. Each map.annotate added unlabeled Data with Manual provenance and zero confidence. Meaning and reachability remain unknown. No gameplay, research or new execution evidence.

All 983 previous regions remain identical. Of 131,088 mapped bytes, 131,086 have structural evidence and two are manual exceptions. Totals are 25,777 code and 105,311 data. The header has 16 classified and zero unknown bytes. Each PRG bank 0 through 15 has 8,192 classified and zero unknown bytes. State and export agree, every offset is covered exactly once, and map validation passed before and after edits. [Pass-002 verification](pass-002-verification.json) confirms a byte-identical rebuild from the [frozen map](../maps/pass-002.json). No toolkit issues found in [the report](toolkit-issues.md). Commentary handoff uses pass-002.

## Round 2 · commentary complete for pass-002

The [previous commentary](round-1/commentary/progress.md) was preserved before preparing the pass-002 baseline. The [new handoff](../commentary/progress.md) covers the entire image. The 983 unchanged regions retain their evidence and review credit. The two former gaps now have Manual Data summaries and source notes consistent with the [authorization record](manual-fallback.md). The [inventory](../commentary/review.json) partitions all 131,088 bytes into 985 regions and 1,376 unit segments. I checked the segment locations against 975 distinct labels. [Verification](../commentary/verification.json) passed byte-identically and the reading copy was refreshed. No deferred ranges, new leads or new evidence for R1-C428 or R1-F591. Per user direction the prior redirect review stands and the next step is final editorial acceptance on the same checkpoint.

## Round 2 · pass-002 final handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The final map includes 131,086 evidence-backed bytes and two user-directed [Manual Data exceptions](manual-fallback.md). The underlying questions R1-C428 and R1-F591 remain unresolved. No further leads were produced or consumed. The historical incomplete handoff describes pass-001 only.

The [final review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed all 985 regions and 1,376 segments. The fresh rebuild was byte-identical. I checked the verification and audit hashes against both current source files and the original input, the [reading copy](../commentary/reading-after.asm) against fresh expansion, and both ordered review partitions against the current map. The state, current export, pass-002 checkpoint map, frozen commentary inputs and source mapping share SHA-256 3ae32728fca895ba632f425e96ea9af92640d904efe5a82c295c4fcf43c03ab8. Both configured validators returned ok. No toolkit issues found in [the report](toolkit-issues.md).

[Retention options](../archive-options.json) account for all 19 Markdown paths under analysis and commentary. Six additional records preserve the exception, redirect plan and review, and earlier commentary results. Only three superseded instruction copies are marked for omission. The NES profile passed validation and the [release references](gameplay.md#release-metadata) support the US year. Prepared for retention locally. No archive, deletion or publication performed.
