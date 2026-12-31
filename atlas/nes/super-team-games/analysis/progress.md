# Disassembly progress

At initialization only — Workspace initialized. Baseline and classification have not run.

## Round 1 • disassembly active

Input is the initialized workspace. No prior checkpoint or ready leads. Baseline pending.

## Round 1 disassembly • pass-001 verified, incomplete

ROM classification: 100.00% (65549 / 65552 bytes classified; 3 bytes unknown).

Internal state contains 144 Static regions with structural evidence. 15589 code bytes, 49960 non-code bytes including 16 header and 32768 CHR. CPU $8000-$FFFF uses fixed PRG [0,1,2,3]. Counts by physical 8 KiB bank follow.

| Bank | Code | Data incl. images/text/fill | Unknown |
|---|---:|---:|---:|
| PRG 0 |5450|2740|2|
| PRG 1 |5862|2330|0|
| PRG 2 |2499|5693|0|
| PRG 3 |1778|6413|1|
| CHR 0–3 each |0|8192|0|

Physical $1FB1–$1FB2 ($9FA1) and $7708 ($F6F8) remain ambiguous. See [investigation](investigation.md) for contracts and next tests. No incoming leads. Commentary and editorial review pending. [Gameplay](gameplay.md) and [scenarios](scenarios.json) cover menus, obstacle and skateboard starts plus artificial races, score, trophy and replay. Sampled coverage union 2584 ROM instruction starts spanning 5465 bytes including artificial branches. Pre-edit samples 1694 starts spanning 3554 bytes. Map uses static proofs independently. Detail disabled, no logged aggregate drops. [NES-01](toolkit-issues.md) records missing Power Pad support.

Configured binary validated internal state and portable export. [Baseline](baseline-verification.json) and [checkpoint](pass-001-verification.json) rebuilt byte-identically against 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. [Map](../maps/pass-001.json), [generated source](../generated/pass-001/game.asm). Next phase is commentary.

### Round 1 commentary active

Input pass-001, three unknown bytes. No incoming redirect leads.

### Round 1 commentary • verified pass-001 handoff

[Commentary progress](../commentary/progress.md) covers all 146 review entries and 302 units across the entire current source. No readability ranges deferred. [Buildable assembly](../commentary/source/game.asm) follows mat sampling at line 1708 through race readiness at 7241, collision probes at 2558 into jump and landing logic at 4545, and packed display commands from 11029 through run and pointer updates. [Verification](../commentary/verification.json) byte-identical to 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. [Reading copy](../commentary/reading-after.asm) refreshed. No map, scenario or execution coverage changes. [Redirect questions](../commentary/uncertainties.md) concern physical $1FB1–$1FB2 and $7708, still unknown. [Toolkit issues](toolkit-issues.md) retains NES-01, one missing input feature, no new blockers. Editorial audit pending.

### Round 1 redirect active

Input pass-001, commentary game.asm 40c35d71. Coordinator checked reading-after.asm at DecodeSoundCommand (duration, stacked continuation and carry), SeedBracket/FindMatch (one-based IDs, byes and end carry), DecodeRun (length, stride, repeat count and fill bit). Meaningful stages are explained. No address suffixes found in initial scan. No prior redirect leads. Review the three residual bytes and connected questions.

### Round 1 redirect • pass-001 complete

[Review](redirect/r1/review.md) and [leads](leads.json) propose STRIDE-01, two Static bytes at physical $1FB1–2 from matched live speed setup, retry and alternate paths. RET-01 at $7708 remains blocked, the apparent pointer is inside a sprite. Disassembly to independently assess STRIDE-01. No map edits or newly accepted bytes. Still 65,549/65,552, PRG [0,1,2,3], verified checkpoint and commentary unchanged. [Scenarios](scenarios.json) add obstacle A/B and tournament through trophy and End with artificial progression. Saved samples now contain at least 2910 distinct ROM offsets. [NES-01](toolkit-issues.md) remains the Power Pad input limitation. No new confirmed issues.

### Round 2 disassembly active

Input pass-001. Independently check STRIDE-01. RET-01 has no ready proposal. Preserve R1 commentary for carry.

## Round 2 disassembly • pass-002 verified, incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

