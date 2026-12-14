# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

## Redirect006 terminal reasoning review

Current exact residual four bytes refreshed after accepted R012 endpoints. No new ready leads. See analysis/redirect/redirect-006/rejection-review.md for independent primary check of code/data ambiguity, common template and return contracts, strongest alternatives and why no practical revised test discriminates. Terminal incomplete assessment awaits coordinator reasoning inspection; editorial audit remains separate. No gameplay exhaustion claimed (mapper5 unavailable).


## Pass007 Manual fallback

Four exact singleton residuals user-directed Data/Manual after <=10-byte complement gate; ambiguity remains unresolved, not evidence-backed structural resolution. See analysis/manual-fallback.md and analysis/manual-fallback-disassembly-handoff.md for exact physical/bank counts, authorization, supported API transcript and byte-identical checkpoint. No research repeated; no lead changed.
