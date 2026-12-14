# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly pass-001 (incomplete)

ROM classification: 63.27% (331727 / 524304 bytes classified; 192577 bytes unknown).

Internal map has 52 annotated regions: 1243 Code bytes, 330484 Data/Image bytes, zero observed execution bytes. Classification and execution coverage are separate. Initial state.json was empty, not a classified baseline. Baseline and pass-001 both rebuilt byte-identically. Current checkpoint: [pass-001](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json), [state](state.json). All retained local.

Validated iNES header and final PRG vectors. Static roots: NMI $F60C, RESET $F500, IRQ $FE9C in physical 8 KiB bank 31, context [null,null,null,31]. Reviewed connected fixed-bank instruction graph, not merely legal decoding: initialization loops, PPU/controller accesses, balanced calls, branches, RTI and synthetic callback stack return. Reset writes $5113..$5117 from five-byte table $F592; last value $FF retains bank 31. Helper caller contracts limit X to 1..3. Cross-window $8000/$C000 and indirect callback bodies remain unresolved; returning callbacks must preserve final-bank context. No natural reachability claimed. Exact loop-bound tables and CHR pattern backing classified. Uniform PRG runs >=32 bytes were inspected against adjacent bytes and rooted graph; generic data only, no fill-purpose claim. See [graph](evidence/pass-001/fixed-graph.txt), [structured graph](evidence/pass-001/fixed-graph.json), [runs](evidence/pass-001/uniform-runs.json), [unknown complement](evidence/pass-001/unknown.json).

Runtime unavailable: emulator.start explicitly rejects mapper 5; emulator.capabilities consequently has no initialized emulator. No inputs, patches, snapshots, traces or gameplay milestones executed. This is not gameplay exhaustion. Broad progression including ending is unavailable through configured debugger. Static work continues downstream; no substitute binary/core, ROM modifications or toolkit edits. [Toolkit report](toolkit-issues.md): one missing feature (MMC5 execution), zero confirmed/suspected bugs; runtime blocker only.

Lead outcomes: initial leads list empty. D001 fixed-vector static graph verified; D002 CHR/header storage verified; D003 repeated PRG generic data verified; D004 runtime blocked. Concrete redirect questions: establish MMC5 PRG mode/reset context and bank table selection to resolve reset JMP $C000 and sound callback JSR $8000; inspect additional fixed-bank routines via supported caller/stack contracts; classify nonuniform PRG gaps using consumers, pointer layouts and repeated formats. These need targeted research rather than speculative roots. $F8FA byte zero is excluded from bank selection table because observed static loop reads only +1..+3. $FEB4 NOP remains unknown; restoration starts $FEB5 from pushed $FEB4 return address.

Verification: map.validate ok; generated ca65/ld65 source byte-identical, SHA-256 b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811. Annotation evidence populated for all 52 regions; full current-source commentary pending next phase. No whole-ROM completion claim. Disk at handoff: 24 GiB free; reusable scratch 20 KiB, no bulk disposable captures. No historical records deleted.

| Region | Code | Data/image | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 614 | 614 | 7578 |
| PRG 01 | 0 | 5244 | 5244 | 2948 |
| PRG 02 | 0 | 0 | 0 | 8192 |
| PRG 03 | 0 | 4052 | 4052 | 4140 |
| PRG 04 | 0 | 708 | 708 | 7484 |
| PRG 05 | 0 | 532 | 532 | 7660 |
| PRG 06 | 0 | 2804 | 2804 | 5388 |
| PRG 07 | 0 | 490 | 490 | 7702 |
| PRG 08 | 0 | 3838 | 3838 | 4354 |
| PRG 09 | 0 | 186 | 186 | 8006 |
| PRG 10 | 0 | 1130 | 1130 | 7062 |
| PRG 11 | 0 | 4802 | 4802 | 3390 |
| PRG 12 | 0 | 0 | 0 | 8192 |
| PRG 13 | 0 | 4304 | 4304 | 3888 |
| PRG 14 | 0 | 0 | 0 | 8192 |
| PRG 15 | 0 | 7992 | 7992 | 200 |
| PRG 16 | 0 | 0 | 0 | 8192 |
| PRG 17 | 0 | 6834 | 6834 | 1358 |
| PRG 18 | 0 | 556 | 556 | 7636 |
| PRG 19 | 0 | 2278 | 2278 | 5914 |
| PRG 20 | 0 | 3306 | 3306 | 4886 |
| PRG 21 | 0 | 2728 | 2728 | 5464 |
| PRG 22 | 0 | 3300 | 3300 | 4892 |
| PRG 23 | 0 | 4258 | 4258 | 3934 |
| PRG 24 | 0 | 1796 | 1796 | 6396 |
| PRG 25 | 0 | 1558 | 1558 | 6634 |
| PRG 26 | 0 | 2346 | 2346 | 5846 |
| PRG 27 | 0 | 56 | 56 | 8136 |
| PRG 28 | 0 | 0 | 0 | 8192 |
| PRG 29 | 0 | 1926 | 1926 | 6266 |
| PRG 30 | 0 | 0 | 0 | 8192 |
| PRG 31 | 1243 | 686 | 1929 | 6263 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

CHR boundary/tile spot-check: [local planar samples](evidence/pass-001/chr-samples.json), seven positions across section, exact 16384-tile extent; leading blank and punctuation-like 8x8 patterns support image role. No original art assets shared.

## Coordinator round 1 — commentary outcome

Current phase: commentary complete; next phase redirect. Checkpoint pass-001 map/state unchanged. All current classified source readability complete (1243 code + 330484 data/image bytes), 95/95 full-ROM inventory extents reviewed, 34 routine units. Unknown boundaries explained without new classification. Readability backlog: none; classification residual remains 192577 unknown bytes. [Commentary handoff](commentary-handoff-001.md), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json). Final editorial audit remains pending for final coordinator gate. Toolkit counts unchanged: 0 confirmed bugs, 0 suspected bugs, 1 missing feature; mapper 5 runtime unavailable. Disk 24 GiB free, scratch 28 KiB; no deletion.

