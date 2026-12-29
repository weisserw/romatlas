# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly underway

Input is initialized empty state 5db3a3a373ca989574c775304f74a7a211bf22f4521d46b87d9536190135be61. No baseline or incoming leads. Verification pending.

## Round 1 disassembly — verified incomplete

Loaded empty state. No incoming or attempted lead IDs. Baseline [report](baseline-verification.json) byte-identical. Saved and validated [state](state.json), [export](../maps/current.json) and [pass-001 map](../maps/pass-001.json) SHA-256 4371d76e20eed9a7e78d1ff8073f7419fb053f3566d6f4ebff3de75a751b7480. [pass-001 verification](pass-001-verification.json) confirms [assembly](../generated/pass-001/game.asm) byte-identical. No editorial review yet. All 985 regions carry evidence. [Exact residuals](r1/unknown.txt) are inclusive file offsets. [Toolkit report](toolkit-issues.md) has one missing feature NES-001 affecting direct CHR upload code, no confirmed or suspected bugs. Next phase commentary.

ROM classification: 67.70% (177478 / 262160 bytes classified; 84682 bytes unknown).
Code/data/unknown in bytes, bank order. PRG in 8 KiB, CHR in 4 KiB. Header 0/16/0. Total 18193/159285/84682.
PRG 0–7  1217/65/6910, 61/96/8035, 667/16/7509, 151/13/8028, 762/24/7406, 620/178/7394, 1894/8/6290, 1467/38/6687
PRG 8–15  911/8/7273, 1181/0/7011, 6/8186/0, 0/8192/0, 6/8186/0, 0/8192/0, 4683/0/3509, 4567/118/3507
CHR 0–7  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/50/4046
CHR 8–15  0/3019/1077, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 16–23  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 24–31  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
Observed code 11726 static code 6467 labels 57 gaps 235

[Fetch contexts](r1/finalctx.json) contain 5,480 distinct physical ROM starts (3,839 on unedited routes, 1,641 additional with edits), plus 218 RAM starts excluded from ROM coverage. [Scenarios](scenarios.json), [game notes](gameplay.md), [route log](r1/main.jsonl), [flow](r1/flow) and [investigation](investigation.md) retain replay, results, effective banks and structural evidence. Summary counts in trace include artificial distinctions. No aggregate drops. Zero detail capacity intentionally discards individual events. Early all-event trial timed out during frame 28, discarded before new session. Final route completed within budgets. Failed position shortcut and unknown boss spawn setup remain for redirect alongside PRG inline records and callbacks.

## Round 1 — commentary underway

Input pass-001, no leads consumed or produced in disassembly.

[Commentary handoff](../commentary/progress.md) for pass-001 covers all 1220 review entries including gaps. [Verified](../commentary/verification.json) source 6a40765143855739c570615cd7969650879ed59cfda698f80db07265ffad46dc, reading refreshed. No lead IDs changed. Final audit pending.

## Round 1 — redirect underway

Input pass-001 and [commentary questions](../commentary/uncertainties.md), empty lead ledger.

[Redirect r1a](redirect/r1a/handoff.md) completed against unchanged pass-001. Stack parameter decoding, actor and room dispatch, stream bounds, upload analysis and patched boss/victory scenarios produced R1-FLOW, R1-TABLE, R1-STREAM, R1-DATA, R1-CHRDATA ready for independent verification. R1-UPLOAD and R1-TAIL blocked. See [ledger](leads.json).

## Round 2 — disassembly underway

Input pass-001, five ready leads above. No classification credit until checked.

## Round 2 disassembly — verified incomplete

Resumed pass-001. [Evidence and retry rationale](r2/review.md), [lead outcomes](leads.json) and [exact inclusive residuals](r2/unknown.txt). Verified R1-FLOW 42,266, R1-TABLE 8,992, R1-STREAM 7,995, R1-DATA 20,283 and R1-CHRDATA 1,463 bytes. R1-TAIL narrowed by eight additional static bytes to fifteen isolated returns. R1-UPLOAD remains blocked for 3,660 bytes. Added 81,007 classified bytes at confidence 0.95 Static or 1 Observed. [Toolkit issues](toolkit-issues.md) has one missing feature NES-001 blocking direct CHR execution views and no confirmed or suspected bugs.

