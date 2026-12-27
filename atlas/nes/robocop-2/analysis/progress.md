# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Fresh workspace, input SHA-256 as in workspace.json. No prior checkpoint or lead. Baseline pending. Disk 21 GiB free, scratch absent.

### Baseline and first routes
inspect and baseline succeeded, generated/baseline byte-identical (analysis/baseline-verification.json). Static discovery from reset $FF64, IRQ $FE76 and NMI $FE4B in [0,1,14,15] plus local flow inspection. Continue selection and $59 stage RAM confirmed. River Rouge and final boss reached, see analysis/r1. Scratch under 50 KiB, 21 GiB free.

### R1 disassembly checkpoint pass-001 — incomplete
Evidence, flow contracts and unresolved R1-RTS / R1-reset questions in analysis/investigation.md. No incoming lead IDs. All regions Static, reachability separately sampled. Physical unknowns 0xD0DF, 0x10434, 0x15E2B and 0x1DF1A–0x1DF1F inclusive. No full editorial review yet. River Rouge naturally, stages 7/10/12, three boss phases, ending/credits and two special screens artificially. analysis/scenarios.json and analysis/r1 contain routes, contexts and captures. Aggregates lost zero keys, detail capacity zero intentionally drops individual events. Execution sampled across 4,208 unique physical opcode starts spanning 9,394 bytes. Of these, 1,699 starts spanning 3,720 bytes on the unpatched route. Remaining gains in replay order below are newly sampled instruction bytes, not classification gains.

Internal analysis/state.json validated, maps/current.json exported. maps/pass-001.json SHA-256 d0d3b9c1c2215a0454058433c30a2953e22aaf0e1cebadd56fed154b085fbcae. generated/pass-001 verified byte-identical, analysis/pass-001-verification.json and baseline-verification.json both ok. Input SHA-256 unchanged. Disk 21 GiB free, scratch below 64 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

238 of 238 regions carry structural evidence. Code 47967, data including images/header/text 214184.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5246|2945|8191|1|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6647|8191|1|
|PRG 9|150|8042|8192|0|
|PRG 10|2588|5603|8191|1|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6094|2092|8186|6|
|PRG 15|4899|3293|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

Sample, cumulative starts within route, new starts, new bytes (r1/report.py)
~~~
river 1699 1699 3720
boss 1766 908 2069
phase2 1937 50 119
phase3 2110 61 132
end 2154 5 12
post 2170 9 19
seven 2413 1136 2497
ten 1128 61 144
twelve 1207 62 147
range 415 31 65
face 415 0 0
target 759 186 470
4208 9394
~~~

## Round 1 — commentary active

Input pass-001, 238 classified regions. No ready leads consumed. R1-RTS and R1-reset reserved for redirect. Classification reported to user.

### Round 1 commentary handoff
Reviewed all 238 classified regions and four unknown spans across pass-001. See ../commentary/progress.md, ../commentary/uncertainties.md and ../commentary/review.json. Byte-identical verification succeeded and the reading copy is current. No pending classified readability gaps. Redirect retains R1-RTS and R1-reset for the nine unknown bytes. No toolkit issues found. Final audit pending.

## Round 1 — redirect active

Input pass-001 and verified round 1 commentary. Investigate R1-RTS and R1-reset. Disk 21 GiB free, scratch 48 KiB.

### Round 1 redirect handoff
Pass-001 and verified R1 commentary. [r1-boundaries](redirect/r1-boundaries/review.md) compared mapper contracts, split and indirect targets, shared fall and HUD sequences, branch and stack behavior. Ready R1-reset (6), R1-RTS-roof (1), R1-RTS-hud (1 lower confidence). R1-RTS-sound blocked (1), no anchored double return. [Lead file](leads.json). Accepted 0 in redirect. Unchanged internal counts 47,967 code, 214,184 data and 9 unknown at D0DF, 10434, 15E2B, 1DF1A–1DF1F. Stage, bonus, boss and ending evidence reused. No new trace or rebuild. Prior verification remains current. Disassembly should independently test the three proposals before commentary. Disk 21 GiB free, scratch 48 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 — disassembly active

Input pass-001. Independent review of R1-reset, R1-RTS-roof and R1-RTS-hud. Retain R1-RTS-sound unless independently resolved.

