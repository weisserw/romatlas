# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · Disassembly underway

Input is the initialized empty classification store for SHA-256
70a5fd4daea08f463ef772a5d63fe537d5242077120f1c302972c86c73eea2e5.
No prior checkpoint or leads. Worker disassembly1 owns baseline, gameplay,
classification and verification. Handoff pending in [disassembly-1.md](disassembly-1.md).
ROM classification: 97.72% (256185 / 262160 bytes classified; 5975 bytes unknown).

[State](state.json), [scenarios](scenarios.json), [verification](pass-001-verification.json). Header 16 data and each of CHR 8 KiB banks 0–15 8192 image bytes, no unknowns. Each row below is one PRG physical 8 KiB bank, start at file $10 + index × $2000.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|892|7300|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|1109|3502|4611|3581|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|0|7284|7284|908|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|547|7642|8189|3|
|12|5553|2638|8191|1|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|4132|2578|6710|1482|

[Disassembly handoff](disassembly-1.md) and [evidence](investigation.md) confirm D1-vector, D1-flow and D1-play. No incoming or ready leads. D1-remnant, D1-OAM, D1-tail and D1-return deferred for redirect. pass-001 validated and byte-identical. [No toolkit issues found](toolkit-issues.md).

### Round 1 · Commentary underway

Input pass-001. Full classified backlog pending.

[Commentary handoff](../commentary/progress.md) pass-001 verified byte-identically after 799 entries and 1,562 units. No new leads. Coordinator checked password rejection timing, action script frame triples, dispatch and screen expansion. Rechecked corrected negative zero and 63-byte RAM mirror explanations in the refreshed reading copy.

### Round 1 · Redirect underway

Input pass-001 and [questions](../commentary/uncertainties.md). Investigate five residual intervals and remaining progression opportunities.

[Redirect r1-fragments](redirect/r1-fragments/handoff.md) verified pass-001 identities unchanged. Cross-copy comparison, stacked screen argument parsing and OAM dispatch produced D1-remnant, D1-OAM and D1-tail ready for review (5,973 unknown bytes plus five code corrections). D1-return and file $6EEA unresolved. Artificial final boss encounter extended scenarios. No toolkit issues found.

## Round 2 · Disassembly underway

Input pass-001, [combined leads](leads.json). Retain round 1 commentary for comparison.
ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

860 annotations. {('Data', 'Static'): 84533, ('Code', 'Static'): 22191, ('Code', 'Observed'): 7873, ('Image', 'Static'): 141699, ('Text', 'Static'): 5862, None: 2} Unknowns ['0x6eea', '0x18c51']

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|907|7285|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|4332|3859|8191|1|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|684|7508|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|550|7642|8192|0|
|12|5553|2638|8191|1|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|5288|2904|8192|0|

Header 16 Data and 16 CHR banks each 8,192 Image. [Pass-002 handoff](disassembly-2.md) and [investigation](investigation.md) confirm D1-remnant except $6EEA, D1-tail and D1-OAM. D1-return unresolved. 5,973 new static bytes and five corrected call sites. [Byte-identical verification](pass-002-verification.json). No toolkit issues found. Classification incomplete despite rounding.

### Round 2 · Commentary underway

Input pass-002. Preserve pass-001 review and update changed source and dependencies.

[Commentary](../commentary/progress.md) completed against pass-002. 792 carried and 70 changed or dependent reviews, 1,815 units, fresh byte-identical verification. Coordinator checked OldDecodeScreen, OldLoopToken, OldQuantize and CopyRecordMenu including escape termination, frame limits, bypassed selector and record stride. No new leads.

### Round 2 · Redirect underway

Input pass-002. Reassess residuals $6EEA and $18C51 with updated commentary and prior rejection scope.

### Terminal handoff · pass-002 · classification incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Redirect 2](redirect/r2-adjacency/handoff.md) revisited D1-remnant and D1-return with relocated helper spacing and a comparison of all aligned JMP/RTS pairs. No ready leads produced or outstanding in [lead history](leads.json). Coordinator reproduced [results](redirect/r2-adjacency/results.txt) and checked primary instructions, word hits, branches and dispatch tables. File $6EEA could be the end of a displaced helper or a clipped operand. The extra 76 bytes before the merge and different index handling defeat exact alignment. File $18C51 follows a transfer whose target already returns. All nine classified counterparts have bypass branches. Unlike OldUnusedMiddle no independent field operation identifies this spare byte. Neither has a convincing non-code pattern. This judgment concerns structure, independent of natural reachability. No concrete discriminating next method remains. Reopen for a supported matching predecessor, spare-return template or entry.

[Gameplay evidence](scenarios.json) includes artificial chapter transitions, final encounter and ending. Natural victory unverified. Observed code accounts for 7,873 bytes. [Checkpoint](../maps/pass-002.json), current export, state and commentary baseline agree at SHA-256 baed61d285c0e3433ec638899f19252e54ea344d66db8e0edc8477b1879c1216. Both store and map validations passed. [Checkpoint rebuild](pass-002-verification.json) and [final commentary audit](../commentary/audit.json) passed byte-identically. [Editorial checks](../commentary/editorial-audit.md) cover current source with 862 scaffold regions and 1,815 units reviewed. [Reading copy](../commentary/reading-after.asm) refreshed. [No toolkit issues found](toolkit-issues.md). Disk 19 GiB free, scratch 115 MiB. [Document selection](../archive-options.json) retains additional handoffs and plans, excluding superseded copies of generated instructions. No archive, cleanup or publication performed.

