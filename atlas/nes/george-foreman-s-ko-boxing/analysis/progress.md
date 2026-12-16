# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly — active
Baseline `maps/baseline.json` / `generated/baseline` verified byte-identical, report `analysis/baseline-verification.json`. Physical size 393232; MMC3, PRG 131072, CHR 262144. No classification committed yet. Runtime initial banks [0,1,14,15], reset PC $E336. Frontier: vector-root discovery and traced startup/game identification. No prior leads; broad gameplay not yet completed. Initial server experiment interrupted before startup output; restart bounded runtime.
Game identified by `analysis/round1/title2.png`: George Foreman's KO Boxing. Manual and gameplay notes in analysis/gameplay.md. Startup 20 frames: 799 unique executed addresses, 839 contextual roots; no aggregate drops, detail capped 1000 (177356 dropped details). Discovery saved `startup-discovery.json` (518 candidates) and independent vector static (45); not yet committed pending context/inline review. Header and CHR storage known from validated cartridge. Menu scripts accidentally used shared API button/pressed fields (NES requires buttons array): recorded sequence is attract-only, not actual Start input. Corrected inputs next. No exhaustion claimed.
Live boxing reached: `analysis/round1/boxing.png`, snapshot boxing.snapshot.json; mechanics input slices A, Up+B, Down, Left, Right, Select each 4 frames (24 frames total) with releases. 1400 unique executed physical instruction addresses, 1993 contextual roots; no aggregate drops (`mechanics-summary.json`), all contextual roots retained in mechanics-contexts.json. Source investigation (linear bank14/15 is inspection only, not classification) finds $0362 bout progression index; $F238/$F243 derive flags/opponent $034C from $F24F 12-byte selector sequence. Main loop $ED9A initializes bout; wins increment index and show belts at 4/8, ending at >=12. Broad artificial transitions planned from clean boxing snapshot, with exact edits recorded separately. Source decode evidence in linear-bank15.txt $ED9A–$EE79. These contracts are structurally supported; artificial transitions not yet attempted.
Disk check: ~22 GiB available, round1 artifacts ~124 MiB, scratch 12 KiB; no deletions performed.

Intermediate checkpoint `pass-001-data` validated and rebuilt byte-identically. 7083 code bytes plus header/vectors, CHR and bounded repeated noninstruction pattern slices now committed. `pattern-inspection.json` records exact extents and shows why tails beyond a pattern stop remain unknown; no full-bank guess. Artificial stages 4/8/11 initialized distinct opponents via source-backed main loop, then reached live fights. Final stage Larry Scott confirmed in frame. Win-branch shortcut (RAM $0362=11/$034B=0, PC $EE44, stack $FF) advanced into actual ending/credits: `ending-2.ppm` shows Game Design & System credits. Further short trace and classification merge running; exact completion counts pending final save.

Recent accepted batches: late/ending traces +158 code bytes; JSR entry closure +179 code bytes across three waves (207,30,12 new call-context roots; gains151,28,0), preserving call-bank context without presuming returns. ASCII prose/names and bounded bout/profile-pointer tables added. Password comparison's apparent45-byte table narrowed to36 bytes: last9 overlap actual fetched code at8CD8; 12-bout domain independently supports first12 triples. Two-player option/profile and password editor were reached with natural input; invalid-password screen confirmed (`two-player-menu.png`, `password-menu.png`, `password-result.png`). Knockdown probes yielded count screens for both boxers. Belt attempt corrupted graphics: recorded attempted, not visited, with unresolved clean-postbout/NMI prerequisite. New transition/mode trace merge +775 code bytes; no conflicting candidates. Profiles now independently bounded as13 records: pointer table targets in bank1/A000, twelve-byte headers, two counted zero-terminated names, description to zero; all name lengths and adjacent independently pointed endpoints agree (`profile-records.json`). These fill prior unknown record headers/short names without replacing existing sound Text classifications.
Active frontier: final explicit JSR closure from new mode/transition roots, finalize counts/scenarios/leads, then fresh verified checkpoint. Broad later fights and ending/credits already visited artificially; no natural full-run claim. No toolkit issues found so far. No cleanup/deletion performed.