### Round 2 disassembly — pass-002 incomplete

Restored pass-001 via map.load. Independent bank-aware decode, fixed and switched source inspection, [physical comparisons](r2/checks.txt) from [verify.py](r2/verify.py) and [prior boundary tests](redirect/r1-boundaries/review.md). All offsets in hex include header. No entries to the additions established. Confidence describes structural inference only.

* R1-reset verified, 1DF1A–1DF1F at $DF0A [*,*,14,15]. Vector bytes 64 FF at 2000C point to the stack-resetting boot code at 1FF74. MMC1 implementation mmc1.rs lines 167–219 and 272–276 confirms STA $FC20 with A high bit set clears even partial serial state and preserves that view for JMP ($FFFC). With bit clear it shifts or commits the PRG selection and need not align boot writes. The search RTS and fade STX delimit two cooperating instructions, stronger than arbitrary data before the jump. No claim a caller delivers A.
* R1-RTS-roof verified, D0DF at $90CF [6,7,14,15]. The strike jumps away after a meter decrement. An independently targeted fall entry at D0E0 repeats the 15-byte opening following BMI-target returns 1216 and 55AE. The homologous event tails and matching terminal JMP / RTS junction support a retained return even without those extra throwing paths. Centrum at 927F omits one, so this is no mandatory marker.
* R1-RTS-hud verified at lower confidence, 15E2B at $9E1B [10,11,14,15]. The JSR-entered HUD supplies the frame. Reserve sets the digit fields and X=$31 then skips one byte to the writer ending in RTS at 15EC8. Among eleven transfers to this writer, the fight meter at 16812 has the matching four-byte call-and-return form with an independent branch to 16815. Other tail calls lack a return. A one-byte alignment pad would align the helper to four bytes, but multi-called routines here start at all four residues and even direct jumps to the immediately following instruction exist. The exact shared return slot and queue contract favor redundant code. No substitution history assumed.
* R1-RTS-sound remains blocked, 10434 at $8424 [8,9,14,15]. Preserved prior result without retry. Phase dispatch bounded below this byte. The BEQ following zero load/store bypasses even the first RTS. Neither the actor template nor the HUD call slot applies to consecutive returns. No discriminating comparator, consumer or non-code pattern. Reopen on independent evidence for this junction. No unchanged retries recommended for any lead.

Connected targets and continuations already classified. Reused [routes](scenarios.json) including stage 12, special stage 24, three boss phases and credits. No new selection hypothesis behind terminal transfers warrants replay or RAM edits. Execution sample unchanged at 4,208 physical opcode starts covering 9,394 bytes, including 1,699 starts covering 3,720 bytes naturally. Additions Static only. Commentary should refresh all current source including the three new intervals and retain the sound uncertainty for redirect.

[Applied annotations](r2/apply.py), map.validate ok, state saved and current map exported. [Checkpoint](../maps/pass-002.json) SHA-256 079f95ec24a1f5117a3522dc82b2f11d38138fc6ec2c6af8db2640f747c57738. [Verification](pass-002-verification.json) succeeded byte-identically for generated/pass-002. Input SHA-256 unchanged. Disk 21 GiB free, scratch 48 KiB. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

241 of 241 regions annotated. Code 47975, data 214184.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5247|2945|8192|0|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6647|8191|1|
|PRG 9|150|8042|8192|0|
|PRG 10|2589|5603|8192|0|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6100|2092|8192|0|
|PRG 15|4899|3293|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

## Round 2 — commentary active

Input pass-002, carry pass-001 review with dependencies. Three intervals cover eight newly classified bytes. R1-RTS-sound unresolved.

### Round 2 commentary handoff

Pass-002 preserved as frozen input, prior commentary in round-1/commentary. All 242 entries and 949 units reviewed, byte-identical verify and reading refresh successful. See ../commentary/progress.md. No new leads.

## Round 2 — redirect active

Input pass-002 and verified round 2 commentary. Reassess R1-RTS-sound under the accepted evidence standard.

### Round 2 redirect handoff — incomplete

