# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

## Round 1 · pass-001

No incoming IDs in [leads](leads.json). Structural result and verification in the shared table below. [Gameplay](gameplay.md), [scenario ledger](scenarios.json), [trace aggregates](../traces/) and [frames](captures-001/) preserve evidence. All physical addresses include the header, uppercase CPU addresses below use a dollar sign. Bank numbers in discussion of switchable windows are 16 KiB selectors b with context [2b, 2b+1, 14, 15]. Fixed code uses [null, null, 14, 15] where the lower pair need not be known to identify physical storage.

### Code reasoning

* Immutable vector words at file 2000A decode to $ED89, $C020, $EDAF. Reset jumps to $C034 for SEI, stack setup and PPU synchronization, then chooses selector 6 at $C016. Interrupt prologues save state and select 6 for indirect $0000/$0002 dispatch. $EDC0 restores registers and selector. Static analysis.discover_context from the three roots with initial [0,1,14,15], budget 5000 and use_observed false gave 38 candidates, 23 references, zero diagnostics. Reviewed local physical decoding and computed ordinary paths with [flow1.py](flow1.py) using [toolkit-decoded widths](ops1.py) and each accepted trace opcode as an additional root. The repertoire is official 6502. No conflicting widths, BRK or unofficial paths, ROM stores outside the selector slots or unresolved physical execution identities in this set. One instruction spans the fixed bank boundary at file 1E00F.
* For fixed-to-switch calls checked the preceding immediate selector and matching $C010+b stores, including selector 0 uploads, 1 title, 2 station work, 3 objects and 4 music. Calls without adjacent stores use the selector 6 support-routine contract (menu init after $C023, station paths restoring 6 after temporary loads, interrupt dispatch always selects 6). This is scoped to the inspected image. Generic bank propagation across calls would be unsafe. Entries $8000/$8003 of selector 1 implement actual PPU and sprite transfers. The $C088 and selector 3 $8003 self jumps are static idle stubs. Both align in matching three-byte JMP slots between an unconditional jump and an established instruction start, with absolute target equal to the exact slot, no operand or data reference conflict. The latter is skipped precisely by its preceding $8000 jump. Distinct self-target encodings in two banks support intentional code over random three-byte literals. No observed entry implied.
* analysis.pointers checked seven $C0BC words under selector 6. $4D doubled indexes those words. Adjacent $C0E6 lookup uses a nonzero request and therefore starts with bytes at $C0E8. Targets form handlers that set up screen resources, write paired RAM interrupt addresses (LDY/LDX or LDA and stores) and rejoin station loops. $D3D0 indexes $D3E0 into $C2A8, installing $F351 and initializing title music. $F087 row triples transfer through $3B to scenario handlers including increment chains converging on common scenario initialization, then difficulty and $D185. $DE74 calls $E079, resolves rectangular hit grid, uses nonzero cell minus one to index paired addresses at $5F, then dispatches through $29. Map and sight tables at $C3B9/$C527 share handlers with tailored entries that change control bits, post messages and exit through $EDC0. $C7BE single tower word uses same protocol. $EB23 and selector 2 $80F2 support four parallel modes, with matching implementations. IRQ and NMI contracts independently support register preservation and epilogues. Structural claims do not require use of every index.
* Selector 2 split addresses $8221/$8229 parallel eight one-hot masks. Each packer uses neighboring pixels and jumps via $9E. Immediate pointer stores resolve the four continuations $81A8/$842A/$84FF/$8CB6 that consume A and advance output. $A54E is supported by adjacent parallel setters for consecutive channels, with matching reset writes and return. Selector 4 $806E and three alternate entries differ by four-byte channel stride, all handling queued channel state via $F4. $83F6 music command words lead to coherent stream and APU operations returning to interpreter. Unconditional branch barriers at file C13D (nonzero lookup), 94B7 (constant $9A), A434 (zero) prevent decoding following arrays. Indexed two-part decimal weights at 94B9 disambiguate apparent BPL. Pointers alone did not seed arbitrary disassembly.

### Data and limits

Compared all intervening gaps against references, nearby controls and [candidate scan](scan1.py). Official opcode islands in tile, music and text regions repeat as record fields, unlike coherent instructions. [Annotation recipe](annotate1.py) records bounded decisions and should only be run against the original empty state with round 1 traces. [State](state.json) contains the exact intervals. Examples include selector 0 PPU lists followed by tile payload, selector 1 $8112 upload overlapping the first $9102 OAM tile, $9202 second tile set, palette, attributes and name pages. Selector 3 contains packed object data. Selector 4 period pairs feed audio registers and $86BB track pointers precede note and duration streams. Long FF runs including selector 5 remain generic Data, with no use or padding claim. Selector 6 message pointers at $927C align to 65 strings with spacing and high-bit termination, scenario parameters include indexed eight-byte records at $9980. $BC80 source fields follow an FF run, with first three fields FF. $D817 copy overlaps the first 18 bytes of the copyright text. No claim of exact original internal boundaries for mixed resources. At file C13F the direct base lies one byte earlier ($812E,Y, Y nonzero), explaining the automatic direct-base search miss. $1E301 (file) combines uniform areas with sequential tile values. Generic decisions can be refined as evidence improves.

### Runtime and outcome

The first full 180-frame Instruction trace hit the 30-second limit and contributed no evidence. Bounded windows used zero detail capacity. Every raw Instruction event was intentionally discarded after aggregation. All 17 saved trace summaries show aggregate_dropped zero, each file contains summary, physical coverage and contextual roots. Some successive files are cumulative. Deduplicated ROM opcode starts only, no hit-count inference. Neutral tests initially used an unsupported singular button field, corrected to the buttons array. [Scenarios](scenarios.json) reflect actual holds and releases. War patrol used two cursor edits with saved clean g and intermediate war4 snapshots. No register or ROM edits. Natural evidence is the union excluding patrolMenu, patrol, port and hall. Mission summary, score list, return title confirmed. No terminal lead rejection or incoming lead work required. Residual uncertainty is natural selection of static routines and resource semantics, not unclassified physical intervals. Continue with independent commentary review.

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

### Redirect 001

[Plan and amended control prediction](redirect/r1-index/plan.md), [checks](redirect/r1-index/check.txt), [findings](redirect/r1-index/results.md). Internal complement empty. Ready R1-object-images and R1-scenario-records distinguish packed image groups and scenario record boundaries inside known Data. Practice weapon experiments and missed control are artificial and supplemental. No map edits.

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