## Round 1 disassembly — completed single pass, ROM incomplete
ROM classification: 79.14% (311215 / 393232 bytes classified; 82017 bytes unknown).

Unique structural kinds: Code8195, Data37998, Text2878, Image262144. Header16 classified Data. CHR banks0–31: each8192 Image, zero unknown; PRG details below. Unknown complement:104 ranges, exact offsets in round1/counts.json. All500 internal regions carry nonempty evidence; source editorial/readability review remains commentary's task. Raw export fallback does not count.

| PRG bank | Code | Data | Text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 1324 | 181 | 0 | 6687 |
| 1 | 0 | 156 | 2247 | 5789 |
| 2 | 0 | 0 | 0 | 8192 |
| 3 | 0 | 0 | 0 | 8192 |
| 4 | 0 | 0 | 0 | 8192 |
| 5 | 0 | 0 | 0 | 8192 |
| 6 | 0 | 225 | 0 | 7967 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 1307 | 0 | 6885 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 2945 | 0 | 5247 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 0 | 320 | 0 | 7872 |
| 14 | 2619 | 62 | 631 | 4880 |
| 15 | 4252 | 18 | 0 | 3922 |

Final state: analysis/state.json; export maps/current.json. Verified checkpoint pass-001-final2: maps/pass-001-final2.json, generated/pass-001-final2/game.asm, analysis/pass-001-final2-verification.json. map.validate succeeded; ca65/ld65 whole-file verification byte_identical=true; ROM SHA256 unchanged9c65a6720c887ebe094a1f5e25a2041800d7c36c95365fe63c3f18c27530a10b; map SHA25699f059a51d7659de9f85a717748645bffd7c41514da8511508647fde2dc21f82. Prior baseline/intermediate checkpoints retained.

Execution is separate: saved complete scenario root union 3146 physical instruction starts, natural subset 2381, artificial subset 2643 (sets overlap); startup799 starts separately, not added. Summaries inspected for drops: retained detail intentionally capped1000, aggregate_dropped=0 throughout. Timeout attempts do not imply completed frame budgets. Broad progression includes natural initial match/menus/password response; artificial middle/late/final fights, both knockdowns and ending/credits. Belt shortcut attempted with corrupt scene; not counted visited. Exact patches/inputs/budgets and durable snapshots are in scenarios.json and round1 scripts.

Easy gains ended after final explicit-callee closure returned zero additional bytes across all three waves. Classified tiny obvious bank8/10/12 data tails too (compact one-byte tile-like cells), rather than leaving format-mismatch residuals unknown. Other patterned frontiers need consumer/alternate-layout inspection, and remaining code continuations need mapper-return contract research; these are concrete redirect avenues, not terminal exhaustion. Leads L001/L002 verified; L003 blocked clean-belt prerequisite; L004/L005 ready for redirect. No further unchanged startup/manual-play repetition warranted.

No toolkit issues found; see analysis/toolkit-issues.md. No toolkit changes, archive execution, publishing, deletion or cleanup performed. Final disk check22GiB free, scratch12KiB, round1 evidence218MiB. Finite phase servers terminated; abandoned host helper explicitly stopped (exit143), no competing phase writer remains. Resume from map.load analysis/state.json; new emulator.start then import selected durable snapshot and reassert buttons, enable traces explicitly.


## Round 1 commentary — active
Input pass-001-final2; frozen map SHA256 99f059a51d7659de9f85a717748645bffd7c41514da8511508647fde2dc21f82. Preparing commentary workspace (not previously present). Full 500-region current-source readability pending; no review credit claimed yet. Frontier: preparation then bank0, bank1/data, remaining PRG data and fixed banks14/15; preserve unknown104-range complement and L003–L005 for redirect. Final editorial audit reserved for coordinator.

