# Disassembly progress

[Current terminal handoff](handoff.md). The following entries record the workflow from initialization.

## Round 1 — disassembly active

Input is initialized state analysis/state.json, ROM SHA-256 as in workspace.json. No incoming leads or previous passes. Baseline pending.

## Round 1 disassembly, pass-001 — incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

The seven unknown physical offsets are $12CD1, $16968, $16987, $1C585–$1C587 and $1DACF. All hold $60 after unconditional exits, between independent paths. No aligned incoming branch, direct call, known vector or immediate pointer construction anchors those returns. Apparent words naming $ACC1 are embedded in dialogue and a branch operand, and $A958 occurs across unrelated reset instructions. Compare $E731, supported by object record $1E5F5 and the dispatch contract, and $CF73, reached by a local conditional branch. Redirect can check split vectors, pushed return continuations or independent layout evidence for these seven. The surrounding routines do not depend on them. No incoming leads or failed leads to retry.

[Baseline report](baseline-verification.json) and [pass-001 report](pass-001-verification.json) both verified byte-identical against 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf. Internal map.validate passed, map.save and map.export succeeded. [Checkpoint](../maps/pass-001.json) SHA-256 47082862235355762c7a77696aed686ae5e39704efe97dad86ee9d2b91e668e1. [Generated assembly](../generated/pass-001/game.asm). 136/136 regions have structural evidence. All regions are Static because complete code spans include inferred instructions. Editorial labels and commentary review remain separate. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Evidence and reproduction

[Scene checklist](scenarios.json), [research](gameplay.md), [route log](p1/routes.jsonl) and [runtime helpers](p1/explore.py). Replay from restart. Each frames row supplies the full button set, negative counts mean traced absolute frame counts, positive counts untraced. Each uses at most 60 million ticks and 120 seconds. Register edits follow one operation with buttons released, 100000 ticks and 30 seconds. Each snapshot load is followed by explicit input. Named snapshots are local to the session. RAM files are comparison samples only. The preliminary 140-frame trace stopped on timeout after frame 85, then startup was replayed deterministically with shorter tracing. Only post-restart aggregate files enter the map analysis. Zero detail capacity intentionally dropped instruction detail, no aggregate overflow. Counts are sampled and omit untraced play. Snapshot branches were used as unordered sets, never as cross-restore successor chains. Trace batches nat_end, art4, nat4, password, nat9, artLast were cleared between groups. Natural samples cover 3661 distinct physical opcode starts, edited states 3134, union 4550. This includes the reset JSR to $B3B5 in pair 0 observed as an RTS at physical $33C5, also the low operand of LDA $0460 in the ordinary linear view. The generated listing uses the latter view.

[Vector discovery](p1/vectors.json) used RESET $FAE4, NMI $F749 and IRQ $F489 with [0,1,14,15], 3000 budget, 33 static candidates. Observed-assisted discovery with 10000 budget reached its limit with indirect-window diagnostics. No unresolved transitions were assumed. $F8C1 doubles the logical selector and writes consecutive MMC3 slots 6 and 7. $C501 saves the old pair, calls ($08) and restores. Fixed slots 14/15 were checked against captures. [Candidate extents](p1/classify.py) and [checks](p1/check.py) use physical file positions including the header and paired views. The scan of long aligned official chains served only to locate candidates. Independent evidence includes branch destinations, terminating paths, shared object RAM, register setup, stack returns, PPU and APU accesses, callback tables and observed contexts. Same-pair and fixed direct edges land at instruction boundaries. Cross-pair targets were checked against bank wrappers. A scan of short call idioms recovered the pair 4 $BBFE wrapper between the palette and FF tail. [Annotation script](p1/buildmap.py) excludes the seven unsupported bytes from the candidate intervals and checks every accepted sampled fetch and effective CPU slot. This script expects an initially empty map, do not rerun it over saved work.

For data, [reference checks](p1/verify.py) and boundary inspection distinguished indexed constants, scene descriptors, high-bit messages, repeating tile planes, coordinate and object groups, sound patterns and uniform bank suffixes. Apparent call encodings in the resource streams occurred inside repeated fields. Generic classifications do not assert exact producer formats. CHR lies in separate PPU pattern storage, with 264–497 distinct 16-byte patterns per physical 8 KiB. Details and bounds are in the [internal map](state.json).