ROM classification: 98.60% (258485 / 262160 bytes classified; 3675 bytes unknown).
Code/data/unknown in bytes, bank order. PRG in 8 KiB, CHR in 4 KiB. Header 0/16/0. Total 60465/198020/3675.
PRG 0–7  4758/3434/0, 3495/4696/1, 5423/2768/1, 5852/2335/5, 5080/3112/0, 4314/3877/1, 7173/1016/3, 5274/2917/1
PRG 8–15  4753/3438/1, 1664/6528/0, 6/8186/0, 0/8192/0, 6/8186/0, 0/8192/0, 5341/2851/0, 7326/864/2
CHR 0–7  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/1471/2625
CHR 8–15  0/3061/1035, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 16–23  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 24–31  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
Observed code 13093 static code 47372 labels 193 gaps 26

All 2,074 regions annotated with evidence. Original 985 preserved exactly. Saved [contexts](r1/finalctx.json), [boss](redirect/r1a/bossctx.json) and [victory](redirect/r1a/endctx.json) union 6,455 physical ROM fetch starts, 3,839 ordinary and 2,616 additional artificial. Of the latter 636 new starts were mapped Observed and 339 confirm existing Static instructions retained with prior provenance. [Gameplay](scenarios.json) reused across five stages, encounter, ending and congratulatory script. No ordinary completion or separate credits claim.

map.validate, save and export succeeded. [Internal state](state.json), [current](../maps/current.json) and [pass-002](../maps/pass-002.json) share SHA-256 a1ef2f851ea3e0432cb0f6171bdaeecf6a3da4ca29417bc819eff29c6a522a05. [Verification](pass-002-verification.json) confirms byte-identical [assembly](../generated/pass-002/game.asm), ROM hash unchanged. Scratch 420 KiB and 21 GiB free. Next phase full commentary of pass-002. See review for overlapping views A4ED/A4EE and A86E/A86F and proposed paired-epilogue comparison. Prior commentary untouched.

## Round 2 — commentary underway

Input pass-002, prior editorial source on pass-001.

[Round 2 commentary](../commentary/progress.md) complete on pass-002. All 2,100 entries reviewed, including 26 unresolved spans. [Rebuild](../commentary/verification.json) byte-identical with edited source 52702acc7950c5c49b819901a25b6abc22babb2ae0c68d5084fdeeea87ef8cfc. [Reading copy](../commentary/reading-after.asm) refreshed. [Questions](../commentary/uncertainties.md) cover R1-TAIL and R1-UPLOAD. Prior directory preserved under round-1. No change to leads, classification or final audit status.

[Handoff](../commentary/progress.md) on unchanged pass-002 covers 2100 entries, verified source 52702acc7950c5c49b819901a25b6abc22babb2ae0c68d5084fdeeea87ef8cfc, reading refreshed, no lead changes. Retained prior work under round-1/commentary.

## Round 2 — redirect underway

Input pass-002 and [open questions](../commentary/uncertainties.md) on R1-UPLOAD and R1-TAIL.

[r2a handoff](redirect/r2a/handoff.md) unchanged pass-002. Paired exits and script edges reopen eight R1-TAIL bytes, seven held. R1-UPLOAD common layout at $024E inferred from independent rejoins, execution placement unresolved and NES-001 remains.

## Round 3 — disassembly underway

Input pass-002. Verify R1-TAIL ready subset and check connected evidence.

## Round 3 disassembly — verified incomplete