Commentary review frontier update: inspected entire6340-line generated source, all classified code in physical banks0/14/15, all data/text/image source declarations. Handwritten connected-unit interpretation ledger saved in analysis/commentary-round1/annotate.py (bank0 C000–C6BE; bank14 8000–9FFE; bank15 E000–FF46, only already classified subranges). Source edits are not applied yet; pending apply symbols/comments/data notes, review consistency, verify/read. Full source readability still active, no handoff.

Commentary edits applied: commentary/source/game.asm and symbols.inc now carry168 connected-unit explanations,3859 classified instruction starts covered by those units,280 established branch roles renamed, consistent RAM/hardware/ROM-table aliases and every raw-byte boundary explained. First coherent-batch verification passed byte-identical (before the final refinement). Refinement added22 alternate-entry explanations that start inside source regions; metadata and final consistency checks pending. Profile raw-header check corrected length interpretation: bytes10/11 exclude the terminating zero, while stored Text slices include it. Remaining frontier: correct that prose, review residual symbol aliases/metadata, fresh verify and reading copy. No source ranges remain uninspected.


## Round 1 commentary — completed current-source readability
All500 classified regions (311215 bytes,79.14%) plus104 explained unknown ranges (82017 bytes) covered. No commentary range frontier remains.168 distinct connected code units cover8195 bytes/3859 emitted instructions;280 established branch roles renamed and882 referenced symbols consistently name hardware, RAM/fields, scratch and tables. Full604-entry review scaffold preserved/reviewed; final editorial_audit remains pending for coordinator. Fresh verification byte_identical=true, source game.asm06ef7d11817fffb5b5a3f01fe5b85c44499bb71de52a804f87b2d57bc7b21b43; symbols.inc1dd4690f3d46a2a909440e761eae87b9c604c3712a329340a1c25a32992719bd. Reading copy refreshed commentary/reading-after.asm, hash a36ac3a7b2c7d4efedb794df2a1ac00a6549ec87d60b01ab585336ebbeeeafa2. Input/map/state unchanged.
Handoff: round1-commentary-handoff.md; review/units/checks and commentary/uncertainties.md preserve local source/evidence. L003 clean-belt setup, L004 data/interpreter consumers and L005 mapper-return contracts remain redirect questions; no new structural conclusions or changed lead status. Mechanical explanations cover partial semantic uncertainty. No toolkit issues found. No toolkit changes/archive/publish/deletion/cleanup, no server started. Disk22GiB free. Full ROM classification and final editorial acceptance remain incomplete.


Coordinator gate correction: review source locations now use game.asm:line relative to commentary/source, as required by the toolkit review/archive resolver. Corrected review.json, units-current.json and the retained metadata recipe. All1308 source references across entries/units and the distinct-unit ledger were checked against actual files and line bounds. Source bytes/hashes unchanged; fresh verification passed byte_identical=true and reading-after.asm was refreshed. Editorial audit remains pending; no toolkit changes or final audit.

## Round1 redirect active — round1-20261213
Input pass-001-final2, map/state SHA25699f059a51d7659de9f85a717748645bffd7c41514da8511508647fde2dc21f82,311215/393232 classified,82017 unknown in104 ranges. No map/source edits. Attempt/frontier: analysis/redirect/round1-20261213/frontier.md.
L004: recovered actual8-byte fight metasprite and5-byte ring-grid consumers. Fourteen parallel frame-pointer/bank-list/animation-table triples yield independent2:1 extent agreement (6..64frames); bank-aware decoding of all records currently proposes28278 previously unknown bytes in9 ranges (frame-records.json/frame-new-ranges.json), pending boundary/conflicting-code audit and independent disassembly review. Continuing supported handler tables and their control/stream contracts. L005 helper contracts inspected; one new fixed-bank continuation identified, bank13 C000 downstream context now explicitly recoverable from preceding LDA#0D/FE89. L003 changed method: EDD9 cleanup route establishes91B2 NMI/IRQ reset before92C0; first fully traced60-frame test timed out, no completion claimed. Revised capture uses2tracedframes followed by bounded untraced frame batches; pending. No unchanged EE44 injection. Disk22GiB free, scratch12KiB. Research remains active; no terminal claim.

