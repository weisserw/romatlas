# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 disassembly • pass-001 • incomplete

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) both verified byte-identical. map.validate succeeded, internal [state](state.json) and [portable checkpoint](../maps/pass-001.json) saved with [generated source](../generated/pass-001/game.asm). No incoming leads. No attempt supersedes existing work.

ROM classification: 99.98% (65537 / 65552 bytes classified; 15 bytes unknown).
Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 715 | 8186 | 6
PRG1 | 6817 | 1370 | 8187 | 5
PRG2 | 5758 | 2430 | 8188 | 4
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22145 | 43392 | 65537 | 15

816 annotated regions, 816 with evidence, 32 labels. 4319 distinct PRG instruction starts covering 9269 bytes, 300 RAM PCs counted separately. Natural PRG instruction bytes 7486 .
Unknown physical file ranges inclusive 023B–0240, 2834–2836, 31D2–31D2, 3F53–3F53, 530F–5311, 5559–5559

The table uses physical 8 KiB banks. Data includes the header and CHR transfer sources. Instruction coverage counts complete decoded intervals at contextual PRG starts, distinct from structural coverage. Labels and editorial review are preliminary. [Scenarios](scenarios.json) contain replay inputs, release intervals, RAM edits, captures and incremental PRG gains. [Gameplay notes](gameplay.md) distinguish sources from tested routes. Natural single and simultaneous play, pause, artificial completion into level 2, stages 3/5/8/10/11, boss and ending. Further ordinary variants gave diminishing new structure. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no bugs identified, no checkpoint blocker.

### Evidence and handoff

* D1-boot verified. [Vector discovery](pass1/discover.json) from FFF1, FF81, FF80 yields 26 candidates with indirect NMI exit. MMC1 reset via FFF4 sets fixed-last, then 8251 selects control $12 and serial PRG zero. $13 changes mirroring without changing PRG. [Store and bridge check](pass1/check.py) enumerates absolute mapper stores. CHR setters FFC9/FFDD change pattern banks. All accepted ROM fetches satisfy CPU minus $7FF0 = file offset, effective PRG [0,1,2,3]. An initial 130-frame traced startup hit the 60-second timeout. A fresh emulator used short separate captures instead, with zero detail capacity by design, no aggregate drops, no use of stale traces.
* D1-flow verified. [Graph](pass1/scan.py) applies toolkit opcode forms from [decoder](pass1/decode.py), direct control flow including call continuations, vector/fetch roots, and inspected alternate entry contracts. No overlapping instructions. $CB9E loads nonzero before BNE so $CBA2 is a four-value lookup, not fallthrough. $91D2 doubles the type, reads paired words at $8B0E, dispatches through $92BB. Adjacent $8B8E per-type flags and handler bodies constrain 64 slots, including RAM. $D5A3 bounds commands to 23 for split vectors $D970/$D987 and script handlers. $8D80 installs pause, $8C01 accepts X/Y scene destinations from $C88D, $C1EC, $962A and $8025. [Annotation recipe](pass1/annotate.py) records special slices and [gap inspection](pass1/gaps.py) checks neighboring consumers, biased indexed bases and grouped noninstruction patterns. Generic data describes structural classification, without claiming complete schemas.
* D1-CHR verified storage. [Overlay decoder](pass1/overlay.py) shows the 17 $C410 records. File base $8010 plus lower CHR slot number times $1000 plus PPU offset. End addresses from this helper are nominal, use annotate.py's clamping at $1000 for indices $18 and $5A, where transfer tails depend on the other slot. Overlaps are page-copy behavior. PPU patterns mixed with repeated streams, indexed level resources, audio and RAM overlay sources are physically Data. Review overlays as executable payloads in commentary. $5A to $0200 supplies entries $0200/$0277/$02C7, $48 to $0700 prepares players, $1E to $0700 prepares map, $00 to $03FF supplies level-clear entries $03FF/$0402 including PRG bridges $8010/$8013/$8019, $2A and $36 load ending logic at $0600/$0653. $60 physical $E856..$E955 matches all 256 bytes of [move11](pass1/move11.ram) at $0700. RAM $0700 and $077C share $0709 and $0747 exits via $8025. [Win trace](pass1/win.json) and [ending](pass1/ending.png) verify edited scenario, no claim of natural victory.
* D1-remnants deferred to redirect. CPU $822B–30 between terminal jump and player buffer setup has six heterogeneous bytes with neither a secure instruction contract nor clear repeating layout. Check CHR overlay operands, indirect and biased consumers and non-code interpretation. $A824 jumps to $A5C5 beside a second trampoline, $D2FF jumps to $D3F1 immediately after repeated triplets. Both plausible, but target validity alone insufficient. Examine local alternatives and compare target preconditions with sibling paths and neighboring table extents. $B1C2/$BF43/$D549 are isolated RTS bytes after terminal transfer or return. Check for computed landing, repeated epilogue organization and inline data before any conclusion. Direct flow and capture sets did not independently resolve them. No death or unused claim. Natural and artificial progression did not identify further roots here.

