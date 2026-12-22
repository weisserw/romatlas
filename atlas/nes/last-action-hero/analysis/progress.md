# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress
Input initialized workspace, no checkpoint or incoming leads.

## Pass 001 disassembly — incomplete
ROM classification: 89.01% (233351 / 262160 bytes classified; 28809 bytes unknown).

Code 20405, data including header, padding and CHR 212946. All 708 regions carry evidence. Observed code bytes 9889

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|1399|5341|1452|
|PRG 2|1377|4496|2319|
|PRG 3|0|5202|2990|
|PRG 4|451|5038|2703|
|PRG 5|675|4741|2776|
|PRG 6|220|6033|1939|
|PRG 7|116|5620|2456|
|PRG 8|2997|90|5105|
|PRG 9|19|6798|1375|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|1450|5438|1304|
|PRG 14|4975|0|3217|
|PRG 15|6726|293|1173|
|CHR 0–15 each|0|8192|0|

Verified raw baseline once (baseline-verification.json), then map.validate, map.save state.json, map.export ../maps/current.json, run.py checkpoint pass-001 stock validation and byte-identical ca65 rebuild. See pass-001-verification.json, ../maps/pass-001.json, ../generated/pass-001/game.asm and exact unknown complement unknown001.json (physical half-open decimal intervals). No incoming leads. Full source commentary outstanding. [Toolkit report](toolkit-issues.md) has one confirmed controller documentation/API mismatch NES-001, worked around, no blocker.

Evidence and limits

- Replay [scenarios.json](scenarios.json), [gameplay.md](gameplay.md) and scripts *1.py. Each named capture under ../traces pairs .ppm, .ram, .snap and .roots, with per-session logs for frames, banks, trace totals. Reuse snapshots locally. Initial ineffective requests in route1/branch1/natural1/patch1 normalized to neutral for replay. Actual recorded segments only as listed in scenarios.json. Timed runs used 60s or subsequently 180s per call. Zero detail capacity intentionally drops detail, aggregate_dropped 0 for accepted segments. 3860 distinct physical fetched opcode starts naturally through street combat, 4832 including artificial later stages and ending, not full execution. Effective MMC3 boot [0,1,14,15] then engine [14,8,stage,15] with audio switching. Observations use representative physical execution view per opcode, all aliases retained in roots. Natural street enemies and artificial helicopter, traffic, castle, rooftop, theater and victory text confirmed. No natural completion or boss defeat claim.
- infer1.py and ../traces/final1.log inspect reset and indirect vectors with discover_context, reconcile contextual roots to backing bytes, follow direct control flow and ordinary return continuations in same slot or stable engine slots. MMC3 control values $46/$47 select C/A slot writes ($F05A/$F068). Static paths are structural, with slot-preserving contract on return. F108 active object dispatch uses X type and $57 slot. Added stable-window handlers with coherent slot array operations or return to F118, left ambiguous C-window selectors for redirect. Branch diamonds use BIT abs to consume alternate two-byte loads. Observed dual starts physical 5376/7, 1D046/7 and 1FC5C/D canonicalized to BIT, with alternate entries in roots. Candidate conflicts in final1.log are related skip idioms, not proof against alternate starts. Preserve both interpretations in commentary where relevant.
- map1.py and evidence fields document high-confidence structural roles. Header sizes and CHR storage, RNC chains bounded by packed lengths, palette groups, vector block, uniform FF bank tails and stage zero runs checked against code. Stage DD00/DE00 split pointers have stride 16, with grid-to-tile consumers at $8070 onward and $F9E4 onward, $DF00 flags. Prefix bounds from first pointed block and repeated grid rows, block data through max grid index. Later pointer slots overlap code, so no unconditional 256-block allocation. Bank 12 has repeated control/value pairs, offset runs and FF-separated streams throughout, adjacent bank 13 engine. No finer sound schema assumed. Generic run meaning unresolved. Static confidence .91–.97, observed 1.0. No executed-vs-data collisions retained.
- Next redirect should derive per-stage object handlers via stores to $0280,X, stage selector and F11E/F154 split table, checking F118 continuations and stage-specific jumps. Inspect stage initialization at $ECDB/$EE62/$FF23 and pointers for attributes following block data. Tailor later boss position/actor probes using levelN.snap once trigger contracts identified. Separate repeated data from interleaved code, especially PRG 3, 8 and 14. Address BIT overlaps by reviewing competing canonical encodings. Repetitive neutral/early movement and same scene probes offer diminishing returns. Connected bank contracts, residual structure and deeper triggers require redirect research.

## Round 1 — commentary in progress
Input pass-001, verified. See [disassembly handoff](handoff001.md). No lead IDs consumed or produced.