Round1 redirect progress update: L004 corrected set roles against both consumers and actual data, not a relaxed threshold. Preliminary28278/9range result superseded by28324/7range result with zero bank crossings/overlaps (tables-v2.py). L003 clean EDD9 cleanup succeeded through Foreman presentation, PASSWORD award and next opponent profile; exact patch/input recipe and captures in redirect/round1-20261213/belt-v2.py and belt-clean-results.json. L005 balanced return graph supplies24 continuation roots from96 proved routines; CHR-only helper extension under review. Phase still active; current map/state/source unchanged.

Round1 redirect further findings: L004 recovered all14 fight animation tables/streams and5 menu sets with independent following palette bounds;313? no count claim beyond saved records. Valid actor scripts0..12 contribute3234 unique records/10930 new bytes with no overlap/errors; sentinel set13 rejected locally without propagating rejection. L005 resolves bank13:C000 PPU helper routines, physical1BF7B..1BFD5, direct bank contract plus balanced returns; graphics data ends exactly at that code boundary. Revised return proof131 routines/27 roots. Independent bank0 audio-tail/table avenue now being inspected from actual consumers. All proposals remain unapplied; checkpoint unchanged.

Round1 redirect continuation: exact bit decoder validates18 descriptor screens plus2 direct header-count screens, each1024output bytes and matching independent asset endpoints. DMC descriptor establishes1521bytes bank1 sample backing; following3996bytes deliberately excluded pending role/boundary inference. New presentation interpreter graph gives73scriptrecords/54messages; queue/address tables and handler stack contracts inspected. Temporary combined proposal70793newData+2975newCode, zero proposal/map conflicts; current classification remains311215bytes. Audio C6BE subtraction branch and bank0 encoded-data tail documented. Handler proof extension and audio-return graph in progress. Correct earlier transient note “313?”: no such count asserted; exact3234unique actor-script records is saved.

Round1 redirect latest:71496newData+4923newCode provisional manifest, zero conflicts,5598proposed residual. Rooted control closure5288instructions; localized FA92 stack-unwind behavior documented separately from balanced returns. Audio27routine proof succeeded. The3996-byte bank1 residual now has independent software4-bit PCM proof from actual EB56 descriptors/EB62 loop:443nine-byte blocks plusone matching9-byte tail;256-byte level lookup independently bounded by nibble domain/nextinitializer. software-pcm.json records exact ranges and distinction from DMC. Final bounded dispatch/table/helper audit under way before coherent handoff; no classification changes.

## Round1 redirect complete — full-complement supported proposal, not applied
Attempt: analysis/redirect/round1-20261213/. Compact handoff: analysis/redirect/round1-20261213/handoff.md. Proposed unique82017bytes =76848StaticData in43ranges +5169StaticCode at2345instruction starts. Zero proposal/map, code/data or instruction-overlap conflicts; exact104-range unknown complement fully covered, proposed residual0. Independent configured-binary re-decode of2345starts passed with zero final length/offset mismatches. Initial validation identified one grouped9-byte routine packaging item, now split into its four starts; evidence/count corrected before handoff.

This leaves accepted classification unchanged311215/393232 (79.14%),82017unknown. Map/state SHA256still99f059a51d7659de9f85a717748645bffd7c41514da8511508647fde2dc21f82; ROM/source hashes unchanged. No annotation/save/export/checkpoint/commentary or final audit performed. Structural proposals require independent disassembly review; if accepted they permit100% structural coverage but do not themselves establish ROM/fidelity/editorial completion.

Investigations followed coherent actor/script/animation/presentation graphs, mapper/stack contracts, bank13PPU helpers, IRQ/NMI/mode continuations, exact compressed-screen decoding and distinct DMC/software4-bitPCM consumers. Corrected role/parser and localized FA92 unwind/overread interpretations retained. L003 artificial clean postbout/PASSWORD route succeeded; L004/L005ready and newL006/L007ready. Compact handoff lists primary artifacts and conservative review tests, particularly generic bank0 data, orphan records, standalone routines and repeated0A64 pairs. No promising actionable structural continuation intentionally deferred; semantics/original generator/natural full victory remain separate uncertainties. No terminal exhaustion claim.