## Round 1 redirect · r1-contracts

[Evidence and rejection review](redirect/r1-contracts/handoff.md) on pass-001. New [leads](leads.json) R1-score, R1-row and R1-history propose 12 Static bytes from an indirect cue parser with saved RAM, a matched borrowed-stack jump group and a bounded growth lookup with a segment-specific history continuation. R1-mover, R1-shake and R1-axis remain blocked after checking literal false positives, biased lookups, matched terminal pairs and control flow. Sound commentary should split streams at DBE6 and DBF3. No live entry claims or map edits.

## Round 2 disassembly

**Incomplete · pass-002**. Restored pass-001, retained its 816 records exactly and verified three Static additions under MMC1 PRG [0,1,2,3]. No new reachability claims. [Checks](pass2/verify.py), [annotations](pass2/annotate.py), [results](pass2/results.txt), [lead history](leads.json). map.validate passed. [State](state.json), [current export](../maps/current.json) and [checkpoint](../maps/pass-002.json) identical. [Source](../generated/pass-002/game.asm) rebuilt [byte-identically](pass-002-verification.json). [Internal counts](pass2/report.py) round up despite remaining holes.

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 721 | 8192 | 0
PRG1 | 6820 | 1370 | 8190 | 2
PRG2 | 5761 | 2430 | 8191 | 1
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22151 | 43398 | 65549 | 3

819 regions with evidence, 35 labels. Unknown file offsets 31D2, 3F53, 5559.

* R1-score verified Data #817 file 023B–0240. CHR +00 copy loop and all ten destination bytes match three edited-route RAM captures even though the later +24 upload has replaced the loop. Cue 2B reads E3 via DBBE. Command 02 consumes one byte before E8 stops, leaving the independent 8231 code intact.
* R1-row verified Code #818 file 2834–2836. A824 completes the three JMPs to row logic before A827’s separate subtraction branch entry. A53B stack with space and A78B prior face state satisfy A5C5, whose pushes match A781 or emit two blanks. A5E4 returns to A7B1 via JMP with stack cursor intact. File 55B8 spans STY and TAY.
* R1-history verified Code #819 file 530F–5311. Carry-clear 9D6D and conditional subtraction close growth over 0..21 step three. D388 comparison maps distance three to one plus carry. Lookup ends D2FE. Before type 5 at D302, D2FF bypasses only D3EC’s gate. X=current slot, Y=owner and valid segment history permit D3F1 wave and motion tests, optional delta at D41C and display flags through RTS.
* R1-mover blocked at B1C2. B1BF tail ends at 89E2.
* R1-shake blocked at BF43. BF40 tail ends at 8208. Compare 9F08 with actual bypasses.
* R1-axis blocked at D549. D548 already handles both arms, unlike E139 with separate tests.

These three isolated $60 bytes each admit RTS or a standalone literal. No other one-byte PRG data region is established. This comparison is affected by selection because ambiguous singletons were deferred. No adjoining table or required return found. See [prior evidence and rejection review](redirect/r1-contracts/handoff.md). Redirect can assess the joint epilogue pattern versus separators, including the scope of comparable bypass paths. Synthetic RTS execution cannot distinguish them.

Reused [gameplay](gameplay.md) and [scenarios](scenarios.json), including edited level clear, later stages, boss and ending. Deferred stages and variants have no identified connection to these transfers. No replay or edits. Coverage unchanged at 4,319 distinct PRG starts spanning 9,269 bytes, 7,486 natural bytes, 300 RAM PCs separate.

Commentary next. Update all three gaps and inventory. Split DB94–DBE5 pointers from DBE6 and DBF3 effects. [Stream boundaries](redirect/r1-contracts/streams.txt) independently checked against subsequent starts, stop bytes and the DD7F–DD8D settings gap. 38 distinct PRG streams, including DD8E onward through DE11. Existing Data covers this. [Toolkit report](toolkit-issues.md) has one missing feature NES-01, no identified bugs or blockers. Scratch 8 KiB, 20 GiB free.

