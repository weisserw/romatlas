# Investigation ledger

No regions reviewed yet. Follow workflow.md's completion and investigation contract.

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

### Evidence and remaining questions

- [Vector traversal](r1/vectors.json), [decoder walk](r1/code.py) and [annotations](r1/apply.py) use fixed MMC1 final pair 14/15 established by reset $C000 to $CFF7 and $D139 control $1F. $D10F changes only the low pair. $CEDE saves A/X/Y and restores them before $CF29 RTI. All eight 16 KiB pages mirror the reset/NMI JMP pair at offset 0, last data banks via $C000/$C003. Duplicate role inferred from aligned paired transfers to these exact entries. Natural use of aliases unproven.
- [Flow](r1/flow) lists each physical instruction start, 16 KiB page and CPU address. Tuples give artificial flag and representative low 16 KiB page for accepted fetches. Static lines give predecessor file offset or named contract. Followed direct flow and selected ordinary return continuations, avoiding unknown low banks, computed dispatch and stack-record readers $E666 and $EF6E. Rejected fallthrough through complementary branches at $8D65 and unconditional BNE $9D8D in page 0. Consumers prove nine color bytes and paired twelve-value sets. No accepted overlaps or anomalous instruction stops in final traversal. Further redirect should reconstruct $E677/$E69E length choice and $EF99 handler semantics before following record tails. Fixed-bank calls to low windows require separate bank contracts, notably page 3 via $DAA0 at $D95C.
- [CHR sheet](r1/chr.png) reads successive pages down each column. Clear paired-plane tiles except packed pages 15/31, CHR 7 and 8 suffix. $D626/$D654 select CHR 8/7, $D669 computes offset pair difference after masking high nibbles, $D6B8 copies from $2007, $D6E6 enters RAM. $27030–27FFD and $28B2C–28F60 are unclassified mixed upload payloads. Direct unencoded code has no supported CPU view (NES-001). Search for internal constants separately. Example $2714F–2718C initial X=2 from $D077, 62 bytes using $2E*2 to index $FDD7 then selecting low page and record, pulling entry through RTS and setting NMI/main targets $30/$32. Eleven pairs bounded by $FDD6 RTS and $FDED JSR. Callback alignment and coherent init sequences corroborate record widths. PRG pages 5/6 after six-byte stubs show repeated small-index runs and packed sequences up to FF tails. Checked apparent high calls/jumps at $1529C, $17E7B, $17EA2, $17F6B, $1A289 and $1ACB0..1ACFC amid numerical runs, no sustained instruction or competing control flow. Generic non-code pending format recovery.
- [Playthrough](r1/playthrough.py) and [route helper](r1/game.py) define clean startup. Restore pre frame 975 with low pair 4/5 and patch $2F=scene, $24=1, $04B7=FF, $0410=0F matching $D5DC request writes. $D08E..D0AC consumes that signal. After transitions see [mall](r1/advance9.png), [carnival](r1/advance7.png), [museum](r1/advance8.png), [plant](r1/advance10.png), [ending](r1/terminal.png). Also observed selector 5 carnival and 4 dialogue. Post-transition movement tested, no natural completion claim. Image and RAM agree on objective order via $065F. From jump snapshot the alternate $4F:$4E=$22F0, $066E=0 test based on $8477 scroll gate and $94B3 goal arithmetic changed RAM but [street](r1/skip2.png) persisted. Stop similar edits until room reload and boss actor initialization understood. Later movement and waiting yielded diminishing new starts. Reuse log with named restores and explicit button masks, no persisted emulator snapshots required. RAM scratch samples are diagnostic only.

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

## Pass 004 residuals after redirect review

The [rejection review](redirect/r4a/handoff.md) leaves R1-UPLOAD blocked on NES-001. All six other leads were verified. No remaining ready proposal. Resume from pass-004 with compatible upload support or separate evidence of a changed structural boundary. These are inclusive hexadecimal offsets in the file, including the header. No CPU alias is asserted.

| CHR page | File interval | Bytes | Interpretation |
|---|---|---:|---|
| 7 | 27030-2747A | 1099 | 0200 copy family |
| 7 | 275CF-27676 | 168 | 0200 copy family |
| 7 | 27A77-27B9C | 294 | 0200 copy family |
| 7 | 27B9E-27DBA | 541 | 0200 copy family |
| 7 | 27DD3-27E85 | 179 | 0200 copy family |
| 7 | 27E92-27EA4 | 19 | 0200 copy family |
| 7 | 27EB9-27FFD | 325 | 0200 copy family |
| 8 | 28B2C-28D62 | 567 | 0200 copy family |
| 8 | 28D75-28E76 | 258 | 0200 copy family |
| 8 | 28E81-28EC0 | 64 | 0200 copy family |
| 8 | 28ECF-28F60 | 146 | inferred 024e |