[Independent review](r3/review.md) verified all eight ready R1-TAIL bytes as Static trailing returns at confidence 0.90. [Lead history](leads.json) retains seven ambiguous singletons. R1-UPLOAD remains blocked for 3,660 bytes by [NES-001](toolkit-issues.md), one missing feature, no confirmed or suspected bugs. [Exact inclusive gaps](r3/unknown.txt). No new execution claim. Reused [scenarios](scenarios.json) across five stages, encounter, victory and ending including artificial states. Prior 6,455 distinct ROM fetch starts, 3,839 ordinary and 2,616 additional artificial. No separate credits selector established.

ROM classification: 98.60% (258493 / 262160 bytes classified; 3667 bytes unknown).
Code/data/unknown in bytes, bank order. PRG in 8 KiB, CHR in 4 KiB. Header 0/16/0. Total 60473/198020/3667.
PRG 0–7  4758/3434/0, 3495/4696/1, 5423/2768/1, 5855/2335/2, 5080/3112/0, 4315/3877/0, 7176/1016/0, 5274/2917/1
PRG 8–15  4754/3438/0, 1664/6528/0, 6/8186/0, 0/8192/0, 6/8186/0, 0/8192/0, 5341/2851/0, 7326/864/2
CHR 0–7  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/1471/2625
CHR 8–15  0/3061/1035, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 16–23  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 24–31  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
Observed code 13093 static code 47380 labels 193 gaps 18

All 2,082 regions carry evidence, all 2,074 prior entries preserved. [Validation, save and export](r3/check.log) succeeded. [State](state.json), [current](../maps/current.json) and [pass-003](../maps/pass-003.json) SHA-256 95a2dbd9cbd8209c99e7a1762270223f25aebb242aa90cf3abe6567116b7d3b8. [Verified](pass-003-verification.json) byte-identical [assembly](../generated/pass-003/game.asm). Scratch 420 KiB, free 21 GiB. Commentary unchanged on pass-002. Next full commentary on pass-003, then redirect review of remaining exit evidence.

## Round 3 — commentary underway

Input pass-003, prior commentary on pass-002.

[Commentary handoff](../commentary/progress.md) pass-003 all 2100 entries, reading refreshed, [verified](../commentary/verification.json) source 61f03232af877e39e6ae768ebeba3cd8de2c12fa0347323cdf856d5781e3da5f. No lead changes. Prior copy in round-2/commentary.

## Round 3 — redirect underway

Input pass-003. R1-TAIL independent population test and R1-UPLOAD evidence review.

[Redirect r3a](redirect/r3a/handoff.md) unchanged pass-003. Endpoint cohort without map-only starts reopens seven R1-TAIL bytes. R1-UPLOAD graph covers 3660 under conditional placement, NES-001 unchanged.

## Round 4 — disassembly underway

Input pass-003, R1-TAIL remaining proposals for independent verification.

## Round 4 disassembly — verified incomplete

[Review](r4/review.md) verified seven R1-TAIL bytes as Static returns, confidence 0.88 except 02AA7 at 0.84. All PRG classified. [Lead outcomes](leads.json) and [exact residuals](r4/unknown.txt) leave R1-UPLOAD blocked on [NES-001](toolkit-issues.md), one missing feature, no confirmed or suspected bugs. Reused [scenarios](scenarios.json) through five stages, street encounter, victory and ending including edits. No new execution claims. Prior 6,455 physical ROM fetch starts, 3,839 ordinary and 2,616 additional artificial. Separate credits selector unresolved.

ROM classification: 98.60% (258500 / 262160 bytes classified; 3660 bytes unknown).
Code/data/unknown in bytes, bank order. PRG in 8 KiB, CHR in 4 KiB. Header 0/16/0. Total 60480/198020/3660.
PRG 0–7  4758/3434/0, 3496/4696/0, 5424/2768/0, 5857/2335/0, 5080/3112/0, 4315/3877/0, 7176/1016/0, 5275/2917/0
PRG 8–15  4754/3438/0, 1664/6528/0, 6/8186/0, 0/8192/0, 6/8186/0, 0/8192/0, 5341/2851/0, 7328/864/0
CHR 0–7  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/1471/2625
CHR 8–15  0/3061/1035, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 16–23  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
CHR 24–31  0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0, 0/4096/0
Observed code 13093 static code 47387 labels 193 gaps 11

