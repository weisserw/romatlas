# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Round 1 · redirect r01-fixed-tails · incomplete

Input pass-001 and commentary 7467b04b unchanged. [Exact complement and rejection review](redirect/r01-fixed-tails/review.md) and [audit results](redirect/r01-fixed-tails/results.txt) compare post-JMP returns, data envelopes, stack producers, dispatch and CPU aliases. Added blocked [R1-C428 and R1-F591](leads.json), no ready leads. Zero proposed and accepted bytes. Physical $1C438 and $1F5A1 remain ambiguous despite strong local resemblance to RTS. [Room $EF](redirect/r01-fixed-tails/transition.txt) tested an independent ending selector through a patched boundary, confirming existing static code. Frozen pass-001 counts above remain separate. No toolkit issues found in [the report](toolkit-issues.md). Coordinator rejection review pending.

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

## Coordinator disposition

[Rejection review accepted, final handoff](progress.md#round-1--terminal-handoff--classification-incomplete). No ready proposals. The two singleton roles remain unresolved.

## Round 2 · pass-002

[Disassembly handoff and counts](progress.md#round-2--pass-002-disassembly-handoff). The user authorized a batch-only generic Data fallback for ten or fewer remaining bytes. The two $60 singletons at physical $1C438 (bank 14, $C428, R1-C428) and $1F5A1 (bank 15, $F591, R1-F591) received Manual annotations with zero confidence. The [prior analysis](redirect/r01-fixed-tails/review.md) leaves both hypotheses blocked. Neither meaning nor reachability is established. No new experiments. The header and each bank 0–15 have 16 and 8,192 mapped bytes respectively with no gaps. Two mapped bytes lack structural evidence. [Verification](pass-002-verification.json) passed byte-identically.