## Round 1 — redirect-001 in progress

Current phase: redirect. Input pass-001 remains 331727/524304 classified, 192577 unknown; map/state/source untouched. Investigating MMC5 bank contracts, fixed-bank unknown continuations, callback and transfer producers, and nonuniform data independently. Research retained in analysis/redirect/redirect-001/. Runtime blocker unchanged; static alternatives active.

## Round 1 — redirect-001 complete, ready batch

Current phase: redirect complete; next phase independent disassembly. Accepted pass-001 remains 331727 / 524304 classified (63.27%), 192577 unknown, zero observed bytes. Map/state/source/ROM unchanged, with state hash matching commentary's frozen manifest. Research proposes 33396 novel bytes (6298 Code + 27098 Data) across 472 intervals; zero instruction overlap conflicts or conflicts with accepted Data. Proposed is not accepted.

Ready R001..R004: bank-aware reset/interpreter/compiler contracts, audio engine and 57 music + 64 instrument records, reviewed text fragments, and service/callback/transfer producers with explicit stack continuations. Native dispatch index 0 aliases JMP operands; narrowed Data prefix excludes those code bytes. Full natural selector domains remain unclaimed. Exact unknown ledger retains 192577 bytes across 822 bank/proposal/disposition segments. [Handoff](redirect-handoff-001.md), [contracts](redirect/redirect-001/contracts.md), [manifest](redirect/redirect-001/proposal-manifest.json), [ledger](redirect/redirect-001/unknown-ledger.json), [leads](leads.json).

Connected and independent avenues investigated; localized missing prerequisites recorded for remaining banked/RAM entry origins, callback argument domain, other bank entries and small boundary gaps. This is not terminal exhaustion. Runtime still unavailable for mapper 5; progression checklist remains unavailable, not exhausted. [Toolkit report](toolkit-issues.md): zero confirmed bugs, zero suspected bugs, one missing feature. Disk 24 GiB free; scratch 28 KiB, research about 7 MiB; no deletion or publication.

## Round 2 — disassembly pass-002 active

Independent saved-evidence review of R001–R004 underway; pass-001 remains the accepted checkpoint until validation. Mapper 5 runtime limitation unchanged; no unchanged replay.

## Round 2 — disassembly pass-002 (incomplete; accepted checkpoint pass-002-classified)

ROM classification: 69.64% (365123 / 524304 bytes classified; 159181 bytes unknown).

Accepted 33396 novel bytes: R001 4695, R002 22594, R003 4888, R004 1219; 6298 Code and 27098 Data. Internal totals: 7541 Code, 357582 Data/Image, 524 regions, zero observed bytes. All prior annotations preserved. [Independent audit](evidence/pass-002/independent-review.json), [fresh decoded boundaries](evidence/pass-002/decoded-boundaries.json), [annotation results](evidence/pass-002/annotation-results.json), [unknown complement](evidence/pass-002/unknown.json). No unsupported bytes widened into classifications.

Independently verified unchanged input identities, every novel interval and all 3179 machine instructions against physical ROM, exact end boundaries and effective context. Saved graphs collectively cover merged Code intervals; a representative per-interval graph filename is not exclusive evidence. Manually reviewed reset mode3/bank-register contract [31,31,30,31], audio [27,28,29,31], fixed-only services [null,null,null,31], DFAA two-inline-byte/frame ABI, split 256-entry VM dispatch, native pointer prefix excluding EA0C/EA0D operand aliases, and synthetic RTS/RTI continuations. NOPs F116/F93F/FA97/FEB4 remain unknown. Native and service pointer prefixes claim stored non-code words plus independently coherent routines, not full selector domains.

Recomputed 57 contiguous music block lengths and ordered channel offsets from immutable bytes. Music endpoint D07A independently matches instrument address arithmetic; all 64 stride32 records satisfy control/decay/loop/end constraints and end at accepted FF tail D87A. Reviewed 336 readable text fragments, checked exact printable+NUL bytes, retained graphics/wave accidents as rejected candidates and left outside controls unresolved. Footer remains bounded metadata. Exact wider original layouts and natural playback/selector use are not claimed. All added bytes are Static.

Lead outcomes R001–R004 verified; accepted in full. Remaining productive redirect questions: immutable origin of RAM6000 banked entry; supported native/VM entry and bank contracts for unconnected programs; callback argument producers beyond the resolved FE8F setter; discriminate residual audio boundary/inline/trap gaps. These require additional targeted source/consumer research, not another unchanged graph replay. Classification remains incomplete; broad gameplay including ending remains unavailable through configured mapper5 debugger, not exhausted. [Gameplay](gameplay.md) and [scenarios](scenarios.json) remain preserved with runtime limitation.

Verification: map.validate passed, state saved and current map exported. [Accepted map](../maps/pass-002-classified.json), [source](../generated/pass-002-classified/game.asm), [verification](pass-002-classified-verification.json) rebuild byte-identically to SHA-256 b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811. Initial region RPC omitted required id and was rejected before mutation; the shell then created pass-002 as an unchanged pass-001 duplicate. That checkpoint is preserved as attempt history and superseded by fresh pass-002-classified. No destructive cleanup or overwrite.

Frozen commentary unchanged (source SHA-256 818a8b353f2cd1949aae52cddb219471ad97d2603e6b3eb5285755fad7d58de7); it covers pass-001 only. Full current-source commentary is next. [Toolkit issues](toolkit-issues.md): zero confirmed bugs, zero suspected bugs, one known missing feature (MMC5 execution), no new findings or toolkit edits. ROM unchanged. Disk 24GiB free; reusable scratch 28KiB. No publication/deletion/archive.

