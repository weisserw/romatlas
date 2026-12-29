# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input initialized state (0 regions), no checkpoint or incoming leads. Baseline pending.

### Pass-001 verified structural handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Internal map has 570 nonoverlapping regions with structural evidence throughout, 75 labels. Total 28696 code and 102392 data including iNES. No explicit Unknown or gaps. Of 13501 decoded instructions, 5218 distinct accepted ROM opcode starts cover 11157 bytes. Normal gameplay alone accounts for 4512 starts and 9608 bytes, edited scenarios add 706 starts and 1549 bytes. Remaining code is Static. Confidence is per region in the internal store. Physical 8 KiB banks follow the 16-byte header.

| Bank | Code | Data | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 225 | 7967 | 8192 | 0 | 215 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 274 | 7918 | 8192 | 0 | 67 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 7484 | 708 | 8192 | 0 | 2462 |
| 5 | 1492 | 6700 | 8192 | 0 | 69 |
| 6 | 1100 | 7092 | 8192 | 0 | 633 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 1483 | 6709 | 8192 | 0 | 254 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 8192 | 0 | 0 |
| 12 | 1066 | 7126 | 8192 | 0 | 209 |
| 13 | 1987 | 6205 | 8192 | 0 | 403 |
| 14 | 6183 | 2009 | 8192 | 0 | 2879 |
| 15 | 7402 | 790 | 8192 | 0 | 3966 |

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated, generated and rebuilt byte-identically. Internal map.validate passed. [State](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). Verified map SHA-256 56114db8849166bdf554454a30b45be777b751df82ba116de5371a6ad53c8d99. Input SHA-256 unchanged. No incoming lead IDs. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Silent Service. [Investigation](investigation.md) records vector-led discovery, switch and interrupt contracts, static handlers, data inspection and unresolved reachability. [Routes](scenarios.json) cover title, convoy, practice, Pacific map, tower, binoculars, gauges, cursor-edited patrol, mission summary, Hall of Fame and return to title. Separate [gameplay notes](gameplay.md). Static code and data include untested paths. No claim about all mechanics or compatibility.

Next phase is commentary and independent structural review. Prioritize the dispatcher and interrupt pairs, parallel audio setters, self-loop slots and overlapping PPU resources detailed in the investigation ledger. Editorial coverage and readable-source completion remain open.

## Round 1 · commentary in progress

Input pass-001, full classified source. Percentage reported before phase change. No incoming lead IDs.

### Round 1 commentary handoff

[Current-source review](../commentary/progress.md) covered all 570 regions on pass-001. No deferred ranges, no structural changes. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. [Redirect notes](../commentary/uncertainties.md) cover indexed class lookups near the selector-three code boundary and the extra convoy increment. Final editorial acceptance pending. No toolkit issues found in [report](toolkit-issues.md).

## Round 1 · redirect in progress

Input pass-001 with verified commentary 2b949aea, 570 reviewed regions, 884 unit pieces, reading copy matched. Incoming questions in commentary/uncertainties.md, no ready IDs.

### Round 1 redirect handoff

ROM classification remains 100.00% (131088 / 131088 bytes classified, 0 bytes unknown). Unchanged pass-001 and commentary 2b949aea. [Combined proposals](leads.json) R1-object-images and R1-scenario-records refine regions 496 and 508 with zero unknown gain. No changes accepted in redirect. [Evidence](redirect/r1-index/results.md) includes record alignment, class and height bounds, interrupt and dispatch review, and differentiated artificial practice shots. [Progression checklist](scenarios.json) updated. Next disassembly independently validates these refinements. Carry sight hit-list sharing and bow rack terminology into commentary. No toolkit issues found.

## Round 2 · disassembly in progress

Input pass-001, R1-object-images and R1-scenario-records. Reuse broad routes and redirect experiments.