No toolkit issues found, no blockers or toolkit changes. No phase server remains. Disk22GiB free; attempt43MiB/scratch12KiB. No deletion, publishing or archive execution. Exact next action: independent review/apply supported subclaims, map validation/new verified checkpoint, full refreshed current-source commentary, then coordinator final gates or localized redirect if review finds a concrete gap.

## Round 2 disassembly — active independent review
Input pass-001-final2, classification311215/393232,82017unknown; state/map unchanged. Reviewing redirect proposal against primary consumer/mapper/stack evidence before supported API annotations. Frontier: exact data/table extents, standalone helpers and four repeated boundary bytes; then full bank-aware manifest decode/conflict check and checkpoint. Commentary source frozen/preserved for next phase. No phase server started yet, no classification applied.


## Round 2 disassembly — completed single pass, all bytes structurally classified
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown).

Independent review accepted76848StaticData+5169StaticCode. Evidence: round2/structural-review.md, independent-decode.json, audit.json, annotation-results.json. All2345new instruction starts exactly redecoded with effective physical-bank arithmetic; no overlapping claims/conflicts. Manual consumer/stack/mapper review is separate from this consistency check. No new Observed annotations or natural reachability claims. Tiny0A64 pairs and softwarePCM extra9bytes remain generic Data; FA92 unwind is not called balanced. Existing classifications, historical evidence and commentary source preserved.

| PRG bank | Code | Data | Text | Unknown |
|---:|---:|---:|---:|---:|
| 0 | 1450 | 6742 | 0 | 0 |
| 1 | 0 | 5945 | 2247 | 0 |
| 2 | 0 | 8192 | 0 | 0 |
| 3 | 0 | 8192 | 0 | 0 |
| 4 | 0 | 8192 | 0 | 0 |
| 5 | 0 | 8192 | 0 | 0 |
| 6 | 0 | 8192 | 0 | 0 |
| 7 | 0 | 8192 | 0 | 0 |
| 8 | 0 | 8192 | 0 | 0 |
| 9 | 0 | 8192 | 0 | 0 |
| 10 | 0 | 8192 | 0 | 0 |
| 11 | 0 | 8192 | 0 | 0 |
| 12 | 0 | 8192 | 0 | 0 |
| 13 | 90 | 8102 | 0 | 0 |
| 14 | 5133 | 2428 | 631 | 0 |
| 15 | 6691 | 1501 | 0 | 0 |

Header16 Data; CHR0–31 each8192Image/0unknown. Unique kinds{'Code': 13364, 'Data': 114846, 'Image': 262144, 'Text': 2878}, all677regions have evidence. Exact unknown complement is empty in round2/counts.json. No raw fallback counted.

Saved analysis/state.json and exported maps/current.json; both SHA2566f0b831bc06db80a771afbc59c3e31a670c32b0e62357e882bad33db1ce52304. New verified checkpoint pass-002-structural: maps/pass-002-structural.json, generated/pass-002-structural, analysis/pass-002-structural-verification.json; ok=true/byte_identical=true. Input SHA256 unchanged9c65a6720c887ebe094a1f5e25a2041800d7c36c95365fe63c3f18c27530a10b. Baseline/checkpoints preserved. Execution coverage unchanged from prior rounds and remains separate.

L004–L007 verified structurally; L003 clean EDD9/PASSWORD award route already verified and reused without repeating unchanged gameplay. Broad natural menus/fight mechanics and artificial mid/late/final bouts/ending are in scenarios.json; ordinary full championship victory is unclaimed. No residual code/data frontier remains. Next phase is full current-source commentary for the new checkpoint, then coordinator final editorial/map/fidelity gates. Whole-ROM completion is not declared here.

No toolkit issues found; analysis/toolkit-issues.md. No toolkit edits, archive execution, publishing, deletion or cleanup. All outputs local; phase servers stopped.