| Region | Code | Data/image | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 0 | 857 | 857 | 7335 |
| PRG 01 | 0 | 5695 | 5695 | 2497 |
| PRG 02 | 0 | 0 | 0 | 8192 |
| PRG 03 | 0 | 4553 | 4553 | 3639 |
| PRG 04 | 0 | 1241 | 1241 | 6951 |
| PRG 05 | 0 | 946 | 946 | 7246 |
| PRG 06 | 0 | 3372 | 3372 | 4820 |
| PRG 07 | 0 | 1156 | 1156 | 7036 |
| PRG 08 | 0 | 3968 | 3968 | 4224 |
| PRG 09 | 0 | 270 | 270 | 7922 |
| PRG 10 | 0 | 1130 | 1130 | 7062 |
| PRG 11 | 0 | 4975 | 4975 | 3217 |
| PRG 12 | 0 | 0 | 0 | 8192 |
| PRG 13 | 0 | 4370 | 4370 | 3822 |
| PRG 14 | 0 | 391 | 391 | 7801 |
| PRG 15 | 0 | 8028 | 8028 | 164 |
| PRG 16 | 0 | 0 | 0 | 8192 |
| PRG 17 | 0 | 7115 | 7115 | 1077 |
| PRG 18 | 0 | 556 | 556 | 7636 |
| PRG 19 | 0 | 2510 | 2510 | 5682 |
| PRG 20 | 0 | 3306 | 3306 | 4886 |
| PRG 21 | 0 | 2728 | 2728 | 5464 |
| PRG 22 | 0 | 3300 | 3300 | 4892 |
| PRG 23 | 0 | 4258 | 4258 | 3934 |
| PRG 24 | 0 | 1796 | 1796 | 6396 |
| PRG 25 | 0 | 1558 | 1558 | 6634 |
| PRG 26 | 0 | 2346 | 2346 | 5846 |
| PRG 27 | 1304 | 6888 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 104 | 248 | 352 | 7840 |
| PRG 31 | 6133 | 1477 | 7610 | 582 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

## Round 2 commentary — active
Preserved entire previous commentary at analysis/round-2/commentary before fresh baseline. Current pass-002-classified differs; 866 full-ROM scaffold entries. Carry prior prose by exact physical instruction identities and dependency review, not stale assembly. Frontier: carry unchanged fixed-bank routines; review new VM, native helpers, audio, service producers, text/data and changed unknown boundaries. Phase remains commentary until all current-source readability, fresh verify and reading refresh.

Round2 commentary source-edit checkpoint: all code families now annotated/symbolized;833storage interval notes,57music/64instrument subdivisions. Three coherent verification batches pass byte-identically. Remaining: consistency review,866-entry metadata refresh,uncertainties,final verify/read. Continue same phase. See commentary/progress.md and analysis/commentary-002/.

## Round2 commentary complete
Current-source readability complete:866/866scaffold entries,379meaningful units;7541Code+357582Data/Image covered and159181Unknown explained. No readability backlog. Prior entirety preserved analysis/round-2/commentary; nine exact old code blocks/1243bytes retained with dependency corrections. Fresh verify byte-identical, source SHA bdf652b7fe336b237889e576a190fa22f769a50b3b913add5b956138b13e9fe0; reading refreshed. ROM/map/state unchanged. Final audit pending. Continue redirect using analysis/commentary-handoff-002.md, especially concrete temporary-bank-copy caller arguments and callback service domain. Toolkit one existing missingfeature,zero bugs; no new findings.

## Round2 redirect active
Input pass-002-classified:365123classified/159181unknown. Current-source commentary gate complete. Research in analysis/redirect/redirect-002; first trace CopyWithTemporaryBank argument contract, then connected and independent static opportunities. Map/source/ROM unchanged.

## Round2 redirect complete — ready batch
Input pass-002-classified remains365123classified/159181unknown. R005/R006/R007 ready with95157novelproposedbytes (7562Code,87595Data),accepted0;1833exactnovelintervals. Independent callableVMcontracts,connectednative/compilerframegraphs,callbackarguments,bank18initializationprefixes andbank19/20namedrecords/grids investigatedtogether. Zeroclaimoverlaps/zeroexistingkindconflicts; exactunknownledger347entries/159181bytes. Bank13viewandbank12crosswindowexcluded; externalbanks/copytails/resourceboundslocalized. No terminalexhaustionclaim. See analysis/redirect-handoff-002.md and analysis/redirect/redirect-002/findings.md. ROM/map/state/sourceunchanged; toolkitoneexistingmissingfeature/zerobugs. Next: independentdisassemblyreviewandclassification,thenfullcurrent-sourcecommentary.

## Round3 disassembly active
Independent review of redirect002 R005/R006/R007 combined structural batch. Input pass-002-classified 365123/524304 classified;159181 unknown. Static only; mapper5 runtime unchanged unavailable. Preserve bank13/cross-window exclusions and prior source/checkpoints.

## Round3 disassembly complete — pass-003-classified (incomplete)

ROM classification: 87.79% (460280 / 524304 bytes classified; 64024 bytes unknown).

Accepted95157newbytes (7562Code,87595Data),1833regions; all Static. Total15103Code and445177Data/Image bytes. No observed execution. Independent review: [review](disassembly-003/review.md), [graph/identity audit](disassembly-003/independent-review.json), [annotation results](disassembly-003/annotations.json). R005verified78713bytes,R006verified6011bytes,R007verified10433bytes. Structural callable ABI and closed CFG evidence accepted independently of natural reachability; correctedDD0/EA1schemas, exactnativeinlineboundaries, fourimageargument<4/F2mirroring andconsumer-backednamedtableends reviewed. Bank13,bank12crosswindow,21externalwindowedges anduncopiedtails stayexcluded. Specific roles recovered where supported; bank20 coordinate storage generic Data with consumer mechanics and uncertain graphics meaning.

Fresh map.validate passes; [checkpoint](../maps/pass-003-classified.json), [source](../generated/pass-003-classified/game.asm), [verification](pass-003-classified-verification.json) byte-identical. ROMSHA unchanged. Prior maps,checkpoint,commentary,history preserved; current-source commentary now requires full refresh for new map. Gameplay/scenarios unchanged: existingMMC5 NES-001 makes runtime/progression unavailable; no unchanged replay or gameplay-exhaustion claim. [Toolkit issues](toolkit-issues.md): oneexistingmissingfeature,zeroconfirmed/suspectedbugs; noneadded. Next full commentary,thenredirectremaining64024mixed/ambiguousbytes withspecificbank/consumer/boundary questions. No toolkit edits,publication,deletion or archive.