Pass-002 unchanged. [Rejection review](redirect/r2-envelope/review.md) and [driver comparison](redirect/r2-envelope/comparison.txt) update R1-RTS-sound. Both attack and release branch to advance followed by a single RTS slot, supporting $8423 only. No discriminator for CPU $8424 [8,9,14,15], physical 0x10434, sole unknown. 262159/262160 classified. Zero proposed or added, no ready leads. Recorded milestones visited, no replay warranted. Byte-identical verification and full current-source commentary unchanged, final editorial audit pending. No toolkit issues. Disk 21 GiB free, scratch 48 KiB.

## Terminal handoff — classification incomplete, pass-002

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

47,975 code and 214,184 other classified bytes. See pass-002 bank counts above. The percentage rounds upward. Only physical 0x10434 (PRG 8, CPU $8424 with banks 8,9,14,15) remains unknown. Execution sampling stays separate at 9,394 instruction bytes including artificial routes. The [scenario record](scenarios.json) includes the final battles and credits.

I reproduced the [driver comparison](redirect/r2-envelope/comparison.txt) and checked the [review](redirect/r2-envelope/review.md) against the source, [reference results](redirect/r1-boundaries/results.txt) and [accepted comparisons](r2/checks.txt). Attack and release each have a branch to $83F5 followed by one return slot. Five branches establish the attack slot. The analogous release slot ends at $8423. No second slot is implied by this pattern or by the direct reset call to $8425. The clamp skips both bytes, which cannot establish data. The table's largest possible read index of six cannot reach index $68. This rules out that consumer only. The anchored roof and HUD counterparts differ from this isolated second $60. Neither a redundant instruction nor a spacer has a discriminating structural constraint. No useful changed test survives. Reopen R1-RTS-sound on a second-slot comparator or computed consumer. No ready [leads](leads.json), technical blocker or pending phase. This concludes the workflow under the terminal incomplete rule.

Current state, [map](../maps/current.json), [checkpoint](../maps/pass-002.json) and commentary baseline SHA-256 079f95ec24a1f5117a3522dc82b2f11d38138fc6ec2c6af8db2640f747c57738. Store and map validation passed. [Checkpoint verification](pass-002-verification.json) and [final audit](../commentary/audit.json) both byte-identical. All 242 entries and 949 units reviewed, [reading copy](../commentary/reading-after.asm) refreshed. See [editorial findings](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md). [No toolkit issues found](toolkit-issues.md). Disk 21 GiB free, scratch 48 KiB. [Archive options](../archive-options.json) retain both redirect plans and reviews plus the previous commentary handoff and uncertainties. Only superseded copies of workflow instructions are omitted. No archive or publication performed.

## Round 3 disassembly handoff — pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user authorized a batch exception to structural proof for the exact pass-002 remainder. After map.load, map.get confirmed [[66612,1]] as the entire physical complement, one byte within the ten-byte limit. Region 242 covers [0x10434,0x10435), PRG 8, CPU $8424 with effective banks [8,9,14,15]. Applied map.annotate as unlabeled Data with Manual provenance, confidence 0 and unknown meaning. Of the 262160 bytes, 262159 retain structural evidence and one relies solely on authorization. All 241 previous regions are unchanged. All 242 regions have annotations. Totals are 47975 code and 214185 data.

R1-RTS-sound remains unproved. The [prior review](redirect/r2-envelope/review.md) supports a return at $8423 only. A redundant return and a spacer remain possible at $8424. No reachability claim, new research or replay. [Execution sampling](scenarios.json) remains 9394 bytes including artificial routes, 3720 naturally.

Internal and exported maps validated. Saved state, [current map](../maps/current.json) and [checkpoint](../maps/pass-003.json) share SHA-256 5c16d627be13667b15350ab5bcaa5ce46cc84b10279a6feb271e3448526a75cc. [Fresh verification](pass-003-verification.json) rebuilt generated/pass-003 byte-identically. Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Disk 21 GiB free and scratch 48 KiB before and after. Classification complete under the exception. Hand off pass-003 for current-source commentary and editorial verification. Preserve the uncertainty in the reading copy.

