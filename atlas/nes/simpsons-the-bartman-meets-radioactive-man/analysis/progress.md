# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input is the initialized workspace, no checkpoint or prior leads. Baseline pending.

## Pass 001, disassembly, incomplete

Started with the empty initialized state and no lead IDs in leads.json. Restored via map.load. Inspected image and verified baseline once (baseline-verification.json). Validated internal annotations, saved state.json and exported ../maps/current.json. Fresh checkpoint [pass-001-verification.json](pass-001-verification.json) confirms byte-identical ../generated/pass-001/game.asm rebuild, map ../maps/pass-001.json SHA-256 c33efd55d1a9adf37411d2f3866eba3973f2fda3b329a4aa22a397d190f77893. ROM SHA matched workspace.json. No commentary review in this phase. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Structural evidence

File offsets include 16-byte header. Mapper 4, fixed PRG 30/31. Reset $FFDB writes $86/87 and sets lower banks 0/1. $C4EA maps pair 2*A,2*A+1 while preserving X. Interrupt vectors $C11B and $C19D match entry and restore contracts. $C43E loop enters $FCC1, mode times nine at physical 3FE07, RTS via pushed init-1, NMI via $0033 and loop via $0036. Twelve records end at executable $FE63. Code roots and consumers in disc1.py and roots1.py. Static discovery budget 15000 on vectors plus mode handlers gave 203 candidates, one unresolved indirect at physical 10CD6. graph1.py extended direct paths using verified paired contracts and physical fetch roots. No follow-through from fixed code into an arbitrary lower window. Explicit roots for banked wrappers $C0xx (pair 26/27), $F33A and $F34E (20/21), $F857 and $FE63 family (28/29). Fixed code may have unknown lower slots. Direct paths checked for overlaps, unofficial decode, mapper stores, tail jumps and inline barriers. Static annotations describe structural paths only.

$E6D7 walks ten actor slots and dispatches via ($C3) for IDs >=2 with an explicit stacked return. Runtime C3/C4 and active $32 in m6_0 through m11_0 RAM identify six families at 4652, 9BAF, C23A, 11C43, 244A2 and 182B5. Six common fixed targets, coherent local handlers including shared return stubs and distinct following arrays constrain boundaries. $EBE9 selects slots 5–9, $EBF5 selects 0–4, $EC0E takes X directly. The stack consumers pull the caller PC, read 9 or 13 bytes then jump over them via $ECBC. These records explained apparent illegal opcodes. Carry/negative complementary branches skip embedded data at $8D77 in bank 8 and $E158 fixed. Other dispatch words and split arrays inspected with their indirect consumers, e.g. $8AAF, $9428 and $F899. build1.py documents classified physical intervals. It is a historical first-pass procedure, not safe to rerun over an existing map.

Checked residuals against direct references, physical fetches and nearby code. probe1.py screens for RAM access clusters and known calls in gaps. Isolated call-like triples in repetitive field sequences (e.g. 28A9D) lack coherent instructions. Uniform FF runs classified as non-code without asserting a fill purpose. Tile grids, repetitive indexed records and grouped parameters support generic data even where formats are unclear. CHR image role follows physical section and MMC3 pattern storage. No inferred gameplay use for every tile.

### Runtime and remaining work

[Scenarios](scenarios.json) records each base snapshot, hex RAM addresses with decimal values, per-step frame count / complete buttons / trace enabled, actual registers and banks. Evidence under run1/ includes local snapshots, frames, RAM and aggregate pages. Power-on to n3 was neutral. Early single-button parameters were ignored on NES (also t0–t3). Use buttons arrays as in play1.py, including [] for release. Reassert all buttons after snapshot import, clear trace on branches. Per-step max_operations 100000000, timeout_ms 240000. Exploratory 250-frame traced startup timeout at 60000 ms discarded and replaced by bounded windows. Trace Instruction capacity zero intentionally drops detail, no aggregate drops. Early title and start pages are physical coverage, subsequent pages include contexts. Initial controller variants without actual button input superseded by the g0 branch. Scenario gains are marginal physical ROM opcode starts in listed order, excluding RAM. 10827 distinct ROM starts, including artificial runs. Map marks 10787 starts covering 23440 instruction bytes Observed. Final confirmation prompt and retry added 40 starts already classified Static and corroborated those paths without any structural change.

Natural intro, chapter one, pause, junkyard traversal and enemy encounter confirmed. RAM branches from clean g0 at frame 1057 cover all six gameplay modes, flight, swimming, cold attacks, Limbo timer, crab and Brain-O arenas, continue, closing caption and credits. No natural win claimed. m4_0 lacked $0618, so $AC77 selected $60 and froze after the menu. No frozen execution used. Corrected using stage selector 1 from m6_0. prompt and retry show menu and return. ending and credits avoid skip buttons. $9D31 decrements $04A2/3, so tagline shortened that timer to 2. Later similar cave and chamber probes yielded zero new starts. Gate approach stayed outside. Representative late systems reached, further boss defeat, timed warp and rare routes deferred pending specific needs. See [gameplay](gameplay.md).