| Bank | Code | Data/Image | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 105 | 6777 | 6882 | 1310 |
| PRG 01 | 39 | 7738 | 7777 | 415 |
| PRG 02 | 771 | 7343 | 8114 | 78 |
| PRG 03 | 0 | 4553 | 4553 | 3639 |
| PRG 04 | 141 | 6983 | 7124 | 1068 |
| PRG 05 | 1480 | 4346 | 5826 | 2366 |
| PRG 06 | 57 | 6706 | 6763 | 1429 |
| PRG 07 | 63 | 6325 | 6388 | 1804 |
| PRG 08 | 90 | 7664 | 7754 | 438 |
| PRG 09 | 612 | 6595 | 7207 | 985 |
| PRG 10 | 3260 | 4883 | 8143 | 49 |
| PRG 11 | 45 | 7595 | 7640 | 552 |
| PRG 12 | 126 | 7904 | 8030 | 162 |
| PRG 13 | 0 | 4370 | 4370 | 3822 |
| PRG 14 | 99 | 6912 | 7011 | 1181 |
| PRG 15 | 0 | 8028 | 8028 | 164 |
| PRG 16 | 90 | 6293 | 6383 | 1809 |
| PRG 17 | 0 | 7115 | 7115 | 1077 |
| PRG 18 | 0 | 8032 | 8032 | 160 |
| PRG 19 | 0 | 4935 | 4935 | 3257 |
| PRG 20 | 0 | 3838 | 3838 | 4354 |
| PRG 21 | 0 | 2728 | 2728 | 5464 |
| PRG 22 | 0 | 3300 | 3300 | 4892 |
| PRG 23 | 0 | 4258 | 4258 | 3934 |
| PRG 24 | 0 | 1796 | 1796 | 6396 |
| PRG 25 | 0 | 1558 | 1558 | 6634 |
| PRG 26 | 0 | 2346 | 2346 | 5846 |
| PRG 27 | 1304 | 6888 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 688 | 7347 | 8035 | 157 |
| PRG 31 | 6133 | 1477 | 7610 | 582 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

## Round 3 commentary — active

Prepared fresh commentary from pass-003-classified (460280/524304 classified; 64024 unknown; 15103 Code). Entire previous commentary preserved at analysis/round-3/commentary before preparation. Preparation verified byte-identically. Exact physical-boundary carry retained all 33 prior code intervals (7541 bytes) and existing symbol values; dependency review and new-source annotation remain active. New scope: 572 VM frame entries and operand records, connected native routines, initialization prefixes, named character/location/unit records and coordinate grids. Frontier: analysis/commentary-003/frontier.md. No audit or phase success claimed yet.

Round3 commentary checkpoint: all new native code and data source annotated; all42148 accepted VM records represented by9346 compact basic-block effect/control notes over664 source data fragments. The371 saved bank13 VM candidates were excluded from these notes and remain unknown.568 supported VM entry contracts total. Table source now includes schemas/names for64character,30location,23unit,41fixed-name records, bank19location grid and two bank20coordinate-request grids. Bank18initialization prefix lengths/bank slots explained without RAM6000code-origin claim. Twenty established consumer/init routines now have descriptive names (InitializeCartridgeWorkRam, FillByteRange, LoadInitializationImage, LocationRomRecordAddress, ReadLocationNeighbors, ReadUnitWordField13, PrepareLocationCoordinateRequest). Latest coherent verify passed byte-identical, source f33c8714b24161bbecdfb51b5ae731319b9f70572bf55db61a342e68879fb9b6. Remaining only review-credit/units bookkeeping, full inventory defect check, uncertainties and final verify/read; current-source phase remains active, no audit.

## Round 3 commentary — completed current-source readability

Full current-source source gate satisfied; no deferred readability ranges.2698scaffold entries reviewed,2288meaningful units,4986current source references checked.813exact prior scaffold credits and all379prior meaningful units preserved; source inventory653Code/2045storage intervals, with341current unknown-boundary notes.62established native argument/object/dimension operands use symbols. Final fresh verify byte-identical, ROMsha b8d6a19a7b69ae214698f1944fff8de12f318b22ca6f64d120e737b599cbd811, sourceSha1b6066e132b16771d58bdf37cf920a37d057a784a5343c517bc3f5e434eed633; reading-after refreshed. Frozen/current maps/state identical, ROM unchanged. Exact scope/examples/questions in analysis/commentary-handoff-003.md; local source-check/review-coverage under analysis/commentary-003. Classification460280/524304(87.79%),64024unknown remains separate. Next phase redirect; no terminal exhaustion assessment or final editorial audit. One existing toolkitmissingfeature(NES-001),zero bugs/no new findings. No toolkit/ROM/map/state edit, deletion or publication.

## Round 3 redirect — active
Input pass-003-classified remains460280classified/64024unknown. Current-source readability gate complete. Research-only artifacts at analysis/redirect/redirect-003; no map/source/state/ROM/toolkit edits. Local corrected-inference review of bank13 view and bank12 cross-window now has five closed VM graphs under explicit static slot preconditions (no actual caller/mapping/execution claim). Graphics service9 producer inspection exposes constant bank/pointer/dimension contracts beyond previously checked F098 copy family. Continuing connected native/bank and resource/tail avenues before combined handoff; not exhaustion. MMC5 runtime unavailable; no replay/gameplay claims.