Main loader $B6FF restores stack from $04B0, then selects 27 scene records via $A6BE. Scene $1A and above use $047D as date index. $EBEB accepts A as a scene, clears transition state, reinstalls pair zero and rejoins loading. Ordinary player inputs reached museum and Koopa challenge. The password buffer test and direct stage transitions were artificial. Historical areas, timeline, Bowser and victory were seen. Newspaper display, quiz and natural completion remain unconfirmed. Repeating more movement in the same room stopped adding useful paths. Further quiz and newspaper work would require tracing the inventory return and script selectors and gives no known route to the seven residuals.

|Physical block|Code|Data incl. Image/Text/Padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG0|0|8192|8192|0|
|PRG1|4031|4161|8192|0|
|PRG2|0|8192|8192|0|
|PRG3|1177|7015|8192|0|
|PRG4|0|8192|8192|0|
|PRG5|19|8173|8192|0|
|PRG6|0|8192|8192|0|
|PRG7|2238|5954|8192|0|
|PRG8|205|7987|8192|0|
|PRG9|4328|3863|8191|1|
|PRG10|0|8192|8192|0|
|PRG11|4672|3518|8190|2|
|PRG12|0|8192|8192|0|
|PRG13|1811|6381|8192|0|
|PRG14|7064|1124|8188|4|
|PRG15|6554|1638|8192|0|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|
|Total|32099|230054|262153|7|


## Round 1 — commentary active

Input maps/pass-001.json, verified in analysis/pass-001-verification.json. See analysis/p1/handoff.txt. Seven bytes unresolved.

## Round 1 — commentary complete

Readability is complete on [pass-001](../maps/pass-001.json). All 141 scaffold entries and 729 meaningful units have source locations and notes. The [edited assembly](../commentary/source/game.asm) names branch and memory operands, object fields and banked targets. See the [review notes](../commentary/progress.md), [uncertainties](../commentary/uncertainties.md) and [handoff](c1/handoff.txt). The [fresh rebuild](../commentary/verification.json) matched all 262,160 bytes and the [reading copy](../commentary/reading-after.asm) was refreshed. No audit performed. Map and state unchanged. The seven residual bytes remain unknown.

No incoming commentary leads. Produced [C1-scenes, C1-returns and C1-quiz](leads.json) for redirect. The sorted scene directory has a two-byte gap, so the last record crosses the frozen data boundary. The quiz script identifies a targeted runtime route. Neither finding adds observed execution. No toolkit issues found. See [toolkit report](toolkit-issues.md).

## Round 1 — redirect active

Pass-001 and reviewed commentary unchanged. Investigate C1-scenes, C1-returns and C1-quiz together.

## Round 1 redirect on pass-001

[Handoff](redirect/r1/handoff.txt), [plan](redirect/r1/plan.txt), [primary checks](redirect/r1/audit.txt), [rejection review](redirect/r1/review.md), [routes](scenarios.json) and [sample coverage](redirect/r1/coverage.txt). C1-scenes ready for correction at $28A8 and $2A2E with no new classification. C1-returns blocked after stack, split-vector and local tail-call comparison. Seven unknown bytes and per-bank counts unchanged. C1-quiz verified artificially through success, failure and post-quiz progression. Neutral display, Start and shortened timer solved the newspaper, travel and credits tests. No new natural coverage claims. [Toolkit report](toolkit-issues.md), no toolkit issues found.

## Round 2 — disassembly active

Input pass-001 and analysis/redirect/r1/handoff.txt. C1-scenes ready for independent review. Reuse the C1-returns review and C1-quiz experiments.

## Round 2 disassembly, pass-002 — incomplete

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

C1-scenes verified and applied. [Independent check](p2/scenes.py) and [results](p2/scenes.txt) compare the 27 sorted directory offsets against both 30-byte runs and resolve setup words in the effective resource pairs. In [source](../commentary/source/game.asm), ResolveScene selects pair zero $A6BE in [0,1,14,15]. ReadSceneDescriptor at fixed $E935 consumes offsets 1–29, ending with a platform word. Physical $2704–28A7 contains 14 records. Selector $32 already has $CB56, so the extra $9F0F at $28A8–9 is generic data. It repeats a platform value, has no known code edge and ends exactly at the next directory start. Its purpose is unresolved. The final 13 records occupy $28AA–2A2F. Selector $26 ends with $CCFC. CycleAction produces 0, 2 and 4 for DispatchAction at the independent vector base $AA20 (file $2A30), resolving to $B559, $B564 and $B56A. All 138 regions have Static evidence at confidence 1.0. Only regions 56 and 57 changed and 137 and 138 were added. No coverage change or new reachability claim.