|Physical bank|Code|Data|Classified|Unknown|
|---|---:|---:|---:|---:|
|iNES header|0|16|16|0|
|PRG 0|5524|2668|8192|0|
|PRG 1|150|8042|8192|0|
|PRG 2|6683|1509|8192|0|
|PRG 3|460|7732|8192|0|
|PRG 4|5893|2299|8192|0|
|PRG 5|150|8042|8192|0|
|PRG 6|5247|2945|8192|0|
|PRG 7|150|8042|8192|0|
|PRG 8|1544|6648|8192|0|
|PRG 9|150|8042|8192|0|
|PRG 10|2589|5603|8192|0|
|PRG 11|4424|3768|8192|0|
|PRG 12|563|7629|8192|0|
|PRG 13|3449|4743|8192|0|
|PRG 14|6100|2092|8192|0|
|PRG 15|4899|3293|8192|0|
|CHR 0|0|8192|8192|0|
|CHR 1|0|8192|8192|0|
|CHR 2|0|8192|8192|0|
|CHR 3|0|8192|8192|0|
|CHR 4|0|8192|8192|0|
|CHR 5|0|8192|8192|0|
|CHR 6|0|8192|8192|0|
|CHR 7|0|8192|8192|0|
|CHR 8|0|8192|8192|0|
|CHR 9|0|8192|8192|0|
|CHR 10|0|8192|8192|0|
|CHR 11|0|8192|8192|0|
|CHR 12|0|8192|8192|0|
|CHR 13|0|8192|8192|0|
|CHR 14|0|8192|8192|0|
|CHR 15|0|8192|8192|0|

## Round 3 commentary handoff — pass-003

[Complete current-source review](../commentary/progress.md) covers all 242 entries and 949 units. Preserved [round 2](round-2/commentary) before preparation. The envelope comments explain dispatch and the unresolved second $60 at 0x10434. Classification is 262160/262160 by exception, with no new structural or execution evidence. No deferred ranges or new leads. [Fresh verify](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed. Ready for redirect. Editorial acceptance remains pending.

## Round 3 redirect handoff — pass-003

Sorted [state](state.json) regions cover [0,262160) without gaps or overlaps. Complement [] and 262160/262160 classified. All 241 pass-002 regions match. The sole addition at 0x10434 (PRG 8, CPU $8424 with banks [8,9,14,15]) is generic Manual Data by user exception, confidence 0. The [prior review](redirect/r2-envelope/review.md) anchors a return only at $8423 and excludes the phase table as a reader of $8424. A redundant return and a spacer remain possible. Meaning and reachability remain unresolved.

[Leads](leads.json) show three verified, R1-RTS-sound blocked pending independent evidence for a second return slot or a computed consumer, and zero ready. No research or replay resumed. State, current map and checkpoint hashes agree. Both [checkpoint](pass-003-verification.json) and [commentary](../commentary/verification.json) byte-identical results match the current map and source hashes respectively. Redirect closed for final editorial review.

## Round 3 terminal handoff — pass-003 accepted under the user exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Structural evidence covers 262159 bytes, including 47975 code and 214184 other bytes. Only [[66612,1]] depends on the user's explicit batch authorization for Manual Data. The second $60 remains ambiguous between a redundant return and a spacer. Neither its meaning nor its execution is established. R1-RTS-sound remains unresolved with no actionable lead. See [investigation](investigation.md), [review](redirect/r2-envelope/review.md) and [scenarios](scenarios.json). No new execution was claimed.

[State](state.json), [portable map](../maps/current.json), [checkpoint](../maps/pass-003.json) and commentary baseline agree. Both validators passed. The [checkpoint verification](pass-003-verification.json) and [strict editorial audit](../commentary/audit.json) rebuilt byte-identically against the unchanged input. The [editorial review](../commentary/editorial-audit.md) covers 242 entries and 949 units. [Source](../commentary/source/game.asm) and [reading copy](../commentary/reading-after.asm) match the verified revision. No pending phase or review. [No toolkit issues found](toolkit-issues.md).

Checked scripts/archive.py selection rules against all 25 Markdown files. [Options](../archive-options.json) preserve the fallback record, verified game profile, both redirect plans and reviews, and prior commentary findings. Six superseded instruction copies are explicitly omitted. Disk 21 GiB free and scratch 48 KiB. Ready for archive. No archive, cleanup or publication performed.