## Round 3 redirect — ready combined batch
Input pass-003-classified unchanged460280classified/64024unknown. R008/R009/R010 ready with64005new proposed bytes(2139Code,61866Data),571exactintervals;accepted0. Corrected bank13 structural-view premise corroborated by explicit bank12 ED producer; bank2 E3 and bank4/9service2 wrappers resolve21oldexternalwindows. FiveVMgraphs and1100nativeinstructions/30inlineheaders close. New BIOSrectangle consumers and independently indexed planes/pointerprefixes supply21106consumer-backed novelData;39720otherbytes have per-interval noncode pattern/role/boundary reviews. Exact ledger584entries/64024unknown; projected19unproposedbytes if allaccepted, honest residualreview. Fresh researchaudit confirmszero kind/instruction/viewconflicts and ROM/state/map/source unchanged. See analysis/redirect-handoff-003.md and analysis/redirect/redirect-003/findings.md. Next independentdisassembly,fullcommentary,redirect; notterminalorfinalaudit. PHP/RTI exactresumeNOPeditorial correction recorded for nextsourcephase. Gameplay unavailableMMC5NES-001, no replay/exhaustionclaim. Toolkitoneexistingmissingfeature/zerobugs/noneadded; no toolkit/ROM/map/source edits, deletion or publication.

## Round 4 disassembly — active

ROM classification: 87.79% (460280 / 524304 bytes classified; 64024 bytes unknown).

One bounded independent review of R008–R010 saved primary evidence underway. Preserve19 isolated residualbytes unless new independent evidence; Static only, no mapper5 runtime replay. Output analysis/disassembly-004; fresh pass-004-classified checkpoint after acceptance.

## Round 4 disassembly complete — pass-004-classified (incomplete)

ROM classification: 100.00% (524285 / 524304 bytes classified; 19 bytes unknown).

Accepted64005newbytes (2139Code+61866Data),571exactintervals, all Static. Total17242Code and507043Data/Imagebytes. R008verified3179,R009verified21106,R010verified39720. Independent evidence/boundary/format review: [review](disassembly-004/review.md), [audit](disassembly-004/independent-review.json), [annotation results](disassembly-004/annotations.json). FiveVMgraphs closed;1100nativeinstructions/30inlineheaders; companion bank producers and all21oldexternaledges resolved. Consumer rectangles/indexed planes carry exact extent contracts; remaining generic Data inspected perinterval after practical role review. Repeated initializationtails classified independently of fullcopy extents. PHP/RTI exactresumeNOPs E9D5/F116Code; RTS+1markers remainunknown.

Fresh map.validate passed and [checkpoint](../maps/pass-004-classified.json) / [source](../generated/pass-004-classified/game.asm) [verified byte-identical](pass-004-classified-verification.json). MapSHA e3a81659d04475b1259f6ac86d6c95e28108211387f2567b71775bfa890e3b30. ROMSHA unchanged; priorwork/commentary/history preserved. Full current-source commentary refresh is next, including correction of earlier RTIresume explanations. Then redirect residual19bytes; no terminal decision. Rounded100.00% does not mean complete with19unknown.

No execution/reachability claims or gameplay replay. Existing MMC5 runtime missingfeature NES-001 remains; scenarios unchanged. [Toolkit issues](toolkit-issues.md): oneexistingmissingfeature,zeroconfirmed/suspectedbugs,noneadded. No toolkit/ROM edits,deletion,archive or publication.

| Bank | Code | Data/Image | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 108 | 8083 | 8191 | 1 |
| PRG 01 | 42 | 8150 | 8192 | 0 |
| PRG 02 | 849 | 7343 | 8192 | 0 |
| PRG 03 | 1485 | 6707 | 8192 | 0 |
| PRG 04 | 144 | 8045 | 8189 | 3 |
| PRG 05 | 1483 | 6709 | 8192 | 0 |
| PRG 06 | 60 | 8132 | 8192 | 0 |
| PRG 07 | 66 | 8126 | 8192 | 0 |
| PRG 08 | 93 | 8099 | 8192 | 0 |
| PRG 09 | 947 | 7245 | 8192 | 0 |
| PRG 10 | 3270 | 4919 | 8189 | 3 |
| PRG 11 | 48 | 8139 | 8187 | 5 |
| PRG 12 | 132 | 8060 | 8192 | 0 |
| PRG 13 | 12 | 8180 | 8192 | 0 |
| PRG 14 | 102 | 8090 | 8192 | 0 |
| PRG 15 | 0 | 8192 | 8192 | 0 |
| PRG 16 | 93 | 8098 | 8191 | 1 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 0 | 8192 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 0 | 8192 | 8192 | 0 |
| PRG 22 | 0 | 8192 | 8192 | 0 |
| PRG 23 | 0 | 8192 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 1304 | 6888 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 835 | 7356 | 8191 | 1 |
| PRG 31 | 6169 | 2018 | 8187 | 5 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

Round4 commentary ACTIVE: fresh pass-004-classified baseline after entire prior commentary preservation at analysis/round-4/commentary. Classification524285/524304,19unknown,17242Code: INCOMPLETE. Full current-source readability carry/new571intervals in progress; RTI exact-PC correction E9D5/F116 required, RTS+1 F93F/FA97/FEB4 remainunknown. Frontier and interruption state: commentary/progress.md, analysis/commentary-004/. No audit or redirect handoff yet.

Round4commentary substantive batch PASSED byte-identicalverify:2369exactphysicalblockscarry,61newnativeintervals named/explained,510changedstorageintervals,529localizedVMrecords. Source mechanisms include30location/fiveslot/eightneighbor/64character scans,30entryvacancyshuffle,80cell tacticalscore adjustment,MMC5multiply; exactRTI E9D5/F116 corrected. Remaining fullinventory/dependencyreview +finalverify/read/handoff. Details commentary/progress.md and analysis/commentary-004/.

Round4commentary COMPLETE current-source readability:2940/2940scaffoldreviews,2509units,5464currentreferences,714Code/2226storageintervals;2369priorreviews and2288priorunits retained. Fresh byteidenticalverify and readingrefresh passed; input/map/state unchanged. Corrected RTIexactPC E9D5/F116/E9EF and76inlineheader dependencies by actual bridge ABI. Handoff analysis/commentary-handoff-004.md. Classification stillINCOMPLETE524285/524304,19unknown; NEXT redirect fresh19residualreview. No finalaudit or terminalexhaustion.