### Pass-002 verified structural handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural classification complete. [Internal state](state.json) has 586 contiguous regions with evidence, 93 labels, 28696 code and 102392 non-code bytes including header. All changes are Static at confidence 0.98. No changed code boundaries or execution claims in the map. Observed column counts only the original map provenance.

| Bank | Code | Data | Classified | Unknown | Observed code bytes |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 | 0 |
| 0 | 225 | 7967 | 8192 | 0 | 215 |
| 1 | 0 | 8192 | 8192 | 0 | 0 |
| 2 | 274 | 7918 | 8192 | 0 | 67 |
| 3 | 0 | 8192 | 8192 | 0 | 0 |
| 4 | 7484 | 708 | 8192 | 0 | 2462 |
| 5 | 1492 | 6700 | 8192 | 0 | 69 |
| 6 | 1100 | 7092 | 8192 | 0 | 633 |
| 7 | 0 | 8192 | 8192 | 0 | 0 |
| 8 | 1483 | 6709 | 8192 | 0 | 254 |
| 9 | 0 | 8192 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 8192 | 0 | 0 |
| 12 | 1066 | 7126 | 8192 | 0 | 209 |
| 13 | 1987 | 6205 | 8192 | 0 | 403 |
| 14 | 6183 | 2009 | 8192 | 0 | 2879 |
| 15 | 7402 | 790 | 8192 | 0 | 3966 |

[Both leads](leads.json) verified against pass-001. [Independent checks](refine2.py) walked payloads forward using the consumer strides before comparing directory pointers. [Redirect checks](redirect/r1-index/check.py) also passed. No retry warranted without conflicting bounds or consumer evidence.

* R1-object-images at file [50288,58307) under [6,7,14,15]. State 2 selects $846F separately. The other list classes index seven remaps using $845F,X and four words at $8467. From the shot onward, advancing 11 header bytes, three width-sized strips and two 16-byte breakpoint areas finds all 37 starts. Fields at 0,2,4 and 7,9 resolve within each record. Each following 16-word index contains nine distinct starts then seven mirrored entries as expected from the $1E mask. The last ends at $A3B3 against FF. Split 7876 Image and 143 Data bytes. Also labeled region 494 from the bounded shot height path, with $812E,Y biased by one for heights 1..12.
* R1-scenario-records at file [104544,105191) under [12,13,14,15]. StartConvoy and ExpandScenarioOffsets consume a 16-byte prefix. PopulateContacts advances by four until state zero. Eight record counts 4,2,5,5,5,5,5,7 end exactly at $9980. Seven INX at fixed $CDB0 support the last pointer statically. Ordinary selection of the eighth remains unconfirmed. Five patrol types plus random 0..7 minus one span all thirteen encounter pointers. Thirteen unprefixed lists end against $9AD7. MixRandom preserves Y, so the $38 mask selects eight strides with seven seed fields each and a trailing zero. $99E4,X actually starts at $99E8 for classes 1..7. Keep ContactConditions-4 as the operand in commentary. Seven Data regions. Also labeled region 509 for the two 16-byte and one eight-byte clock inputs selected by tick masks.

[Scenarios](scenarios.json) and [redirect evidence](redirect/r1-index/results.md) reused without replay. Practice, convoy, patrol, mission summary, Hall and title return cover the known progression. No separate boss or credits identified. Further collisions and pursuit variants offer no specific structural test here. Original map marks 5218 starts and 11157 bytes observed. Union with the three artificial practice traces adds 151 distinct starts and 283 bytes to that evidence for 5369 starts and 11440 bytes total. Natural subset remains 4512 starts and 9608 bytes. No new RAM or register edits. No claim of exhaustive play.