No preexisting lead IDs to resolve. Redirect should investigate mixed code and scripts at bank 3 $A000 onward (e.g. physical 613A JSR $F176 amid FF and local words), 5, 6 and 12. Resolve the engine's data-driven continuation contracts and exact record boundaries before extending through these streams. Audio pair 26/27 has dispatch through $38 and $3C, with mixed routines and parameter data around physical 346BC and 35032, and vectors at 37784. Resolve record starts, callbacks and safe intervals in those large gaps. The $FECA vicinity restores the caller pair before JSR $94C0, so do not assume bank 8 on that call. Physical 114CF has an independent aligned handler. These require distinct indirect-consumer research beyond straightforward traversal. Remaining exact intervals in pass-001-unknown.json.
ROM classification: 91.63% (360305 / 393232 bytes classified; 32927 bytes unknown).

58812 code, 301493 data including images and header. 1624 regions with structural evidence. 191 half-open decimal intervals in pass-001-unknown.json.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3214|4646|7860|332|
|PRG 1|2594|5441|8035|157|
|PRG 2|6485|1424|7909|283|
|PRG 3|76|1293|1369|6823|
|PRG 4|1650|6433|8083|109|
|PRG 5|2139|5128|7267|925|
|PRG 6|1992|3199|5191|3001|
|PRG 7|0|8192|8192|0|
|PRG 8|3871|4179|8050|142|
|PRG 9|6457|824|7281|911|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|2276|1082|3358|4834|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|6680|650|7330|862|
|PRG 19|1280|6623|7903|289|
|PRG 20|455|7735|8190|2|
|PRG 21|0|8192|8192|0|
|PRG 22|0|8192|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|1522|0|1522|6670|
|PRG 27|58|1917|1975|6217|
|PRG 28|5322|2632|7954|238|
|PRG 29|0|8192|8192|0|
|PRG 30|6217|1846|8063|129|
|PRG 31|6524|665|7189|1003|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|

## Round 1 — commentary active

[Disassembly handoff](pass-001-handoff.md) from initialized input to pass-001, byte-identical. No lead IDs consumed or produced. Coordinator verified the unique byte count and map hash. Commentary input pass-001, pending current-source review.

## Round 1 — commentary checkpoint