Redirect004 READY: freshly reviewed exact internal complement19bytes/12intervals after completed current-source commentary. R011 proposes13bytes/6intervals Static Data via combined established VM representation, same-frame target identities and independent native/frame bounds; corrects old no-CFG-entry rejection scope without asserting VM execution. Zero accepted; actual classification remains524285/524304,19unknown. Six RTS/tag/RTS+1NOP bytes retain localized rejection review; no terminal decision. Findings/primary bytes/contracts/ledger/manifest/frontier: analysis/redirect/redirect-004/. ROM/map/state/source unchanged. Next independent disassembly review, full current-source commentary, redirect. NES-001 unchanged(1missingfeature,0confirmed/suspectedbugs), no runtime or gameplay exhaustion; no toolkit/archive/publication/finalaudit.

## Round 5 disassembly complete — pass-005-classified (incomplete)

ROM classification: 100.00% (524298 / 524304 bytes classified; 6 bytes unknown).

Accepted R011:13 new Static Data bytes, six exact intervals, no execution views. Total17242 Code and507056 Data/Image bytes. Independent review checks primary ROM bytes, exact internal complement, same-frame target identities and independent native/frame boundaries; 505 accepted CF/stub templates corroborate representation. Four-byte90572 reviewed separately against valid native DEC/LDA alternative: no supported native contract, coherent same-frame VM jump/return with exact next stub. Reachability remains unresolved. Six singletons253770,260362,260366,260431,260775,261828 remain unknown; opcode alone and skipped return paths do not discriminate their roles.

Fresh map.validate passed; maps/pass-005-classified.json and generated/pass-005-classified verified byte-identical (analysis/pass-005-classified-verification.json). MapSHA e24f64f00fe836ffcf137b39ff9d572032f5a51cc732c276e82473973803cfd2. ROM unchanged. Review/annotation/count evidence: analysis/disassembly-005/. Prior commentary unchanged; full current-source commentary is next, then redirect based on actual outcomes. Rounded100.00% remains incomplete. No terminal exhaustion or final editorial audit.

No runtime replay: documented mapper5 limitation NES-001 remains; scenarios unchanged. Toolkit report analysis/toolkit-issues.md:1 missing feature,0 confirmed bugs,0 suspected bugs,none added. No toolkit/ROM edits,deletion,archive or publication.

| Bank | Code | Data/Image | Classified | Unknown |
| --- | ---: | ---: | ---: | ---: |
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 108 | 8084 | 8192 | 0 |
| PRG 01 | 42 | 8150 | 8192 | 0 |
| PRG 02 | 849 | 7343 | 8192 | 0 |
| PRG 03 | 1485 | 6707 | 8192 | 0 |
| PRG 04 | 144 | 8048 | 8192 | 0 |
| PRG 05 | 1483 | 6709 | 8192 | 0 |
| PRG 06 | 60 | 8132 | 8192 | 0 |
| PRG 07 | 66 | 8126 | 8192 | 0 |
| PRG 08 | 93 | 8099 | 8192 | 0 |
| PRG 09 | 947 | 7245 | 8192 | 0 |
| PRG 10 | 3270 | 4922 | 8192 | 0 |
| PRG 11 | 48 | 8144 | 8192 | 0 |
| PRG 12 | 132 | 8060 | 8192 | 0 |
| PRG 13 | 12 | 8180 | 8192 | 0 |
| PRG 14 | 102 | 8090 | 8192 | 0 |
| PRG 15 | 0 | 8192 | 8192 | 0 |
| PRG 16 | 93 | 8099 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 0 | 8192 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 0 | 8192 | 8192 | 0 |
| PRG 22 | 0 | 8192 | 8192 | 0 |
| PRG 23 | 0 | 8192 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 1304 | 6888 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 835 | 7356 | 8191 | 1 |
| PRG 31 | 6169 | 2018 | 8187 | 5 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

Redirect005 READY: fresh exact internal complement6bytes after completed readability2940entries/2515units. R012 proposes2StaticData endpoints260362/260366 by newly combined five-slot finite domain, indexed base, bank-value semantics and independent bounds; actual selected reads remain only1..3. Other4singletons retain primary combined-constraint ambiguity review. Accepted0; actual524298/524304 remains INCOMPLETE despite rounded100.00%. Evidence/manifest/ledger/identity/findings analysis/redirect/redirect-005; handoff analysis/redirect-handoff-005.md. No terminal decision/finalaudit; next independent disassembly,commentary,redirect. ROM/map/state/source/toolkit unchanged; NES-001 existing1missingfeature/0bugs; no runtime/deletion/archive/publication.

## Round 6 disassembly complete — pass-006-classified (incomplete)

ROM classification: 100.00% (524300 / 524304 bytes classified; 4 bytes unknown).

Accepted R012:2 new Static generic Data bytes at260362/F8FA and260366/F8FE, no execution views. Independent primary review combines anchored F8FA indexed operand, independently bounded five-slot initializer/writer/address domain, complete00 FB FC FD FF slot semantics and independent RTS/F8FF boundaries. Actual loop reads only1..3; mode3 interpretation conditional; endpoint consumption and historical array layout unclaimed. Four unknowns remain253770=60,260431=EA,260775=EA,261828=EA. Their code/data alternatives remain materially ambiguous. Structural evidence in analysis/disassembly-006/review.md and independent-review.json.

map.validate passed; fresh maps/pass-006-classified.json and generated/pass-006-classified byte-identical, verification analysis/pass-006-classified-verification.json. ROM unchanged; map SHA256 e17a9bab3e68bcc2ef97f1eca106bb6542fd99b219d1f0592de9826d8b423c8b. Prior commentary preserved. Next full current-source commentary, then redirect actual residuals; no terminal exhaustion/final editorial audit. Rounded100.00% remains INCOMPLETE.

No runtime replay: documented mapper5 limitation NES-001 remains, scenarios unchanged. Toolkit issues analysis/toolkit-issues.md:1missingfeature,0confirmedbugs,0suspectedbugs,noneadded. No ROM/toolkit edits,deletion,archive/publication. Disk24GiB free at entry; no scratch removal.