map.validate passed. [Export](../maps/current.json), [checkpoint](../maps/pass-002.json) and state match SHA-256 3df91f20de72ac3c065224e0b0cd7441e459ef8b6fe8076cb270744540d7f88c. [Generated source](../generated/pass-002/game.asm) [verified byte-identical](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Next phase needs full current-source commentary review including updated labels, sight hit-list sharing and the first bow rack. Prior commentary intact. Editorial completion remains pending.

## Round 2 · commentary in progress

Input verified pass-002 after both R1 leads. Classification percentage reported. Preserve round 1, carry reviews and update affected dependencies.

### Round 2 commentary handoff

Pass-002 [review](../commentary/progress.md) complete across 586 entries and 898 unit pieces. Preserved [round one](round-1/commentary/), updated both R1 leads and dependencies, including sight rectangles and bow/aft messages. [Fresh verification](../commentary/verification.json) byte-identical, source 639d7fec, [reading copy](../commentary/reading-after.asm) refreshed. [Remaining meanings](../commentary/uncertainties.md) include the eighth scenario's natural selection and exact class identities. No deferred ranges or new structural question. Final acceptance pending. No toolkit issues found in [report](toolkit-issues.md).

## Round 2 · redirect in progress

Input pass-002, updated commentary with 586 reviewed regions. R1 leads verified.

### Round 2 redirect handoff

Pass-002 3df91f20, commentary 639d7fec. [Attempt](redirect/r2-consumers/results.md) verified empty complement across 131088 bytes and unchanged code. Combined changed class evidence with caption consumers, followed panel uploads and independently checked whole-pool source coverage, transposed chart slices and marker groups. [Three ready leads](leads.json) R2-shared-patterns, R2-chart-patterns and R2-sight-patterns propose 21344 Image bytes inside existing Data, zero new classification, zero accepted changes. No new play or patches. Reused [progression](scenarios.json), no missing distinct terminal milestone. Carry displayed class names, marker aliases and exact transfer boundaries into commentary after independent disassembly review. No toolkit issue.

## Round 3 · disassembly in progress

Input pass-002 and three R2 consumer leads. Reuse prior verified routes.

### Pass-003 verified structural handoff

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Structural classification complete. [State](state.json) contains 595 contiguous regions, all with evidence, 103 labeled. All edits Static, confidence 0.98. Refined 21344 Data bytes to Image with zero change to classified or execution totals. Data column includes all non-code including Image and header.

| Bank | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 225 | 7967 | 8192 | 0 |
| 1 | 0 | 8192 | 8192 | 0 |
| 2 | 274 | 7918 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 7484 | 708 | 8192 | 0 |
| 5 | 1492 | 6700 | 8192 | 0 |
| 6 | 1100 | 7092 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 1483 | 6709 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 0 | 8192 | 8192 | 0 |
| 12 | 1066 | 7126 | 8192 | 0 |
| 13 | 1987 | 6205 | 8192 | 0 |
| 14 | 6183 | 2009 | 8192 | 0 |
| 15 | 7402 | 790 | 8192 | 0 |
| Total | 28696 | 102392 | 131088 | 0 |

Verified [three R2 leads](leads.json) from pass-002. [Redirect checks](redirect/r2-consumers/check.py) passed. [Independent checks](refine3.py) reproduce from root without --apply. Reviewed [consumer source](../commentary/reading-after.asm) and physical ROM. No retry warranted without contradictory access or boundary evidence.

* R2-shared-patterns [267,16234) in [0,1,14,15]. PrepareSightOverlay selects 0 for uploads. The 13 words at $80E1 delimit 127 bytes of lists with a PPU address, source/count triples and null word. Reconstructed both plane reads per tile, skipping blank planes and repeating the same eight bytes in mode 3. Destinations fit pattern memory. Reads cover [394,16234) exactly, with sharing allowed. 15840 Image bytes.
* R2-chart-patterns [43866,49168) in [4,5,14,15]. ComposeContactReadout clamps at $B5. CopyChartRows advances 40 for each of 24 rows. Paired address arrays reproduce those starts. Keep $AFF0..$AFFF as uniform generic Data with no asserted use. Checked raw sequences of eight indexed loads, PPU stores and FF plane for both base loops and one detail loop. StreamChartBuffer sets slices 0..179 and 180..255 for both sets, selected by range. Complete 4096 Image bytes from $B000.
* R2-sight-patterns [106353,108230) in [12,13,14,15]. Selector 6 restored before WriteStationDetails. Three triples and zero yield 88 distinct tiles, 1408 Image bytes ending at $A4EB. Parsed each of 33 distinct fixed directory targets independently. Two anchors and four-byte sprite tuples end with zero exactly before the next target or $A6B6. Every tuple tile belongs to these uploads. Also labeled fixed $DA8E and $DAFF for AnimationGroups and ContactFrames, 32 and 16 words under the two marker masks. No assumption every frame was seen.

Reused [scenarios](scenarios.json) and pass-002 trace union. Practice, convoy, patrol, summary, Hall and title return already covered. No separate boss or credits identified. Additional pursuit and rack variants offer no new boundary test. No replay, new patches or new execution claims. Map provenance covers 5218 observed starts and 11157 bytes. Including prior artificial practice traces gives 5369 starts and 11440 bytes, with natural subset 4512 starts and 9608 bytes.

map.validate passed. [Export](../maps/current.json), state and [checkpoint](../maps/pass-003.json) share SHA-256 543db76827a71449f514ad8a6291b09c78ff2ff8a026c3db52f1c3c2202c8908. [Generated assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found. Prior commentary preserved. Current-source review pending including the separate FF run, transfers, marker aliases and displayed class captions in [redirect findings](redirect/r2-consumers/results.md). Natural eighth scenario selection still unresolved.

## Round 3 · commentary in progress

Input verified pass-003 after all R2 leads. Percentage reported. Preserve round 2 and update affected dependencies.

### Round 3 commentary handoff

Pass-003 [review](../commentary/progress.md) complete for 595 entries and 900 unit pieces. Preserved [round two](round-2/commentary/), updated patterns, marker aliases, frame directories and class captions. [Verification](../commentary/verification.json) byte-identical, source 8c943678. [Reading copy](../commentary/reading-after.asm) refreshed. [Uncertainties](../commentary/uncertainties.md) include the eighth scenario's natural selection and the chart gap's use. No deferred ranges or new structural question. Final acceptance pending. No toolkit issues found in [report](toolkit-issues.md).

## Round 3 · redirect in progress

Input pass-003, 595 reviewed regions, all R2 leads verified.

### Round 3 redirect handoff

[Pass-003](../maps/pass-003.json), source 8c9436785845. [Static checks and review](redirect/r3-directory/results.md) confirm zero unknown bytes in 595 regions. All five [leads](leads.json) verified. Zero added, updated or ready this redirect. No new classification or execution. Editorial suggestion to show ten four-word score rows at $86BB and identify shared passages from $870B. No exclusive per-voice bounds or natural selection beyond the title score inferred. [Scenarios](scenarios.json) cover identified progression through Hall and return. No new unresolved structural conflict. Final editorial review and verification pending. No toolkit issues found in [report](toolkit-issues.md).

## Round 3 · final editorial acceptance in progress

Input pass-003 and source 8c9436785845, no ready leads. Carry music directory findings into source and audit.

### Round 3 final editorial handoff

Pass-003 [editorial findings](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) complete. 595 reviewed entries and 903 unit pieces, no deferred work. Source 2b0d73f2188b, byte-identical rebuild and [fresh reading copy](../commentary/reading-after.asm). Score header order does not establish ownership of shared passages. No map changes or new execution claims. No toolkit issues found in [report](toolkit-issues.md).

## Terminal handoff · round 3

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

[Final handoff](final-handoff.md) on pass-003. Whole-ROM structural coverage, current-source readability, editorial audit, both map validations and byte-identical verification passed separately. Five leads verified and none ready. No toolkit issues found. Document selection in archive-options.json keeps all redirect plans, results and prior commentary handoffs. Only superseded copies of worker instructions are omitted from additional Markdown. No archive or publication performed.