[Internal state](state.json) has 145 Static regions with evidence, 15,591 code and 49,960 non-code. All 144 prior annotations retained. In code/data/unknown order, fixed CNROM PRG 0 = 5452/2740/0, 1 = 5862/2330/0, 2 = 2499/5693/0, 3 = 1778/6413/1. Each CHR bank 0–3 = 0/8192/0, header = 0/16/0. [STRIDE-01](leads.json) verified by [bounded decode and state check](stride2.log), physical $1FB1–2, CPU $9FA1–2, PRG 0. Region 145 StrideKeepMotion supplies the live speed index without clearing motion bit 6. Caller unknown. RET-01 at physical $7708, CPU $F6F8 in PRG 3 remains ambiguous between RTS and data. [Prior review](redirect/r1/review.md) shows the apparent pointer belongs to sprite content. No changed prerequisite for retry.

Reused [scenarios](scenarios.json) through obstacle events, skateboard, artificial tournament, trophy and End. At least 2910 sampled ROM starts including artificial progression, no new execution. [NES-01](toolkit-issues.md) remains one missing feature limiting earned runs with Power Pad. No new findings. Internal validation and [checkpoint verification](pass-002-verification.json) passed. [Map](../maps/pass-002.json) and [source](../generated/pass-002/game.asm) rebuilt byte-identically to 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. Next commentary should replace SkippedStrideBytes and update PrepareStride explanation, then redirect can assess any independent evidence for RET-01.

### Round 2 commentary active

Input pass-002 after STRIDE-01. Preserve R1 and carry unaffected review.

### Round 2 commentary • pass-002 verified handoff

[Progress](../commentary/progress.md) covers 7,319 instructions, all mapped data and the unknown byte, 146 entries and 302 units. [Round 1 preserved](round-1/commentary/progress.md). [Source](../commentary/source/game.asm) explains the two stride paths at 4374–4417, speed tables at 6357 and contact latch at 7780. [Verification](../commentary/verification.json) byte-identical to 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. [Reading copy](../commentary/reading-after.asm) refreshed. No deferred readability ranges, execution or map changes. [RET-01](../commentary/uncertainties.md) physical $7708 remains unknown, no new lead. STRIDE-01 caller unknown. NES-01 unchanged. Editorial audit pending.

### Round 2 redirect active

Input pass-002. Accepted commentary after comparing reading copies, tracing strip pointer arithmetic and stride branches and reusing earlier complex-path checks. STRIDE-01 accepted, RET-01 outstanding.

### Round 2 redirect • pass-002 incomplete

[Rejection review](redirect/r2/review.md) and [comparison](redirect/r2/compare.log) checked the single physical $7708 residual, CPU $F6F8, fixed PRG [0,1,2,3] bank 3. Only peer $B3E8 supplies a third case absent here. No independent return or data contract. [Leads](leads.json) retain STRIDE-01 verified and RET-01 blocked. Zero proposed or accepted, 65,551/65,552 classified. No ready lead or useful revised test remains. Prior execution, gameplay and verified source unchanged. One missing feature [NES-01](toolkit-issues.md), no new findings. Coordinator rejection review pending.

### Coordinator rejection decision • final editorial acceptance active

Accepted the [R2 review](redirect/r2/review.md) after inspecting compare.py/log, [R1 word and edge checks](redirect/r1/audit.log), local PRG bytes and the current reading copy. At DriveRacer, D0 0A bypasses both returns, and the zero path exits at the first one. At UpdateStart, BMI specifically needs StartDone alongside BEQ and JMP. This peer shows how such a stub can work but supplies no equivalent third case here. The only F8 F6 word spans relative X and tile in tuple three of the four at $E009, consistent with EmitSprites. A shared entry is possible, yet no producer or distinctive state contract supports one. STRIDE-01 had a specific live input corroborated by independent consumers. Neither a free-standing RTS nor a literal has comparable support at $7708, and one byte adjacent to actual code has no independent data pattern. No narrower range or supported test remains. Terminal classification incomplete at pass-002. Final editorial and verification checks follow.

## Terminal handoff • Round 2, pass-002 • classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 byte unknown).

Rounding hides the single unknown at physical $7708 (CPU $F6F8, PRG 3). The bank totals above remain current. [Leads](leads.json) close STRIDE-01 as verified and retain RET-01 for a new discriminating producer or data contract. [Rejection review](redirect/r2/review.md) accepted. No ready leads or pending productive experiments. [Gameplay](gameplay.md) and [scenarios](scenarios.json) distinguish normal input from artificial tournament results. [NES-01](toolkit-issues.md) remains one missing feature, Power Pad input, limiting earned play.

