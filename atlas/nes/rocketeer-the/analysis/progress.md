# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Input is the initialized state with no checkpoint or leads. Baseline pending.

Baseline verified byte-identical (maps/baseline.json SHA256 9e393258981906de32ae892ac43253550bfb997c22a5d90dfc507d6b536b171f). Initialized empty map loaded. NES MMC1. Title confirmed in [frame 824](pass1/m2.png). Vector discovery [disc.py](pass1/disc.py) under reset and post-switch contexts produced 83 candidates without diagnostics. The first long 130-frame traced request timed out at 120 s and was discarded. Replay with untraced traversal and selected short aggregate traces instead. See pass1/reset.cov.

Natural play reached stage 0, Continue chapter-code screen and the menu. Using the chapter script cursor at $0618 from the m6 snapshot exposed stages 3, 4, 8, 10, 13, 14, 17, 20 including the aircraft encounter. Stage 20 transition to the ending succeeds after setting $065E=1 and clearing $07ED. See pass1/stages.log, boss.log, finish.log and [epilogue](pass1/final8.png). Aggregate contextual evidence in pass1/*.cov, no aggregate drops. Inspected bounded dispatch tables for audio, actors and scenes. A second pair of scene pointers is selected via $BB/$BD after masking the high bit. Data checks include scene graphics nibble expansion and banked stage descriptor references (pass1/pack.py).

## Pass 001 · classification incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Internal state](state.json), [frozen map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [verification](pass-001-verification.json). map.validate passed. Checkpoint pass-001 validated and rebuilt byte-identical, SHA-256 af9cc1eec0cc7f05979228f58ea8866715fe7267604143518aab41e5d96bf6f7. Map SHA-256 8a6127ee01b7a52bd5161321edfb4a1916d24460c8f4b5de32995a5443b6dc0b. 35,282 code, 106,972 other data, 116,465 image and 3,439 text bytes. All 1,037 regions carry evidence, 185 labels. Commentary and editorial review pending. No input lead IDs. [Toolkit issues](toolkit-issues.md) · no toolkit issues found.

Only unknowns (physical, inclusive) are $38010 and $3E5E4. Bank pair 28/29 starts with EA immediately before the JMP table at $8001. Other switched banks begin FF before their own $8001 content. The shared one-byte reservation supports an alignment hypothesis but EA also falls through into a valid entry as NOP and no caller or consumer distinguishes the roles. Fixed $E5D4 is 60 after an unconditional jump to $E654 and before $E5D5. No discovered inbound edge, table or coherent separate contract for a return stub. Redirect can compare bank-front layout and check address-taking and analogous tail-merged routines. Neither isolated opcode nor lack of execution settles these.
 
[Routes and evidence](scenarios.json), [gameplay notes](gameplay.md), [candidate builder](pass1/build.py) and [CFG](pass1/graph.py). Execution is separate. 3284 distinct physical ROM opcode starts across saved windows, 1836 in unmodified routes. The map records 3257 observed starts at freeze. Later credits captures can also intersect Static regions. Trace detail omitted by design, no aggregate drops. RAM trampoline fetches excluded. [Coverage](pass1/coverage.json) lists physical ROM starts and incremental gains per trace in comparison order.

|8 KiB PRG |Code|Data incl. image and text|Classified|Unknown|
|---|---:|---:|---:|---:|
|Header|0|16|16|0|
|0|925|7267|8192|0|
|1|122|8070|8192|0|
|2|0|8192|8192|0|
|3|122|8070|8192|0|
|4|0|8192|8192|0|
|5|122|8070|8192|0|
|6|0|8192|8192|0|
|7|122|8070|8192|0|
|8|0|8192|8192|0|
|9|122|8070|8192|0|
|10|0|8192|8192|0|
|11|122|8070|8192|0|
|12|0|8192|8192|0|
|13|122|8070|8192|0|
|14|0|8192|8192|0|
|15|122|8070|8192|0|
|16|0|8192|8192|0|
|17|122|8070|8192|0|
|18|0|8192|8192|0|
|19|122|8070|8192|0|
|20|0|8192|8192|0|
|21|122|8070|8192|0|
|22|0|8192|8192|0|
|23|122|8070|8192|0|
|24|0|8192|8192|0|
|25|122|8070|8192|0|
|26|2654|5538|8192|0|
|27|5803|2389|8192|0|
|28|7616|575|8191|1|
|29|7560|632|8192|0|
|30|2475|5717|8192|0|
|31|6663|1528|8191|1|

See [investigation ledger](investigation.md) for dispatch bounds, mirror evidence, static-only entry contracts and data checks. Artificial ending progression reached [credits](pass1/roll6.png). New post-freeze observations added 27 known code starts. Commentary should use the full current source, including static-only code. Redirect should inspect the bank lead and lone return hypotheses above. No prior lead IDs to update.

## Round 1 · commentary active

Input pass-001. No lead IDs consumed or produced. Two physical bytes unresolved, pending redirect after full readability.

[Commentary handoff](../commentary/progress.md) on unchanged pass-001 reviewed 1,039 entries, 1,349 units. [Verified](../commentary/verification.json) byte-identical, reading copy refreshed, editorial acceptance pending. No formal lead IDs. Actor dispatch and nibble decoder sampled against source.

## Round 1 · redirect active

Input pass-001 and [questions](../commentary/uncertainties.md). Investigate both residuals and review premises before a terminal decision.

## Round 1 · redirect incomplete

[Review and exact ledger](redirect/r1-boundaries/review.md) on unchanged pass-001. No proposed or newly accepted bytes. [Leads](leads.json) r1-actor-prefix ($38010) and r1-fade-return ($3E5E4) blocked, none ready. 262,158 of 262,160 classified. Two [flight routes](scenarios.json) confirmed with artificial fuel. No promising continuation identified. Coordinator rejection review pending.

## Round 1 · coordinator rejection review and final acceptance

Accepted [redirect review](redirect/r1-boundaries/review.md) on unchanged pass-001. Inspected check.py/log, domains.py/log, double.log and the jump interface and palette source. No input leads. r1-actor-prefix and r1-fade-return remain blocked as individual hypotheses, no ready leads. The $8001 convention establishes the seven-entry interface. All 14 FF examples have resource origins absent from pair 14, so they do not distinguish a different EA spacer from a NOP with the same downstream contract. Patched flight enters at $8001. At $E5D4 neither palette exit needs the byte because $E654 returns via $E65C. Five comparable returns have separate incoming branches. That difference defeats the shared-return analogy alone and cannot establish data. Neither byte has a repeated non-code pattern or separate static contract like accepted data or handlers. No narrower subinterval, revised discriminator or untried promising route remains. Structural outcome terminal incomplete, final editorial acceptance in progress.

## Round 1 · terminal handoff · ROM incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. Final checkpoint [pass-001](pass-001-verification.json) is unchanged. The coordinator confirmed disjoint evidence-bearing ranges, leaving only $38010 and $3E5E4. See [rejection review](redirect/r1-boundaries/review.md) and [lead history](leads.json). The named hypotheses need new discriminating evidence before reopening. No active phase or ready lead remains.

Store and NES map validation passed. Current state, export, checkpoint map and frozen commentary inputs match. [Final editorial audit](../commentary/audit.json) passed 1,039 inventory entries and 1,349 units, byte-identical to the input. Source hashes and [reading copy](../commentary/reading-after.asm) checked after final edits. See [commentary](../commentary/progress.md), [editorial decisions](../commentary/editorial-audit.md), [uncertainties](../commentary/uncertainties.md) and [scenarios](scenarios.json). Execution coverage is partial. No toolkit issues found in the [report](toolkit-issues.md).

[Archive options](../archive-options.json) preserve the redirect plan and review in addition to default documents. The intermediate pass1/summary.md is reproduced verbatim above. All additional Markdown accounted for. No archive, cleanup or publication performed.

## Round 2 · disassembly · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user's batch exception authorizes generic Data with unknown meaning only for the verified physical complement of pass-001, decimal offset and length `[[229392,1],[255460,1]]`. The state, current export and previous checkpoint agreed before editing. Both gaps together were 2 bytes, within the 10-byte limit. Each received one map.annotate entry with Manual provenance, confidence 0, no label and no execution view.

- Physical $38010 (229392, length 1), PRG 28 at $8000 with slots [28,29,30,31]. r1-actor-prefix remains blocked. Calls begin at $8001 and the fourteen FF examples have resource descriptors absent here. EA may be a spacer or NOP.
- Physical $3E5E4 (255460, length 1), PRG 31 at $E5D4 with slots [unknown,unknown,30,31]. r1-fade-return remains blocked. Both exits already return through $E654 and $E65C. Five comparable returns have inbound branches absent here. A separate RTS or residual byte remains possible.

[Prior review](redirect/r1-boundaries/review.md) and [leads](leads.json) retained without new experiments. Counts include 262158 evidence-backed bytes (254871 Static and 7287 Observed), 2 manual fallback bytes and 0 unknown bytes. Structural proof remains unresolved for both exceptions. Execution coverage remains partial.

All 1037 previous annotations were preserved. All 1039 current regions carry evidence or a manual rationale. Internal and exported NES map validation passed. State, export and [checkpoint map](../maps/pass-002.json) match. [Rebuild](pass-002-verification.json) verified byte-identical to the unchanged input. No toolkit issues found in the [report](toolkit-issues.md).

[Retained conclusions and bank counts](manual-fallback.md). Pass-002 is ready for commentary under the authorized exception.

### Physical PRG counts

Data includes Image, Text and the Manual subset. The separate 16-byte header is Static Data.

|8 KiB bank|Code|Data|Manual subset|Unknown|
|---|---:|---:|---:|---:|
|0|925|7267|0|0|
|1|122|8070|0|0|
|2|0|8192|0|0|
|3|122|8070|0|0|
|4|0|8192|0|0|
|5|122|8070|0|0|
|6|0|8192|0|0|
|7|122|8070|0|0|
|8|0|8192|0|0|
|9|122|8070|0|0|
|10|0|8192|0|0|
|11|122|8070|0|0|
|12|0|8192|0|0|
|13|122|8070|0|0|
|14|0|8192|0|0|
|15|122|8070|0|0|
|16|0|8192|0|0|
|17|122|8070|0|0|
|18|0|8192|0|0|
|19|122|8070|0|0|
|20|0|8192|0|0|
|21|122|8070|0|0|
|22|0|8192|0|0|
|23|122|8070|0|0|
|24|0|8192|0|0|
|25|122|8070|0|0|
|26|2654|5538|0|0|
|27|5803|2389|0|0|
|28|7616|576|1|0|
|29|7560|632|0|0|
|30|2475|5717|0|0|
|31|6663|1529|1|0|

## Round 2 · commentary active

Input pass-002. The coordinator checked all 1037 prior annotations for exact equality, the two Manual additions for disjoint full coverage and the checkpoint image against the original. No new lead IDs. Reconcile the two former Unknown inventory entries and retain the prior review.

[Commentary handoff](../commentary/progress.md) on unchanged pass-002. No leads consumed or produced. All 1,039 regions and 1,349 units reviewed, [strict audit](../commentary/audit.json) passed with byte-identical rebuild. Coordinator confirmed the two changed notes, complete inventory against the map, current source hashes and refreshed reading copy.

## Round 2 · redirect closure active

Input pass-002. Review closure only under the user's exception. No new research authorized.

### Round 2 · redirect closed

Input and output remain [pass-002](../maps/pass-002.json). Its SHA-256 matches the [byte-identical rebuild record](pass-002-verification.json). Checked contiguous coverage of all 262,160 bytes with zero Unknown bytes. The [commentary handoff](../commentary/progress.md) reports no deferred ranges. The [ledger](leads.json) has zero ready leads. None added, consumed or updated.

The [round 1 rejection review](redirect/r1-boundaries/review.md) stands unchanged. Both leads remain blocked on structural evidence. Under the [Manual Data exception](manual-fallback.md), region 1038 at $38010 (`r1-actor-prefix`) could be a spacer or NOP, and region 1039 at $3E5E4 (`r1-fade-return`) could be a separate RTS or residue. Neither classification establishes execution. No new investigation or map changes.

## Round 2 · terminal coordinator handoff · pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Map coverage is complete under the user-authorized batch exception. Structural evidence covers 262,158 bytes. The remaining 2 are [Manual Data of unknown meaning](manual-fallback.md) at physical offsets 229392 and 255460, one byte each. The earlier rejection review stands. Execution coverage is partial. No active phase or ready lead remains.

The saved store and [NES map](../maps/current.json) validated and match [pass-002](pass-002-verification.json). The coordinator compared the checkpoint image directly with the input and reran the [strict editorial audit](../commentary/audit.json) after redirect. Both rebuilds were byte-identical. All 1,037 prior inventory entries are unchanged and the two replacements agree with the map. The [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [editorial handoff](../commentary/progress.md) are current. No toolkit issues found in the [report](toolkit-issues.md).

Checked the archive.py selection rules against all 20 Markdown files in analysis and commentary. [Archive options](../archive-options.json) retain the fallback, redirect records and prior editorial handoffs. Only the duplicated pass summary and three identical historical instruction files are listed for omission. The NES profile was preserved and checked against [gameplay sources](gameplay.md). Ready for archive. No archive, cleanup or publication performed.