## Round 2 commentary — active
Input pass-002-structural; all393232bytes classified. Entire prior commentary preserved by move to analysis/round-2/commentary-prior-20261213. Fresh baseline pending; carry forward valid explanations by physical instruction/data ranges, inspect all newly classified connected handlers/audio/mapper/data and revise obsolete unknown-boundary prose. Frontier: prepare, range-aware carry, new-unit review, verification/reading. Final editorial audit pending. No cleanup/deletion.

Round2 commentary source applied after full new-code read:266 connected entry explanations,6204 instruction starts (3859 carried by exact physical start;2345 new), no uncovered instructions. Existing names/prose reused with obsolete unknown-gap statements revised; all new PCM/interpreter/mapper/menu/progression/attack paths explained. First coherent verification passed byte_identical=true, source hash11680fe3c7d452341570686411b88e0b902514bc709e87b3e112d38b983e6651. Active frontier: review raw-data prose/remaining numeric aliases and semantic consistency, refresh review metadata/uncertainties, then fresh verify/read and handoff. Final editorial audit pending. No structural/map changes.

## Round 2 commentary — completed current-source readability
All677 current classified regions/393232bytes covered;266 connected code units cover13364code bytes/6204starts.500 prior classified-region reviews retained by exact physical ranges;3859prior edits carried by instruction start,2345new starts reviewed. Prior commentary preserved intact at analysis/round-2/commentary-prior-20261213. All1708 source refs checked (game.asm:line relative to source), no unread code/data frontier. Fresh verify ok=true/byte_identical=true; reading refreshed. Handoff round2-commentary-handoff.md and final hashes/checks commentary-round2/. Source game.asm SHA2567dab2398ba9f355da291f333af185365b80c1593a9ea26d6536048e688d1adc2. Map/state unchanged6f0b831bc06db80a771afbc59c3e31a670c32b0e62357e882bad33db1ce52304. Uncertainties semantic/natural selection, not unknown bytes. Final editorial audit/whole-ROM acceptance pending coordinator. No toolkit issues found; no toolkit/structural edits, server, archive, publish, cleanup or deletion.


## Round2 redirect — closing review complete
Input pass-002-structural; unchanged map/state SHA2566f0b831bc06db80a771afbc59c3e31a670c32b0e62357e882bad33db1ce52304. Read-only exact union confirms393232classified/0unknown,677evidence-bearing regions/no overlaps. Reviewed current uncertainty/lead outcomes and decisive PCM, stack-unwind, code-as-data/password overlap evidence against independent structural review. No new structural discrepancy or ready lead; no added/updated IDs, proposed/applied0bytes. No new pass needed on unchanged evidence. Handoff round2-redirect-handoff.md; unique attempt redirect/round2-20261213-close/ contains checks/frontier. Current-source readability and prior byte-identical verification remain separate from pending coordinator final editorial/map/fidelity gates. No toolkit issues found; no toolkit/map/source edits, server, archive, publishing, cleanup/deletion. Disk22GiB free/scratch12KiB.

## Terminal coordinator acceptance — whole-ROM complete
ROM classification: 100.00% (393232 / 393232 bytes classified; 0 bytes unknown). Round2 closing redirect confirmed no new structural lead. Coordinator final editorial review passed; supported commentary audit freshly verified byte identity, exact677region scaffold and765inventoryunitinstances (266distinctcodeunits), refreshing reading-after.asm. Store/map validation and independent whole-file coverage/identity passed; see current-audit.json and final-acceptance/acceptance.md. All phase workers stopped. Final checkpoint pass-002-structural, map/state6f0b831bc06db80a771afbc59c3e31a670c32b0e62357e882bad33db1ce52304; input unchanged. Final handoff final-handoff.md. archive-options.json accounts for additional final Markdown and duplicated historical instruction omissions; no archive execution/publishing/cleanup/deletion/toolkit edits. No toolkit issues found. Natural full championship and full hardware compatibility unclaimed.