| Bank | Code | Data/Image | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| PRG 00 | 108 | 8084 | 8192 | 0 |
| PRG 01 | 42 | 8150 | 8192 | 0 |
| PRG 02 | 849 | 7343 | 8192 | 0 |
| PRG 03 | 1485 | 6707 | 8192 | 0 |
| PRG 04 | 144 | 8048 | 8192 | 0 |
| PRG 05 | 1483 | 6709 | 8192 | 0 |
| PRG 06 | 60 | 8132 | 8192 | 0 |
| PRG 07 | 66 | 8126 | 8192 | 0 |
| PRG 08 | 93 | 8099 | 8192 | 0 |
| PRG 09 | 947 | 7245 | 8192 | 0 |
| PRG 10 | 3270 | 4922 | 8192 | 0 |
| PRG 11 | 48 | 8144 | 8192 | 0 |
| PRG 12 | 132 | 8060 | 8192 | 0 |
| PRG 13 | 12 | 8180 | 8192 | 0 |
| PRG 14 | 102 | 8090 | 8192 | 0 |
| PRG 15 | 0 | 8192 | 8192 | 0 |
| PRG 16 | 93 | 8099 | 8192 | 0 |
| PRG 17 | 0 | 8192 | 8192 | 0 |
| PRG 18 | 0 | 8192 | 8192 | 0 |
| PRG 19 | 0 | 8192 | 8192 | 0 |
| PRG 20 | 0 | 8192 | 8192 | 0 |
| PRG 21 | 0 | 8192 | 8192 | 0 |
| PRG 22 | 0 | 8192 | 8192 | 0 |
| PRG 23 | 0 | 8192 | 8192 | 0 |
| PRG 24 | 0 | 8192 | 8192 | 0 |
| PRG 25 | 0 | 8192 | 8192 | 0 |
| PRG 26 | 0 | 8192 | 8192 | 0 |
| PRG 27 | 1304 | 6888 | 8192 | 0 |
| PRG 28 | 0 | 8192 | 8192 | 0 |
| PRG 29 | 0 | 8192 | 8192 | 0 |
| PRG 30 | 835 | 7356 | 8191 | 1 |
| PRG 31 | 6169 | 2020 | 8189 | 3 |
| CHR 00 | 0 | 8192 | 8192 | 0 |
| CHR 01 | 0 | 8192 | 8192 | 0 |
| CHR 02 | 0 | 8192 | 8192 | 0 |
| CHR 03 | 0 | 8192 | 8192 | 0 |
| CHR 04 | 0 | 8192 | 8192 | 0 |
| CHR 05 | 0 | 8192 | 8192 | 0 |
| CHR 06 | 0 | 8192 | 8192 | 0 |
| CHR 07 | 0 | 8192 | 8192 | 0 |
| CHR 08 | 0 | 8192 | 8192 | 0 |
| CHR 09 | 0 | 8192 | 8192 | 0 |
| CHR 10 | 0 | 8192 | 8192 | 0 |
| CHR 11 | 0 | 8192 | 8192 | 0 |
| CHR 12 | 0 | 8192 | 8192 | 0 |
| CHR 13 | 0 | 8192 | 8192 | 0 |
| CHR 14 | 0 | 8192 | 8192 | 0 |
| CHR 15 | 0 | 8192 | 8192 | 0 |
| CHR 16 | 0 | 8192 | 8192 | 0 |
| CHR 17 | 0 | 8192 | 8192 | 0 |
| CHR 18 | 0 | 8192 | 8192 | 0 |
| CHR 19 | 0 | 8192 | 8192 | 0 |
| CHR 20 | 0 | 8192 | 8192 | 0 |
| CHR 21 | 0 | 8192 | 8192 | 0 |
| CHR 22 | 0 | 8192 | 8192 | 0 |
| CHR 23 | 0 | 8192 | 8192 | 0 |
| CHR 24 | 0 | 8192 | 8192 | 0 |
| CHR 25 | 0 | 8192 | 8192 | 0 |
| CHR 26 | 0 | 8192 | 8192 | 0 |
| CHR 27 | 0 | 8192 | 8192 | 0 |
| CHR 28 | 0 | 8192 | 8192 | 0 |
| CHR 29 | 0 | 8192 | 8192 | 0 |
| CHR 30 | 0 | 8192 | 8192 | 0 |
| CHR 31 | 0 | 8192 | 8192 | 0 |

## Redirect006 — terminal incomplete assessment

After pass-006-classified/readability006, refreshed exact internal complement:4unknown,524300/524304classified; proposed0/accepted0. Primary current-source review separately assessed253770RTS and threeEA RTS+1 markers, including independent combined template constraints and accepted exact-PC PHP/RTI comparison. No useful corrected inference or discriminating bounded test survives; see analysis/redirect/redirect-006/rejection-review.md, primary-evidence.json and unknown-ledger.json. Terminal incomplete submitted for coordinator reasoning review; final editorial audit pending. Leads preserved with empty-result pass. Source/map/state/ROM/binary unchanged; no gameplay exhaustion or execution claim. NES-001 unchanged1missingfeature/0confirmedbugs/0suspectedbugs. No replay/whole-ROM survey/toolkit edit/deletion/archive/publication.


## Final editorial acceptance — active

Coordinator accepted redirect006 terminal-incomplete reasoning. Final editorial checks complete; 307 known operand/branch defects corrected with unchanged values and source-reference remapping. All 2940 regions/2517 units reviewed; see commentary/editorial-audit.md and analysis/final-editorial/edits.json. Next: original unmodified toolkit final audit, fresh byte comparison and reading refresh. No archive execution authorized.


## Final editorial acceptance — complete

Original unmodified toolkit audit passed: 2940 reviewed regions, 2517 reviewed units, editorial_audit true; fresh byte-identical verification and reading refresh complete. Source SHA256 755bfe5f3723e0666b74fd0a824d193128792f367c56e733af5d3512493df5fa. All 5472 source references normalized/remapped, first rejected audit retained as evidence of repaired inherited metadata. See analysis/final-editorial-handoff.md. Classification remains 524300/524304 INCOMPLETE. Worker edits complete; coordinator final objective audit/document selection next. No archive.py execution, cleanup, deletion, publication, ROM/map/toolkit changes.