## Round 3 disassembly · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's exact two-byte exception. Evidence independently supports 262,158 bytes. Two bytes remain structurally ambiguous. The user authorized generic Data of unknown meaning with Manual provenance only for the physical complement `[[28394,1],[101457,1]]` (decimal file offset and length, including header). Loaded pass-002 via map.load. Both analysis.unknown and the complement of all 860 map.get regions agreed with independent sorted interval checks on the saved store, export and [prior checkpoint](../maps/pass-002.json). Exactly two bytes met the ten-byte limit. map.annotate added only these unlabeled regions with confidence 0 and no execution views. All prior annotations compare equal.

* ID 864, [$6EEA,$6EEB), PRG 3, $AEDA [2,3,14,15] or conditional $EEDA [*,*,2,3]. D1-remnant retains its earlier verified scope. The 76-byte spacing difference and changed register contract leave a displaced return and a clipped operand plausible.
* ID 865, [$18C51,$18C52), PRG 12, $8C41 [12,13,14,15]. D1-return remains unproved. JMP $8E11 bypasses this byte and all nine comparable classified returns have bypass branches into them. Spare return and data both fit.

Reused [rejection review](redirect/r2-adjacency/handoff.md), [lead history](leads.json) and [scenarios](scenarios.json) through artificial final encounter and ending. No ready leads, new play or new reachability claims. Natural victory unverified. Revisit only with independent predecessor, template or entry evidence.

862 regions cover 30,064 Code (22,191 Static and 7,873 Observed including artificial scenarios), 84,535 Data (84,533 Static plus two Manual), 141,699 Image and 5,862 Text. The header is 16 Data and CHR banks 0–15 each have 8,192 Image bytes, all Static. Other classified includes the exceptions in PRG 3 and 12.

|PRG|Code|Other classified|Classified|Unknown|
|---|---:|---:|---:|---:|
|0|907|7285|8192|0|
|1|9|8183|8192|0|
|2|1763|6429|8192|0|
|3|4332|3860|8192|0|
|4|1448|6744|8192|0|
|5|9|8183|8192|0|
|6|0|8192|8192|0|
|7|9|8183|8192|0|
|8|684|7508|8192|0|
|9|9|8183|8192|0|
|10|0|8192|8192|0|
|11|550|7642|8192|0|
|12|5553|2639|8192|0|
|13|4112|4080|8192|0|
|14|5391|2801|8192|0|
|15|5288|2904|8192|0|

Store validation passed before and after annotation. [State](state.json), [export](../maps/current.json) and [validated checkpoint](../maps/pass-003.json) match SHA-256 e364a659edf254736e79fce5a3058c5044c9e6f46bcd6db525e479c90101e228. [Generated assembly](../generated/pass-003/game.asm) [rebuilt byte-identically](pass-003-verification.json) to unchanged input 70a5fd4daea08f463ef772a5d63fe537d5242077120f1c302972c86c73eea2e5. Carry the two uncertainties into commentary. [No toolkit issues found](toolkit-issues.md). Free 19 GiB and scratch 115 MiB.

[Round 3 disassembly handoff](disassembly-3.md)

[Round 3 commentary and final editorial handoff](../commentary/progress.md) · pass-003. All 862 regions and 1,815 units reviewed. Byte-identical audit passed and reading copy refreshed. Two Manual exceptions remain structurally unresolved.

[Round 3 terminal redirect](redirect/r3-closure/handoff.md) · pass-003. Zero unknown bytes, two ambiguous Manual Data exceptions, no ready leads.

### Coordinator acceptance · round 3 · pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The [map](../maps/current.json) covers every byte under the authorized exception. Structural evidence supports 262,158 bytes. Only decimal [[28394,1],[101457,1]] are Manual Data of unknown meaning. Their [prior ambiguities](disassembly-3.md) remain. Comparison against pass-002 confirmed all 860 previous annotations unchanged. Store and portable map validation passed. The [checkpoint rebuild](pass-003-verification.json) and independent rerun of the [strict editorial audit](../commentary/audit.json) matched the input exactly.

Commentary and redirect both entered and left on pass-003, with no ready leads consumed or produced. D1-remnant, D1-OAM and D1-tail retain their verified scopes and D1-return remains unproved. Checked the [reading copy](../commentary/reading-after.asm) for escaped FF termination, 64 attribute shadow writes, loop restart frames and zero-limit wrap, sign-magnitude steps including negative zero, and the clarified TestPlayerSide equality branch. All 862 inventory entries match map identities, kinds and bounds. No pending reviews. Observed coverage includes artificial scenarios. Natural victory remains unverified.

[Archive options](../archive-options.json) retain the fallback record, verified game profile and 13 additional documents. Only six historical instruction copies are marked for omission. All 29 Markdown paths accounted for under the archive script's selection rules. No archive, cleanup or publication performed. [No toolkit issues found](toolkit-issues.md). Disk free 19 GiB, scratch 115 MiB.