All 2,089 regions carry evidence and all previous 2,082 preserved exactly. [Validation, save and export](r4/check.log) successful. [State](state.json), [current](../maps/current.json) and [pass-004](../maps/pass-004.json) SHA-256 cf49179a06b97595859e111216b16cd684d840353d4725ce101d8c5a6062584d. [Verified](pass-004-verification.json) byte-identical [assembly](../generated/pass-004/game.asm). Input SHA-256 unchanged. Scratch 420 KiB, 20 GiB free. Commentary unchanged on pass-003. Next full commentary on pass-004.

## Round 4 — commentary underway

Input pass-004, prior commentary on pass-003.

[Commentary handoff](../commentary/progress.md) pass-004 all 2100 entries, reading refreshed, [verified](../commentary/verification.json) source a10f0880c1169aa9a92769e6434109afbe48379c0e25d72190cc442f418a36b9. No lead changes. Prior copy in round-3/commentary.

## Round 4 — redirect underway

Input pass-004 and R1-UPLOAD. Review residuals against supported NES mapping and inline data evidence.

[Redirect r4a rejection review](redirect/r4a/handoff.md) unchanged pass-004. R1-UPLOAD retained as blocked, no ready leads. Directory placement and writer tests found no new classification. Coordinator checked [test](redirect/r4a/check.py), [results](redirect/r4a/result), [walk](redirect/r3a/copies.py), [partition](redirect/r3a/copies), [two rejoins](redirect/r2a/slices), CopyChrRecord and the validator. The copy loop includes the endpoint byte, so request $50 reaches only the first byte of the disputed routine. The $52 placement cannot satisfy both joins. Neither test rules out other writers. The inferred $024E base satisfies both branch destinations and the three-slot animation fits the preceding setup. That independently supports code layout, without an execution claim. For the other 3514 bytes the branch walks, stack behavior, calls and separated data readers support instruction bodies. The apparent objective pointer overlap uses biased indexed bases. No conflict warrants a noncode split. The NES validator requires a view for every Code entry, rejects uploaded views and bounds ordinary ROM resolution by PRG size. Calling these CHR bodies Data would contradict the evidence. No actionable structural alternative remains under this mapping contract. See [exact gaps](r4/unknown.txt) and [NES-001](toolkit-issues.md). Reopen for upload support, evidence of a data boundary or a concrete alternate writer. Incomplete classification, final editorial acceptance pending.

## Round 4 — terminal incomplete handoff after rejection review

ROM classification: 98.60% (258500 / 262160 bytes classified; 3660 bytes unknown).

[Pass-004](../maps/pass-004.json) remains current. Independent store and portable map validation passed. All four checkpoint digests match their verification records. Final state, current map and both frozen inputs match pass-004. The ROM digest matches workspace.json. Exact complement checked against [eleven spans](investigation.md#pass-004-residuals-after-redirect-review), 2625 bytes on CHR page 7 and 1035 on page 8. [Lead ledger](leads.json) has six verified entries, no ready entries and R1-UPLOAD blocked by [NES-001](toolkit-issues.md), one missing feature, no confirmed or suspected bugs. The [rejection review](redirect/r4a/handoff.md) and coordinator assessment above give the limits and resumption conditions. No full classification or ordinary game completion claimed.

[Editorial acceptance](../commentary/editorial-audit.md) and [final audit](../commentary/audit.json) passed for 2100 regions and 3355 unit records. Final assembly SHA-256 bfd5d126a2e2fedec1e47e961f1dbad7c3939695bb2bf42056567c33e857873a matches both verification reports. Byte-identical rebuild and exact [reading copy](../commentary/reading-after.asm) confirmed. No deferred readability ranges. [Archive options](../archive-options.json) account for all 37 Markdown files including 18 additional retained records and nine superseded instruction copies excluded from future selection. No archive, cleanup or publication performed. Free disk 20 GiB, replay scratch 420 KiB.
