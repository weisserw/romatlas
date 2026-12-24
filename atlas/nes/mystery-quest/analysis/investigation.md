# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## R1 disassembly • pass-001 • incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Internal map 531 annotated regions, 17096 code and 48455 non-code, including the header and CHR. Physical offsets decimal, effective CNROM slot banks 0,1,2,3. Count natural opcode starts separately from classified bytes.

|Bank|File start|Code|Data incl. images/text|Classified|Unknown|Fetched starts|
|---|---:|---:|---:|---:|---:|---:|
|Header|0|0|16|16|0|0|
|PRG0|16|6144|2048|8192|0|1732|
|PRG1|8208|6968|1223|8191|1|1228|
|PRG2|16400|3351|4841|8192|0|105|
|PRG3|24592|633|7559|8192|0|261|
|CHR0|32784|0|8192|8192|0|0|
|CHR1|40976|0|8192|8192|0|0|
|CHR2|49168|0|8192|8192|0|0|
|CHR3|57360|0|8192|8192|0|0|

[Baseline verification](baseline-verification.json) and [pass-001 verification](pass-001-verification.json) byte identical, ROM SHA-256 36dc0c95e7330728476d4a5b41bce76d813e3293e4612fcbb19c0ae3136a6968. map.validate OK. Saved [internal state](state.json), [export](../maps/current.json), [checkpoint map](../maps/pass-001.json) SHA-256 420ba9cd83ed18d2e538d9dd9ffecc357e133cf4337944105431a3e11afd398a and [assembly](../generated/pass-001/game.asm). No incoming ready leads. No editorial or full source review yet. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Scenarios](scenarios.json), [gameplay](gameplay.md), [trace counts](r1/play.log). Natural startup, title, New Game, traversal and enemy windows reached 3326 distinct fetched PCs. Initial 130-frame fully traced probe timed out after 73 frames, discarded as evidence. Fresh run with capacity zero, detail intentionally dropped, aggregate losses zero. [play1.py](play1.py) saves paged physical coverage before each clear. All runs use 100 million tick and 30 second step caps. Artificial checkpoint, castle, encounter and fourth-cycle ending experiments explained loader and selector roles. No artificial fetches imported. Snapshot import restores live state directly, so late1.py saves it by name before branching. Additional basic play unlikely to resolve the single residual.

### Structural support

[Static walker](static1.py), [graph](graph1.py) and [annotation recipe](classify1.py) document the first build against empty state. Do not rerun writes over saved work. Vector entries $8000/$8103/$8102 initialize, save registers and return from interrupts. Static discovery budget 15000 yielded 1402 candidates with unresolved indirect at $837D. Toolkit decode graph combines natural roots with both direct successors and constrained dispatch. JSR $836A doubles A, pops the saved PC, indexes adjacent little-endian words starting at +1 and tail-jumps. Each table was bounded by neighboring handlers or a format break. $892F adjusts the stacked address over four parameter bytes. $B867 clamps actor index to 24, the four aligned dispatch arrays service two passes and axis routines. $C10A bounds seven handlers. $B32D onward installs castle-specific pointers for the indirect tail calls. All 8219 instruction starts checked for overlaps, the 50 alternate starts lie inside BIT operands and rejoin at identical ends. Primary view renders BIT, evidence records alternative PCs. Static confidence .97, observed 1.0, observed provenance applies to primary instructions only.

Independent static slices include $8404 restoring both scroll writes and PPUCTRL, $8A69 saving and restoring palette color across timer update, $8F47 extending tile compares into shared carry exits, $B97D selecting mirrored scroll paths, $BCEC and $C120 checking the same two allocation gates and sharing failure returns, $C1A6 and $C1C6 selecting a coordinate for $C00F, $C44F gating castle update calls by frame bits and $D17A selecting the zero variant of the $0438 loop. Natural entry unclaimed.

Inspected gaps against indexed references, indirect setup and adjacent terminators. $BC5D lone zero is explicitly addressed at $BC5E. $D192 onward has mirrored rows, area pointers and packed repeated layouts, with apparent JSR matches embedded in repeated records. $F500/$F844 tables anchor audio command and period ranges. Long FF tails classified generically. CHR banks have common glyphs and hundreds of distinct 16-byte patterns per bank. Generic group names indicate anchors, exact internal record schemas unresolved.

### Redirect

Only file [15087,15088) = $3AEF, CPU $BADF in PRG1 remains. $BAD4 invokes stack dispatcher, four words $8D51/$BAE2/$BAE0/$BB3B then isolated $60 before INC $2A. No direct pointer $BADF or ordinary fallthrough, case zero already selects RTS $8D51. A fifth word would straddle independent $BAE0. Local RTS stub versus residual data unresolved. Inspect selector producers and analogous dispatch exit layouts before deciding, avoid treating opcode or absence alone as proof. Commentary next on complete current source. Preserve this question for redirect.

## Round 1 redirect outcome

[Dispatch comparison and rejection review](redirect/r1-column/review.md) retains the single unknown at $BADF. No ready leads. Artificial placement crossing confirmed the linked encounter after direct slot initialization proved inconclusive. See R1-linked in [scenarios](scenarios.json).

## Round 2 disassembly • pass-002 • complete under user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized generic Data without structural proof only for the rechecked complement `[[15087,1]]` (10-byte cap, 1 used). File [15087,15088), PRG1 $BADF, remains ambiguous between RTS and literal after four dispatch words. [r1-column](redirect/r1-column/review.md) rejection stands, no ready leads or new replay. Added Manual ID 532 only, meaning unknown. Header 16/0 and PRG0–3 and CHR0–3 each 8192/0 classified/unknown. Code 17,096, other 48,456 including one fallback. Natural fetched starts unchanged at 3,326.

[Fallback handoff](fallback.md) records checks and hashes. State and export match [pass-002](../maps/pass-002.json), map validation passed and [rebuild](pass-002-verification.json) was byte-identical. [No toolkit issues found](toolkit-issues.md). Ready for commentary.

## Round 2 redirect closure • pass-002

After [commentary](../commentary/progress.md), checked all 532 intervals in [pass-002](../maps/pass-002.json). They cover [0,65552) without gaps. [Leads](leads.json) empty, no IDs added or updated. The [r1-column decision](redirect/r1-column/review.md) stands. Only file [15087,15088), PRG1 $BADF, uses the [Manual Data exception](fallback.md). RTS versus literal and reachability remain unresolved. No new experiments or further disassembly scheduled.
