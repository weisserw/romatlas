# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active
Input initialized workspace, no checkpoint or ready leads. Baseline pending.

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

## Round 1 — commentary active
Input pass-001. No ready lead. Carry BADF to redirect.

## Round 1 — commentary handoff

[Progress](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md), [review](../commentary/review.json), [verification](../commentary/verification.json), [reading copy](../commentary/reading-after.asm). All 532 entries covered, 1007 reviewed units. Byte-identical after symbolization. No classified source deferred. No new traces or map changes. No toolkit issues found in [report](toolkit-issues.md). Editorial audit pending.

Redirect retains file [15087,15088) only. ColumnPhase writers $99F1, $B9E6, $BB38 and $BBB2 support the four entries but do not prove what follows. Compare sibling dispatch exits and alternate computed entries before deciding. See source/game.asm lines 9934–9960 in commentary.

## Round 1 — redirect active
Input pass-001 and round 1 commentary. No ready leads. Investigate BADF and remaining actionable avenues.

## Round 1 — redirect r1-column closed, final editorial acceptance active

Input and output pass-001 unchanged. No incoming, added or updated IDs in [lead history](leads.json). [Plan](redirect/r1-column/plan.md) and [rejection review](redirect/r1-column/review.md). Coordinator inspected test.py, test.log, the dispatch, writers and table in source, castle.log and 1.json. Phase 2 actually fetched $BAE0 three times. A fifth pointer would consume that instruction's opcode. This excludes that layout alone. No matching exit convention among the 19 layouts or independent producer supports the isolated return. Even the zero slot refers elsewhere. A valid stack and one legal opcode do not supply the independent effects or continuation that supported other disconnected code. Neither repeated data nor a record boundary accounts for this lone byte. The negative reference search has limited scope and does not prove non-code. No finer split, corrected inference or productive test identified. Accept terminal incomplete classification, file [15087,15088), PRG1 CPU $BADF. The improved origin shortcut reached the linked encounter and firing under edits. No map changes. No toolkit issues found.

## Round 1 — terminal handoff, classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounding hides the sole unresolved byte at file $3AEF, PRG1 $BADF. [Review](redirect/r1-column/review.md) accepted after primary checks above. [Leads](leads.json) has no ready items. Final [pass-001](../maps/pass-001.json) matches both frozen references, current map and internal state. Store and map validation passed. [Checkpoint rebuild](pass-001-verification.json) and [final commentary verification](../commentary/verification.json) byte identical. [Editorial audit](../commentary/audit.json) passed for 532 regions and 1,007 units including the explained gap. [Current reading copy](../commentary/reading-after.asm) contains the verified source. [Final commentary handoff](../commentary/progress.md). [No toolkit issues found](toolkit-issues.md).

[Archive options](../archive-options.json) select the disassembly report and redirect plan and review. All extra Markdown accounted for, no scratch documents. Release references in [gameplay](gameplay.md). No archive or publication performed. 22 GiB free, no analysis/scratch directory.

## Round 2 disassembly • pass-002 • complete under user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized generic Data without structural proof only for the rechecked complement `[[15087,1]]` (10-byte cap, 1 used). File [15087,15088), PRG1 $BADF, remains ambiguous between RTS and literal after four dispatch words. [r1-column](redirect/r1-column/review.md) rejection stands, no ready leads or new replay. Added Manual ID 532 only, meaning unknown. Header 16/0 and PRG0–3 and CHR0–3 each 8192/0 classified/unknown. Code 17,096, other 48,456 including one fallback. Natural fetched starts unchanged at 3,326.

[Fallback handoff](fallback.md) records checks and hashes. State and export match [pass-002](../maps/pass-002.json), map validation passed and [rebuild](pass-002-verification.json) was byte-identical. [No toolkit issues found](toolkit-issues.md). Ready for commentary.

## Round 2 commentary handoff

[Current review](../commentary/progress.md) complete across [0,65552) on pass-002. Preserved [prior commentary](round-1/commentary/), reconciled 532 regions and 1007 units, clarified column transfer and isolated Manual byte at 15087. Meaning remains unknown. No deferred source. Fresh [verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Final editorial audit pending.

## Round 2 redirect closure • pass-002

After [commentary](../commentary/progress.md), checked all 532 intervals in [pass-002](../maps/pass-002.json). They cover [0,65552) without gaps. [Leads](leads.json) empty, no IDs added or updated. The [r1-column decision](redirect/r1-column/review.md) stands. Only file [15087,15088), PRG1 $BADF, uses the [Manual Data exception](fallback.md). RTS versus literal and reachability remain unresolved. No new experiments or further disassembly scheduled.

## Round 2 terminal handoff • pass-002

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

From pass-001 to [pass-002](../maps/pass-002.json), 65,551 bytes retain structural support. Only [15087,15088) uses the user-authorized [Manual Data fallback](fallback.md). Neither RTS nor literal is established. No execution claims changed. No [lead IDs](leads.json) consumed, produced or revised. Prior [rejection review](redirect/r1-column/review.md) retained.

Store and portable map validation passed. State, export, checkpoint and both commentary references agree. [Checkpoint](pass-002-verification.json) and [commented source](../commentary/verification.json) rebuilt byte-identically. [Strict audit](../commentary/audit.json) passed across 532 regions and 1,007 units. [Commentary handoff](../commentary/progress.md), [reading copy](../commentary/reading-after.asm) and [remaining uncertainties](../commentary/uncertainties.md). No deferred editorial work. [No toolkit issues found](toolkit-issues.md).

Checked the archive.py selection rules against every Markdown path. [Options](../archive-options.json) preserve the fallback and prior conclusions and omit only three superseded copies of instructions. Rechecked the [game profile sources](gameplay.md). No archive, cleanup or publication performed. 22 GiB free and scratch absent.