Reused [routes](scenarios.json) including edited quiz success and failure, arena, newspaper and credits. Pass-001 sampled 3,661 natural and 3,134 edited opcode starts, union 4,550. [Redirect samples](redirect/r1/coverage.txt) add a separate overlapping set of 3,956 edited starts. C1-quiz remains verified artificially. Natural end-to-end play remains untested. C1-returns remains blocked on [unchanged evidence](redirect/r1/review.md). The corrected fields supply no entry to $12CD1, $16968, $16987, $1C585–7 or $1DACF. Return stubs and spacing remain viable. Reopen with an independent entry or layout constraint. Replaying progression or forcing the seven PCs would not distinguish those roles.

map.validate, map.save and map.export succeeded. Internal state, current export and [pass-002](../maps/pass-002.json) share SHA-256 6ab00596f8221da47d1142e91dda5fa94fcf02f3a7dfe7c5436c9b09e1f27030. [Generated assembly](../generated/pass-002/game.asm) [rebuilt byte-identically](pass-002-verification.json) to 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf. Commentary still references pass-001. [Handoff](p2/handoff.txt). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Physical block|Code|Data including images, text and padding|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|PRG0|0|8192|8192|0|
|PRG1|4031|4161|8192|0|
|PRG2|0|8192|8192|0|
|PRG3|1177|7015|8192|0|
|PRG4|0|8192|8192|0|
|PRG5|19|8173|8192|0|
|PRG6|0|8192|8192|0|
|PRG7|2238|5954|8192|0|
|PRG8|205|7987|8192|0|
|PRG9|4328|3863|8191|1|
|PRG10|0|8192|8192|0|
|PRG11|4672|3518|8190|2|
|PRG12|0|8192|8192|0|
|PRG13|1811|6381|8192|0|
|PRG14|7064|1124|8188|4|
|PRG15|6554|1638|8192|0|
|CHR0|0|8192|8192|0|
|CHR1|0|8192|8192|0|
|CHR2|0|8192|8192|0|
|CHR3|0|8192|8192|0|
|CHR4|0|8192|8192|0|
|CHR5|0|8192|8192|0|
|CHR6|0|8192|8192|0|
|CHR7|0|8192|8192|0|
|CHR8|0|8192|8192|0|
|CHR9|0|8192|8192|0|
|CHR10|0|8192|8192|0|
|CHR11|0|8192|8192|0|
|CHR12|0|8192|8192|0|
|CHR13|0|8192|8192|0|
|CHR14|0|8192|8192|0|
|CHR15|0|8192|8192|0|
|Total|32099|230054|262153|7|

## Round 2 — commentary active

Input pass-002, analysis/p2/handoff.txt. Carry forward pass-001 review, revise scene boundaries and gameplay findings.

## Round 2 — commentary complete

[Handoff](c2/handoff.txt) and [scope](../commentary/progress.md). Reviewed 143 intervals and 731 units. Full byte match to 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf and reading copy refreshed. The seven ambiguous bytes remain unknown. No new structural leads or runtime sessions. No toolkit issues found. Final editorial audit pending.

## Round 2 — redirect active

Current pass-002, analysis/c2/handoff.txt. Check changes against prior rejections. No ready lead carried forward.

## Round 2 — redirect incomplete

[Pass-002 handoff](redirect/r2/handoff.txt), [rejection review](redirect/r2/review.md) and [exact complement](redirect/r2/check.txt). All 262153 classified bytes unchanged. Seven unknown at $12CD1, $16968, $16987, $1C585–7 and $1DACF. Corrected descriptors preserve the callback targets. The new same-bank comparison found mixed entry alignment and no independent $60 spacing convention. C1-returns remains blocked. Zero proposals, zero accepted changes, no ready leads. Reused prior edited progression through credits. No toolkit issues found.

## Round 2 — terminal incomplete after rejection review

ROM classification: 100.00% (262153 / 262160 bytes classified; 7 bytes unknown).

[Coordinator decision and handoff](handoff.md). Input and output pass-002 unchanged. C1-scenes and C1-quiz verified, C1-returns unresolved after both reviews. No ready leads or pending phase work. Internal store and portable map validated. [Final commentary audit](../commentary/audit.json) passed with all 143 regions and 731 units reviewed, byte-identical assembly and fresh reading copy. No toolkit issues found. Scratch measured 192 KiB with 20 GiB available. No archive, cleanup or publication.