## Coordinator terminal handoff — orchestration complete, ROM incomplete

Current phase: terminal handoff after six sequential disassembly/commentary/redirect rounds, coordinator rejection review and final editorial acceptance. No live phase worker or required background process remains. Final classification checkpoint pass-006-classified; current state/map/frozen commentary baseline equal. ROM classification: 100.00% (524300 / 524304 bytes classified; 4 bytes unknown). Rounded percentage does not establish whole-ROM completion. Code17242, Data244914, Image262144; unknown253770/260431/260775/261828. Per-bank residuals: PRG30 one, PRG31 three; all other physical sections classified. All twelve leads verified, none ready; justified terminal incomplete reasoning in coordinator-rejection-review.md and redirect006 rejection-review/primary artifacts. Reopen only with new location-specific evidence or a justified discriminating method; preserve all phase history.

Final current-source readability/editorial acceptance PASSED:2940 inventory entries,2517 meaningful units,5472 valid source-relative references. Original toolkit audit exited0, fresh byte-identical verification and reading refresh; sourceSHA755bfe5f3723e0666b74fd0a824d193128792f367c56e733af5d3512493df5fa. Final fixes307 operand/branch lines and inherited reference-prefix defect; no ROM/map/bank-context changes. commentary/editorial-audit.md, commentary/audit.json, commentary/verification.json, final-editorial-handoff.md. No known readability backlog; game meanings and four structural roles remain explicitly unresolved.

Archive preparation inspected /root/romatlas/scripts/archive.py actual document contract. archive-options.json selects54 additional final/history Markdown paths, omits15 disposable historical instruction snapshots, accounts all79 Markdown paths under analysis/commentary (zero unrecognized). All final conclusions, rejection reviews, phase handoffs and historical results retained. archive-document-selection.md and archive-document-selection-audit.json. No archive execution or cleanup occurred.

Coordinator current-audit.json passes19 concrete completion checks, including exact complement, structural evidence/views, ROM/configured-binary hashes, frozen/current equality, six-round handoffs, preserved prior commentary editions, lead outcomes, final original audit/source identity, all source references, fresh reading copy, map/store validation, runtime limitation and complete Markdown accounting. Terminal-handoff.md is the compact result. Toolkit NES-001 remains one documented missing feature, zero confirmed/suspected bugs. Gameplay through ending unavailable before startup, not exhausted; no execution/compatibility claims. Internal ROM/state/source/assets remain local. No toolkit edits, ROM modification, archive, deletion, cleanup or publication performed.

## Pass007 — explicit user-directed Manual fallback disassembly

Current phase: disassembly complete; commentary pending. Input pass-006-classified; output pass-007-manual-fallback. User explicitly authorized batch-only generic Data fallback IF exact remaining complement <=10 bytes. Independent internal-state complement check found exactly four singletons, 253770/260431/260775/261828. Supported map.annotate designated these Data/Manual IDs2937–2940, with meaning AND prior code/data ambiguity explicitly unresolved; this is user-directed fallback, not evidence-backed role proof. All older entries preserved. No leads consumed/produced, no redirect research or gameplay replay.

ROM map designation coverage: 100.00% (524304 / 524304 bytes classified by map kind; 0 bytes unknown). Original evidence-backed metric: ROM classification: 100.00% (524300 / 524304 bytes classified; 4 bytes unresolved by evidence). Four Manual fallback bytes now fill the map complement, without erasing that distinction. Code17242, Data244918, Image262144. PRG30 835Code/7357Data/0unknown; PRG31 6169Code/2023Data/0unknown; every other bank unchanged from pass006.

map.validate/save/export passed; fresh unique maps/pass-007-manual-fallback.json and analysis/pass-007-manual-fallback-verification.json confirm byte_identical:true. Evidence/script/transcript in analysis/manual-fallback-evidence/, retained rationale analysis/manual-fallback.md; compact next-phase handoff analysis/manual-fallback-disassembly-handoff.md. ROM SHA unchanged. Prior final records historical; commentary untouched. Disk24GiB available/scratch28KiB before batch. Existing NES-001 unchanged; no toolkit edit, deletion, archive or publication.


## Explicit fallback coordinator final acceptance — complete

Exact pre-mutation complement independently verified as four singleton physical ranges [253770,253771), [260431,260432), [260775,260776), [261828,261829), meeting the explicit user-authorized at-most-ten-byte exception. Supported Data/Manual annotations preserve all previous entries. Meaning and prior code/data ambiguity remain unresolved; 524300 bytes retain prior Static classification plus4 user-directed fallback bytes. ROM classification:100.00% (524304/524304 bytes map-classified;0unknown). Final checkpoint pass-007-manual-fallback validates and rebuilds byte-identically. Manual fallback is not structural proof.

Separate sequential disassembly and commentary workers completed. All current-source readability reconciled; prior commentary preserved under round-7,2940 regions/2517units/5472refs reviewed with no known backlog. Original strict toolkit editorial audit PASSED, then fresh byte-identical verification and reading refresh PASSED; sourceSHA224db7450fc26bb451cdce66fd44db9441e5d000719f209386bf62a026f3ea7a. Coordinator current-audit.json independently passes18 checks. No residual redirect research reopened. Existing NES-001 runtime limitation remains, with no gameplay/compatibility completion claim.

Archive selection re-inspected against scripts/archive.py; archive-options.json retains fallback record, new handoffs and final conclusions, accounting all89 Markdown documents:61additional selections,18disposable copied instruction snapshots omitted,zero unrecognized. No archive/delete/cleanup/publication/toolkit/ROM edits. Fresh final handoff analysis/manual-fallback-terminal-handoff.md supersedes earlier terminal-incomplete conclusions only under this explicit exception; historical evidence retained.