[Commentary 001 handoff](commentary-001-handoff.md) on pass-001, all current classified source covered, [verification](commentary-001-verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. No lead IDs received or issued. No toolkit issues found. Classification remains incomplete. See [questions for redirect](../commentary/uncertainties.md) and [commentary progress](../commentary/progress.md).

## Round 1 — redirect active

Input pass-001 and commentary 001. No prior leads.

## Round 1 — redirect checkpoint

[Redirect 001](redirect-001-handoff.md), attempt [r1-a](redirect/r1-a/evidence.md) on verified pass-001 c33efd55d1a9adf37411d2f3866eba3973f2fda3b329a4aa22a397d190f77893 and commentary 001. Replaced bare-word screening with stacked RTS placement grammar, nested terrain pages, music traversal and paired control-flow checks. No incoming IDs. Ready R1-PAGES, R1-AUDIO, R1-FIXED, R1-STRIDES, R1-ROUTINES and R1-FIELDS. Inventory partitions 32,927 unknown bytes, including 32 deferred, no classification changes. Static inference only. No toolkit issues found.

## Round 2 — disassembly active

Input pass-001, commentary 001 and six ready leads from redirect 001 above.

## Pass 002, disassembly, incomplete

Restored pass-001 via map.load. Preserved all existing annotations. [Review](check2.py) checks the [redirect inventory](redirect/r1-a/proposals.json) against immutable physical bytes and prior boundaries. Used bounded analysis.decode on every added code span in its stated paired lower windows and fixed PRG 30/31, with lower slots unspecified for fixed code. Checked direct destinations, inline skips, new edges into established instructions, opcode lengths and reference sites. [Annotations](build2.py) are historical, for pass-001 input only. All additions Static, no new reachability claims. See [original evidence](redirect/r1-a/evidence.md), [results](redirect/r1-a/results.txt), [outcomes](leads.json) and [counts](pass-002-counts.md). File offsets in prose use hex.

* **R1-PAGES verified**, 15,234 bytes. Recomputed distinct pages in 15 placement and six collision grids, including split 5FC6 across banks 2 and 3 and shared row addresses at 136AE and 13D46. The scanner counts four-byte records then six-byte records, the terrain consumer reads count times five plus one. Every stacked handler start agrees with a decoded entry except 18EF8, whose stored value plus one enters an operand at 1900B. Retained the word as data and the repeated aligned handler at 1900A. The single RTS at 13D57 has positive independent support from the placement stack contract.
* **R1-AUDIO verified with corrected split**, 12,887 bytes. Checked all 85 initializer words, scripted callbacks, pitch counts, 24 four-voice directories, 224 voice words, 1,620 phrase words, 357 distinct note spans and 12 noise lists. An initial 256-byte phrase limit missed 20 bytes. EnterPhrase adds the carry after ASL to the high byte, allowing 512 bytes per list. At 34ECA–34ED6 inclusive, the last thirteen proposed parameter bytes implement the same twelve-byte RAM $29 recurrence as observed $C549 then RTS, immediately before the next scripted handler. Effect 62 starts with timer $40. Decrement, halve and XOR $1F permit indices 0–31 into $8EAA, so the read can extend through the helper into the next observed routine. Code classification preserves this dual interpretation. No particular effect playback claimed.
* **R1-FIXED verified**, 1,131 bytes. Checked the nine sweep targets and five- and three-command lists, stack exits, BIT mask branch joins, actor type and carry searches, frame radii, placement claims and score tails. Short $0643 store at 3F144 joins the same advancement sequence as the timer path and matches 3F734.
* **R1-STRIDES verified**, two bytes. Added the actual $80FA,X values to seven, using the low seven bits of field seven from saved $0709 starts. Modes 6–11 yielded 90, 94, 50, 39, 1 and 155 records terminating at 2876D, 293CB, 296C7, 29A13, 29FC3 and 2A9C5. No larger selector domain inferred.
* **R1-ROUTINES verified**, 768 proposed bytes plus five. Checked matching actor disposal tails, selector and movement patterns, local branch joins and cue wrappers. Reopened 24824 under the narrower two-byte stack precondition. PLA TAX duplicates the exact restore it jumps to at $8802 within the immediately preceding child setup. Discard the upper saved slot then restore the next one and use it for placement, ultimately restoring the parent before RTS. The normal one-push path goes straight to $8802. No two-push caller known. The repeated restore, exact local join, X use and balanced exit under this precondition distinguish a structural alternate entry from incidental data.
* **R1-FIELDS verified**, 2,873 proposed bytes plus seven. Checked indexed bases, recurring values, text spacing and boundaries. Scanned biased indexed references within 32 bytes of deferred starts. CMP $8B72,X with X from area supports B84–B86 for panels 2–4. CPX #3 and X-preserving MoveRight bound the $859D,X lane lookup to include 45AE–45AF for slots 1–2. At 244D8–244D9, adjacent small values $08,$09 are bounded by the last aligned arena vector and independent $84CA vector entry. PHP then ORA would consume the first byte of that entry and immediately hit KIL. No complete code path fits. Classified generic data without asserting a table layout.

No unchanged retries recommended. The [46 scenarios](scenarios.json) already cover normal intro and early encounters, representative artificial modes 6–11, late bosses, ending and credits. Later similar chambers yielded no new starts, and the failed gate attempt supplies no selector for the residuals. No new inputs, RAM edits or execution in this pass. Distinct fetched ROM starts remain 10,827 including artificial scenarios, with 23,440 bytes marked Observed and 40 other fetched starts previously marked Static. [Gameplay](gameplay.md) unchanged.

Only [19 intervals](pass-002-unknown.json) remain, all isolated $60 or the pair at 6A9E. Direct checks, same-pair word and minus-one search, short pattern comparisons and nearby indexed bases leave RTS versus non-code ambiguous. At 1E4B the following ten bytes match a mode transition after RTS at 2F8C, but the preceding path there falls into the return while here it jumps elsewhere. At 13500 the branch skips both JMP and the single byte. At 6A9E the palette loop stops at index six before these two bytes. Consider an independent stacked target, selector, or a demonstrable non-code boundary pattern in redirect. A blanket inference from the opcode or lack of callers is insufficient. No untested ordinary progression shortcut is known for these fragments.

Validated internally, saved state.json, exported ../maps/current.json and generated [pass-002](../generated/pass-002/game.asm). [Verification](pass-002-verification.json) confirms byte-identical rebuild. Commentary 001 preserved, updated source review pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Map SHA-256 849b8df1f6b985f19dc7f337aea188de54e35f4e73c003709e269c7d783fb82f.

ROM classification: 99.99% (393212 / 393232 bytes classified; 20 bytes unknown).

64172 code, 329040 data including images and header. 2163 regions with structural evidence. 19 half-open decimal intervals in pass-002-unknown.json.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG 0|3267|4924|8191|1|
|PRG 1|2594|5598|8192|0|
|PRG 2|6494|1698|8192|0|
|PRG 3|1625|6564|8189|3|
|PRG 4|1699|6493|8192|0|
|PRG 5|2492|5699|8191|1|
|PRG 6|2517|5675|8192|0|
|PRG 7|0|8192|8192|0|
|PRG 8|3922|4268|8190|2|
|PRG 9|6594|1595|8189|3|
|PRG 10|0|8192|8192|0|
|PRG 11|0|8192|8192|0|
|PRG 12|2711|5481|8192|0|
|PRG 13|0|8192|8192|0|
|PRG 14|0|8192|8192|0|
|PRG 15|0|8192|8192|0|
|PRG 16|0|8192|8192|0|
|PRG 17|0|8192|8192|0|
|PRG 18|6974|1210|8184|8|
|PRG 19|1312|6880|8192|0|
|PRG 20|455|7737|8192|0|
|PRG 21|0|8192|8192|0|
|PRG 22|0|8192|8192|0|
|PRG 23|0|8192|8192|0|
|PRG 24|0|8192|8192|0|
|PRG 25|0|8192|8192|0|
|PRG 26|2596|5596|8192|0|
|PRG 27|95|8097|8192|0|
|PRG 28|5356|2835|8191|1|
|PRG 29|0|8192|8192|0|
|PRG 30|6222|1970|8192|0|
|PRG 31|7247|944|8191|1|
|CHR 0–15 each (8 KiB)|0|8192|8192|0|

## Round 2 — commentary active

Input [pass-002](pass-002-handoff.md), independent count and checkpoint hash confirmed. Preserve commentary 001 under analysis/round-1/.

## Round 2 — commentary complete for current source

[Handoff](commentary-002-handoff.md) on pass-002. All six R1 leads incorporated. Verified byte-identical local listing and refreshed reading copy. Structural classification still lacks 20 bytes in 19 intervals. No pending classified source or new toolkit issues. Editorial audit pending.

## Round 2 — redirect active

Input pass-002, [commentary 002](commentary-002-handoff.md). Confirmed source hash, reading copy and frozen state. Six R1 leads verified, no outstanding ready IDs.

## Round 2 — redirect checkpoint

[Redirect 002](redirect-002-handoff.md) after pass-002 849b8df1f6b985f19dc7f337aea188de54e35f4e73c003709e269c7d783fb82f and commentary 002. Six R1 IDs verified, none added or changed. Attempt [r2-a review](redirect/r2-a/review.md) compared supported return contracts and data controls, split vectors and full indexed displacements. No discriminating structural inference for [19 intervals](redirect/r2-a/results.txt), no new execution. [Verified](pass-002-verification.json) classification unchanged at 393,212 / 393,232, 20 unknown. Incomplete pending coordinator review. No toolkit issues found.

## Round 2 — coordinator rejection review and final editorial acceptance in progress

I accept [the redirect review](redirect/r2-a/review.md) on unchanged pass-002. Checked the [physical ledger and controls](redirect/r2-a/results.txt), boundary and address logic in [the test](redirect/r2-a/test.py), and source around EraseCreditLines, ReverseVerticalWalker and SetLocalColors. The jump at 1E48 bypasses 1E4B, unlike the fallthrough at the analogous credit transition. The +4 branch skips the byte at 13500 and both directions already tail out. A distinct exit in the horizontal walker has a carry edge. No repetitive independent exit contract emerges from the 67 post-jump and 20 post-return controls. Cases like 25C86 have their own directory support. Unlike the accepted alternate restore at 24824, a lone return provides no internal stack or join constraint. The data counterexamples 4C27 and 132FA rule out a blanket opcode rule only. The seven colors end before 6A9E and the following grid has no comparable prefix across the six grids. Two identical bytes here cannot distinguish adjacent stubs from a separator. No inference requires natural reachability. The six-mode progression and ending evidence offers no missing discriminating selector. No supported narrower role or useful changed test remains. Terminal incomplete classification is justified, editorial and verification gates still pending.

## Round 2 — terminal incomplete handoff

ROM classification: 99.99% (393212 / 393232 bytes classified; 20 bytes unknown).

[Terminal result and exact residual table](terminal-handoff.md). Pass-002 unchanged after redirect 002 and [final editorial acceptance](../commentary/editorial-audit.md). No additional lead IDs. Both map validators passed. [Audit](../commentary/audit.json) reviewed 2,182 regions and 3,173 records, verified byte-identical source and refreshed the reading copy. No toolkit issues found. [Archive options](../archive-options.json) prepared. No archive, cleanup or publication. Orchestration ends with structural classification incomplete.