Round 1 commentary complete for verified pass-001. [Commentary handoff](commentary001.md) and [redirect questions](../commentary/uncertainties.md). Fresh commentary verify byte-identical and reading copy refreshed. No change to structural classification or final editorial status.

## Round 1 — redirect in progress
[Commentary handoff](commentary001.md) pass-001 frozen inputs match current, fresh byte-identical verification and refreshed reading. No lead IDs consumed.

Redirect r001 complete from pass-001. [Plan](redirect/r001/plan.md), [handoff](redirect001.md), [evidence](redirect/r001/notes.md). Expanded prior static flow by bank-specific event cursors, action stores, repeated timer logic and alternate starts. Tested skipped stages and last event callbacks. Nine ready leads proposing 28807 bytes for disassembly, two isolated returns blocked. No classifications changed.

## Round 2 — disassembly in progress
Input pass-001. Round 1 produced r001-{handlers,engine,bit,directory,events,raw,sound,stageData,commonData} for independent assessment plus r001-review.

## Pass 002 disassembly — incomplete
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Code 32298, data including header, padding and CHR 229860. All 949 regions carry evidence. Observed code bytes 11016

|Physical bank|Code|Data|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|0|8192|0|
|PRG 1|2086|6106|0|
|PRG 2|2789|5403|0|
|PRG 3|1857|6335|0|
|PRG 4|2360|5832|0|
|PRG 5|2160|6032|0|
|PRG 6|1355|6837|0|
|PRG 7|1650|6541|1|
|PRG 8|3753|4439|0|
|PRG 9|142|8050|0|
|PRG 10|0|8192|0|
|PRG 11|0|8192|0|
|PRG 12|0|8192|0|
|PRG 13|1450|6742|0|
|PRG 14|5774|2418|0|
|PRG 15|6922|1269|1|
|CHR 0–15 each|0|8192|0|

[Checkpoint verification](pass-002-verification.json) passed stock validation and byte-identical rebuild against workspace SHA-256 after map.load of pass-001, map.annotate, validate, save and export. [Frozen map](../maps/pass-002.json), [source](../generated/pass-002/game.asm), [lead dispositions](leads.json), [intervals](redirect/r001/intervals.json), [evidence](redirect/r001/notes.md), [independent checks](check2.py), [annotation rules](map2.py). New classification 28807 bytes, all nine ready leads verified. [Toolkit report](toolkit-issues.md) has one confirmed controller documentation/API mismatch NES-001 with working array input, no blocker or new finding. Commentary and final audit pending.