[Pass-002](pass-002-verification.json), [commentary verification](../commentary/verification.json) and [editorial audit](../commentary/audit.json) matched the original ROM byte-for-byte. Internal store and portable map validated and match the checkpoint and frozen inputs. Checked [review](../commentary/review.json) references for 146 entries and 302 units, [editorial findings](../commentary/editorial-audit.md), refreshed [reading copy](../commentary/reading-after.asm) including mat comparison and collision latching, and [assembly](../commentary/source/game.asm) hash 3fcf9ff8abc50f53417dd2444987280f4d386944991360937174aaced7143c3d. No deferred commentary. [Archive options](../archive-options.json) account for all additional Markdown, retaining the research and earlier commentary handoffs and excluding only identical copies of instructions. No archive run, cleanup or publication.

## Round 3 disassembly • pass-003 verified with one manual exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Before annotation, [pass-002](../maps/pass-002.json) matched the internal state exactly. An independent physical coverage check found only [[30472,1]] (decimal offset and length), byte $60 at physical $7708, CPU $F6F8 in fixed CNROM PRG 3 [0,1,2,3]. The user explicitly authorized generic Data of unknown meaning for this byte alone as an exception to structural proof. map.annotate added region 146 with Manual provenance, confidence 0 and no label. All 145 Static regions remain unchanged. [RET-01](leads.json) is closed for mapping by user decision. Its [prior rejection](redirect/r2/review.md) still applies to interpretation. The possible RTS and literal remain indistinguishable. No new investigation, gameplay or execution claims. [NES-01](toolkit-issues.md) remains the sole missing feature affecting Power Pad input.

[Validated state](state.json) and [export](../maps/current.json) match [pass-003](../maps/pass-003.json). Code/data/unknown totals are 15591/49961/0. PRG 0–3 respectively 5452/2740/0, 5862/2330/0, 2499/5693/0 and 1778/6414/0. Each CHR bank 0–3 has 0/8192/0 and the header has 0/16/0. [Generated assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json) to 2e307c57beab3af575e9f94ff9cf047f63a796bbdf1f1bb7474717e79f8b10ba. Commentary handoff should preserve the uncertainty at $7708 while updating the classification and checkpoint references.

### Round 3 commentary • pass-003 complete

[Round 2 preserved](round-2/commentary/progress.md). [Current review](../commentary/progress.md) covers all 65,552 bytes, 146 entries and 302 units. No deferred source ranges. [Assembly](../commentary/source/game.asm) explains mat comparisons at 2895 and 2964, follower restart at 5882 and driver paths at 10118. [RET-01](../commentary/uncertainties.md) is generic Manual Data at physical $7708 by user decision. Literal versus RTS remains unresolved. No new investigation or map edits. [Verification](../commentary/verification.json) byte-identical, [reading copy](../commentary/reading-after.asm) refreshed and checked. Final editorial audit pending.

### Round 3 redirect • pass-003 closed

Accepted commentary. Sorted [internal regions](state.json) match [pass-003](../maps/pass-003.json) and cover all 65,552 bytes without gaps or overlaps. Unknown complement `[]`. [Lead history](leads.json) records the one Manual Data exception `[[30472,1]]` in disassembly and zero redirect proposals or acceptances. STRIDE-01 remains verified. RET-01 is closed for mapping only. The [R2 comparison](redirect/r2/compare.log) and [review](redirect/r2/review.md) still show that both driver paths bypass physical $7708 (CPU $F6F8, fixed PRG 3) and the apparent pointer fits a sprite record. Neither rules out a separate return entry or establishes a literal. No ready leads, new execution or map changes. Coordinator editorial audit and verification pending.

## Terminal handoff • Round 3, pass-003 • complete under the authorized exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

65,551 bytes retain Static evidence. The single user-authorized Manual Data byte at [[30472,1]] is included in coverage. [RET-01](redirect/r2/review.md) remains unresolved as a structural question. [Lead history](leads.json) has no ready work. No new execution claims. [NES-01](toolkit-issues.md) remains the sole missing feature, limiting Power Pad testing.

[Checkpoint](pass-003-verification.json) and [final assembly](../commentary/verification.json) rebuilt byte-identically to the unchanged input. Internal and portable maps passed validation and matched the frozen inputs. [Editorial findings](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) cover 146/146 regions and 302/302 units. Verified the [reading copy](../commentary/reading-after.asm) against current source. The document-selection review in [archive options](../archive-options.json) preserves nine additional Markdown records and omits six identical instruction copies. The game profile and manual exception are retained. No archive, cleanup or publication performed.