## Round 2 · commentary · pass-002

[Carry check](../commentary/work/carry.py) confirmed all 816 prior map records unchanged. Matched the six-byte event and the two added jumps to pass 2. The comparison at distance three sets carry before adding growth, preserving the last column of each frame triplet. The history jump skips exactly the AddedSegment gate. Masking the sound cue yields 41 pointer slots with 38 distinct PRG effects, one alias and two RAM targets. Parsed to the exact stop for each PRG stream and each five-byte sweep template. [Current source handoff](../commentary/progress.md) and [residuals](../commentary/uncertainties.md). No new evidence of entry at the three singletons.

## Round 3 · disassembly · pass-003

Classification complete under the user's explicit structural proof exception for physical decimal offset/length pairs `[[12754,1],[16211,1],[21849,1]]` only. [Preflight and annotations](pass3/annotate.py) checked this exact complement independently in the loaded store's file, current export and pass-002 before edits. [Prior state](pass3/state-before.json) matches [pass-002](../maps/pass-002.json). All 819 prior records remain unchanged.

MMC1 PRG [0,1,2,3]. Manual generic Data #820 file $31D2 / CPU $B1C2 (R1-mover), #821 $3F53 / $BF43 (R1-shake), #822 $5559 / $D549 (R1-axis). Each is one $60 with unknown meaning, no label and zero confidence in an inferred role. The [prior review](redirect/r2-returns/handoff.md) found the first two tails return elsewhere and the third helper already returns on both paths. A spare RTS and a standalone byte remain indistinguishable. The exception settles classification only. [Lead history](leads.json) remains blocked on those interpretations pending independent evidence. No new gameplay or reachability claim. [Coverage](scenarios.json) remains 4,319 PRG starts spanning 9,269 bytes, 7,486 natural bytes and 300 separate RAM PCs.

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Bank | Code | Data | Classified | Unknown
---|---:|---:|---:|---:
Header | 0 | 16 | 16 | 0
PRG0 | 7471 | 721 | 8192 | 0
PRG1 | 6820 | 1372 | 8192 | 0
PRG2 | 5761 | 2431 | 8192 | 0
PRG3 | 2099 | 6093 | 8192 | 0
CHR0 | 0 | 8192 | 8192 | 0
CHR1 | 0 | 8192 | 8192 | 0
CHR2 | 0 | 8192 | 8192 | 0
CHR3 | 0 | 8192 | 8192 | 0
Total | 22151 | 43401 | 65552 | 0

822 annotated regions, 35 labels.

[Store](state.json) validated before edits, after annotation and after reload. [Counts](pass3/report.py) checked equality with [export](../maps/current.json) and [pass-003](../maps/pass-003.json). Portable validation passed. [Fresh source](../generated/pass-003/game.asm) rebuilt [byte-identically](pass-003-verification.json), also checked with cmp. [Toolkit report](toolkit-issues.md) retains one missing feature NES-01, no known bugs or blockers. Scratch 8 KiB, 20 GiB free. Commentary next for pass-003, including the three explicit exceptions. Editorial acceptance pending.

## Round 3 · terminal handoff · pass-003 accepted with three Manual exceptions

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Structural evidence covers 65,549 bytes (22,151 Code and 43,398 Data). The user authorized generic Manual Data for exactly [[12754,1],[16211,1],[21849,1]] in decimal physical file offsets and lengths. These three $60 bytes bring mapped Data to 43,401. The [rejection review](redirect/r2-returns/handoff.md) remains valid. No new evidence distinguishes a return instruction from a standalone literal. Meaning and reachability remain open. No ready [lead](leads.json) or pending phase remains.

The validated store, portable map, [checkpoint](../maps/pass-003.json) and frozen commentary inputs match. [Checkpoint rebuild](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) both matched the unchanged ROM. The [review](../commentary/review.json) covers all 822 regions and 1,133 fragments. See [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial findings](../commentary/editorial-audit.md) and [limits](../commentary/uncertainties.md). NES-01 remains a nonblocking [missing feature](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the exception and game profile. Checked all 28 Markdown files against the toolkit selection rules. Twelve additional results and handoffs selected, six superseded instruction copies omitted. No archive, cleanup or publication performed. Scratch 8 KiB, 20 GiB free.