## Round 3 disassembly — pass-003 under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user waived structural proof only for the final unknown bytes if at most ten remained. Before edits, the internal state, current map and pass-002 matched. The entire physical complement was exactly seven bytes in five intervals, including the header in file offsets. The exception applies only to those seven bytes. No gameplay, tracing or new structural investigation took place.

|Region|File offset inclusive|PRG bank|CPU alias|Bytes|
|---|---|---:|---|---:|
|139|$12CD1|9|$ACC1|1|
|140|$16968|11|$A958|1|
|141|$16987|11|$A977|1|
|142|$1C585–$1C587|14|$C575–$C577|3|
|143|$1DACF|14|$DABF|1|

map.annotate added five unlabeled Data regions with Manual provenance, confidence 0.0 and unknown meaning. No CPU execution views were added. The 138 Static regions covering 262,153 evidence-backed bytes are unchanged. The map now records 32,099 code and 230,061 non-code bytes including the seven exceptions. C1-returns remains unresolved. Prior review could not distinguish return stubs from spacing. The user decision settles how to represent these bytes without establishing structure, use or reachability. C1-scenes and C1-quiz retain their previous outcomes.

map.validate passed before and after annotation. map.save and map.export succeeded. State, current export and pass-003 share SHA-256 3ac4618b798af08cddd17e33c122593a7a1004c072c90ae95ce887cc43cae3ef. Checkpoint validation passed and the generated rebuild matched all 262,160 bytes of SHA-256 593d549b75636a7bd549627f1539329c7e37fc4a4ea464eff6575f663092acbf. No toolkit issues found. Commentary handoff uses pass-003 with the same ambiguity at all five sites.

[Guarded annotation](p3/apply.py) · [Prior review](redirect/r2/review.md) · [Pass-003](../maps/pass-003.json) · [Verification](pass-003-verification.json) · [Handoff](p3/handoff.txt) · [Toolkit report](toolkit-issues.md)

|Block|Static code|Static non-code|Manual data|Classified|Unknown|
|---|---:|---:|---:|---:|---:|
|Header|0|16|0|16|0|
|PRG0|0|8192|0|8192|0|
|PRG1|4031|4161|0|8192|0|
|PRG2|0|8192|0|8192|0|
|PRG3|1177|7015|0|8192|0|
|PRG4|0|8192|0|8192|0|
|PRG5|19|8173|0|8192|0|
|PRG6|0|8192|0|8192|0|
|PRG7|2238|5954|0|8192|0|
|PRG8|205|7987|0|8192|0|
|PRG9|4328|3863|1|8192|0|
|PRG10|0|8192|0|8192|0|
|PRG11|4672|3518|2|8192|0|
|PRG12|0|8192|0|8192|0|
|PRG13|1811|6381|0|8192|0|
|PRG14|7064|1124|4|8192|0|
|PRG15|6554|1638|0|8192|0|
|CHR0|0|8192|0|8192|0|
|CHR1|0|8192|0|8192|0|
|CHR2|0|8192|0|8192|0|
|CHR3|0|8192|0|8192|0|
|CHR4|0|8192|0|8192|0|
|CHR5|0|8192|0|8192|0|
|CHR6|0|8192|0|8192|0|
|CHR7|0|8192|0|8192|0|
|CHR8|0|8192|0|8192|0|
|CHR9|0|8192|0|8192|0|
|CHR10|0|8192|0|8192|0|
|CHR11|0|8192|0|8192|0|
|CHR12|0|8192|0|8192|0|
|CHR13|0|8192|0|8192|0|
|CHR14|0|8192|0|8192|0|
|CHR15|0|8192|0|8192|0|
|Total|32099|230054|7|262160|0|

## Round 3 commentary and final acceptance

Input and output pass-003. The [commentary handoff](c3/handoff.txt) and [final review](../commentary/editorial-audit.md) cover all 143 regions and 731 units. The five Manual Data intervals have reviewed boundary notes. The [strict audit](../commentary/audit.json) passed, rebuilt the current source byte-for-byte and refreshed the reading copy. No current-source gaps remain. No new leads were consumed or produced. The user exception closes the map without resolving C1-returns. No new redirect research was authorized.

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

See the [retained decision](manual-fallback.md) for the seven exceptions and the [handoff](handoff.md) for the checks. Scratch measured 192 KiB with 16 GiB available. No toolkit issues found. See the [report](toolkit-issues.md). No archive, deletion or publication.