Reused [scenarios](scenarios.json) through all stage selectors, victory text and late events. No new RAM edits or replay. Further movement, forcing isolated returns or repeating empty/no-op lists offers little discrimination. Natural boss outcomes and later progression unproved. Across traces/*.roots 3860 natural opcode starts, 6331 including artificial, 12979 unique instruction bytes. Map Observed count above includes only regions recorded that way. Prior Static regions retained even where later traces add coverage. All Observed canonical starts matched roots, 545 newly covered starts from r001 within prior gaps. Keep alternate entries and their prior trace evidence when reviewing BIT. Each of the 20 new prefixes has direct flow into both BIT and the alternate load at +1. Repartitioned adjacent ranges without extending Observed attribution to unfetched prefixes.

- r001-handlers and engine verified from [action stores](redirect/r001/audit.txt), [callbacks](redirect/r001/events.txt), [saved probes](redirect/r001/results.txt) and routine contracts. Independent direct branch/call/jump/fallthrough audit found no missing local successors including BIT overlaps. Cross-window stage transfers require selector mapping. Slot and sprite offsets, F118 exits, allocation loops and repeated timer updates match dispatch families. 4:D522 accepted Static with lower confidence. At D4F9 action 36 sets slot index, D506 branches over the motion arm to D525. D51F tails to F247 which propagates deltas then jumps F118. D522 occupies exactly the remaining three bytes with that same specific continuation, also used in D267 slot logic. Encoding the independently predicted loop target at that boundary is stronger than a generic lone return. No path to D522 asserted. 5:DBDB complementary CLC/RTS after SEC/RTS matches the paired exits at BF12 and 9163. At 14:8891 CLI follows bank 9 selection, with saved bank restored on both exits. F827 interrupt frame and F076 setter quartet independently coherent.
- r001-events and directory verified by walking all eleven split stage pointers with 18-byte stride, +7/+8 bank fields, F69D/F6A8 starts, five-byte records to FF and mapped callback starts. FD25 word groups, parallel grid fields with RAM exceptions, packed screen pointers and FE29/FE46 palette targets agree with consumer strides. r001-raw verified by LoadExtraBackground mapping 9 at A000 and CopyNametable reading four pages from index 7 A94B. Prior zero spans retained.
- r001-stageData and commonData verified by [reference review](redirect/r001/refs.txt), local boundaries and repeated Y/tile/attribute/X records, split addresses, signed samples with exact 128-byte repeat, indexed masks, zeros and final ASCII k. Separated stage colors at directory targets with eight four-color groups each. Mixed indexes, tile fields and frame areas classified broadly where finer semantics or row counts uncertain. r001-sound verified under [14,12,13,15] by aligned parameter arrays, C8FD directory spacing and six 34-word columns containing only nulls or A/B addresses. Static .88–.95 on new inferences, Observed 1.0.

[r001-review residuals](unknown002.json) blocked. Physical [63259,63260) at 7:D70B and [124323,124324) at 15:E593 each contain 60 after an unconditional tail jump to D676 or 83A3 and before a distinct entry. No direct incoming edge or little-endian target word in PRG. All nine other canonical JMP immediately followed by RTS examples have independent incoming edges to RTS, including 8:BE84 and 14:8A49. D6EB targets D70C, bypassing D70B. Both tails already return, so neither caller stack nor adjacent branch requires this byte. A stranded epilogue is plausible but indistinguishable so far from a residue. Absence of a caller alone does not decide this. Redirect should assess any independent structural analogy, split target or offset-based entry. Avoid repeating direct scans without new premises. Physical intervals are decimal half-open. Rounded percentage does not imply completion.

## Round 2 — commentary in progress
Verified pass-002, see [disassembly handoff](handoff002.md). Preserve previous frozen commentary and review before preparing changed baseline.

## Round 2 — redirect in progress
[Commentary handoff](commentary002.md) pass-002, frozen inputs and verification source hashes checked. Reassess r001-review.

## Round 2 — redirect r002 concluded, editorial acceptance pending

Pass-002 unchanged. [Rejection review](redirect002.md) reconsidered r001-review. No new lead IDs or actionable proposals. Victory and loss chain shortcuts now reach common credits. Coordinator checked the raw JMP/60 seams, GuideStageExit branch and StartStageDelay return, UpdateScrollEdges and MergeAttributeRow through GatherAttributeRuns, and [bounded split, word and stack tests](redirect/r002/test.txt) against [their implementation](redirect/r002/evaluate.py). The branch past the first gap targets GuideLeft. Both jumps already discharge the caller's return obligation. All nine comparison RTS sites have separate entry evidence. The two singletons alone do not independently establish a redundant epilogue convention. Unlike the specific slot continuation at 4:D522 there is no encoded destination or paired flag result to constrain either byte. Residue is compatible with both layouts but there is no positive non-code pattern. The tests exclude these particular producers, not every possible entry. No supported narrower claim or further discriminating route remains. Accepted for terminal incomplete handoff.

## Terminal handoff — round 2, pass-002, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. 32,298 code and 229,860 non-code bytes have evidence. [Terminal review](terminal-review.md) and [redirect 002](redirect002.md) retain both decisions. Unknown bytes at 63259 (7:D70B) and 124323 (15:E593) are preserved verbatim. Nine r001 proposals verified in pass-002, r001-review unresolved after reassessment, no ready [leads](leads.json). Representative play and assisted milestones are separate from structural coverage. [Toolkit issue](toolkit-issues.md) NES-001 has a working controller array workaround.

The [final editorial audit](../commentary/audit.json) passed for 951 regions and 1,257 units, including both explained gaps. [Reading copy](../commentary/reading-after.asm) matched fresh source expansion. [Commentary verification](../commentary/verification.json) matched the original SHA-256 and current source hashes. Both configured store and stock map validations passed again. [Current map](../maps/current.json) matches [checkpoint](../maps/pass-002.json), [verification](pass-002-verification.json) and frozen commentary baseline. Internal state matches frozen state. Round 1 commentary is preserved locally.

[Archive options](../archive-options.json) select the handoffs, redirect plans, analysis, prior commentary findings and final decision. The two duplicate count sheets are reproduced in the disassembly handoffs. Superseded instruction copies are omitted. All files remain local. No archive, publication or cleanup performed.

## Round 3 disassembly — pass-003 complete under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262,158 bytes (32,298 code and 229,860 other). The user explicitly authorized a batch exception to structural proof only for the two singletons below. Any mismatch or a total above ten bytes required a stop. No new structural proof or execution evidence was added. Observed code remains 11,016 bytes. The data total including both exceptions is 229,862.

Independent physical coverage checks of the [prior state](state-before-pass-003.json), export and [pass-002](../maps/pass-002.json) agreed on exactly [[63259,1],[124323,1]] in decimal offset and length including the header. The [terminal review](terminal-review.md) found an ambiguous $60 after each unconditional jump, before a separate entry. Neither a return instruction nor residue was established. Physical [63259,63260) in PRG 7 at $D70B and [124323,124324) in PRG 15 at $E593 alone received generic Data via map.annotate, provenance Manual, confidence 0, meaning unknown. No labels, execution views or reachability claims were added.

|Physical bank|Code|Other evidence|Manual fallback|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG 0|0|8192|0|8192|0|
|PRG 1|2086|6106|0|8192|0|
|PRG 2|2789|5403|0|8192|0|
|PRG 3|1857|6335|0|8192|0|
|PRG 4|2360|5832|0|8192|0|
|PRG 5|2160|6032|0|8192|0|
|PRG 6|1355|6837|0|8192|0|
|PRG 7|1650|6541|1|8192|0|
|PRG 8|3753|4439|0|8192|0|
|PRG 9|142|8050|0|8192|0|
|PRG 10|0|8192|0|8192|0|
|PRG 11|0|8192|0|8192|0|
|PRG 12|0|8192|0|8192|0|
|PRG 13|1450|6742|0|8192|0|
|PRG 14|5774|2418|0|8192|0|
|PRG 15|6922|1269|1|8192|0|
|CHR 0–15 each|0|8192|0|8192|0|

[Lead history](leads.json) retains nine verified groups and r001-review blocked on interpretation. The exception resolves the mapping decision only. No ready leads, repeated gameplay, RAM edits or renewed investigation. Reopen the interpretation only with new independent evidence as described in [redirect 002](redirect002.md). [Toolkit issue](toolkit-issues.md) NES-001 remains nonblocking with the array input workaround.

map.load and map.validate passed. After annotation, validation, save and export, all 949 earlier regions matched exactly. The [checkpoint](../maps/pass-003.json), internal state and [current export](../maps/current.json) match byte for byte. [Checkpoint verification](pass-003-verification.json) passed stock validation and confirmed a byte-identical [source](../generated/pass-003/game.asm) rebuild against the unchanged ROM SHA-256. Editorial verification for this checkpoint is pending.

## Round 3 commentary and final editorial acceptance complete

At [pass-003](../maps/pass-003.json), [audit](../commentary/audit.json) passed for all 262,160 bytes across 951 ranges and 1,257 units. Fresh byte-identical verification and reading refresh passed. Only the two Manual Data notes changed. Their meaning remains unresolved. Nine verified lead groups, r001-review blocked on interpretation, no new or ready leads. See [commentary handoff](commentary003.md). No deferred source review.

## Round 3 redirect closed at pass-003

[Redirect 003](redirect003.md) confirmed 262,160 classified bytes, zero unknown, including the two Manual Data exceptions. [Checkpoint verification](pass-003-verification.json), [commentary verification](../commentary/verification.json) and [audit](../commentary/audit.json) passed. Current map, ROM and commentary source hashes checked. Prior assisted progression through credits retained. No new experiments or proposals.

[Verified leads](leads.json) are r001-stageData, r001-handlers, r001-events, r001-bit, r001-commonData, r001-raw, r001-sound, r001-engine and r001-directory. r001-review remains blocked on interpretation only. No ready leads or further cycle.

## Terminal handoff — round 3, pass-003, complete under the two-byte exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Evidence supports 262,158 bytes. Only the user-authorized Manual Data entries at decimal [[63259,1],[124323,1]] lack structural proof. Both $60 bytes remain ambiguous between RTS and residue. The [prior decision](terminal-review.md) explains the ambiguity. The [current handoff](handoff003.md) supersedes its mapping disposition. No new reachability evidence or ready leads resulted.

The coordinator rechecked [per-bank counts](handoff003.md), validated the saved store and [portable map](../maps/current.json), and rebuilt [pass-003](pass-003-verification.json) and [commented assembly](../commentary/verification.json) byte-identically. The [strict audit](../commentary/audit.json) passed again for 951 ranges and 1,257 units. The [reading copy](../commentary/reading-after.asm) matches current source expansion. The only review entries changed from round two are the two exceptions. See [commentary](commentary003.md) and [redirect closure](redirect003.md).

[Archive options](../archive-options.json) preserve the fallback, game metadata and all additional handoffs. All 34 Markdown paths accounted for under the toolkit selection contract. Seventeen additional documents selected. Eight omissions consist of duplicate count sheets and superseded instruction copies. No archive, publication, cleanup or toolkit edits performed.
