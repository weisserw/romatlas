# Disassembly progress

See the [round 3 terminal handoff](#round-3-terminal-handoff) for the final map, the one-byte exception and editorial acceptance. Earlier entries document the state at each pass.

## Round 1 · disassembly active
Input initialized workspace, no baseline or prior leads. Separate disassembly worker assigned.

### Pass 001 in progress

Inspect and baseline passed, byte-identical maps/baseline.json (SHA256 e1d2d4afc8e798c3155675e6affd674ee62fd33ea64141e80e7ad38105548059). Restored empty state. Rampage. Evidence and replay helpers under pass1/, including .snap files and matching frames, RAM, context summaries and walk.txt. See gameplay.md. Vector discovery snapshots vector0x*.json. No prior leads.

### Pass-001 disassembly handoff • incomplete

ROM classification: 99.99% (196612 / 196624 bytes classified; 12 bytes unknown).

| Storage | Code | Data incl. padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 7038 | 1154 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 3148 | 5044 | 0 |
| PRG 8 | 8028 | 164 | 0 |
| PRG 9 | 8044 | 148 | 0 |
| PRG 10 | 7840 | 349 | 3 |
| PRG 11 | 7016 | 1176 | 0 |
| PRG 12 | 2200 | 5991 | 1 |
| PRG 13 | 4195 | 3997 | 0 |
| PRG 14 | 8079 | 108 | 5 |
| PRG 15 | 7764 | 425 | 3 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| Total | 63352 | 133260 | 12 |

All 1366 classified regions have evidence. 63352 code bytes comprise 44919 Static and 18433 Observed, including operand bytes of 9105 distinct observed instruction starts. 10899 bytes from unedited runs plus 7534 additional bytes from artificial RAM scenarios. Data includes 65536 Image, 42366 Data, 22261 Padding and 3097 Text. Labels and editorial review pending.

No prior leads. D1-boot, D1-route, D1-flow, D1-tables, D1-clones and D1-data verified as scoped in [investigation](investigation.md). [Scenarios](scenarios.json) and [gameplay](gameplay.md) cover San Jose, multiplayer, pause, artificial Continue and timeout, Toronto to weekly motel, Los Angeles through map and credits. No repeats needed. [Walk](pass1/walk.txt) gives file offsets, CPU addresses and 6502 text. Physical $00010 starts PRG, $20010 starts CHR. Runtime contexts retained in pass1 JSON windows. No aggregate trace drops or execution budget stops.

D1-residual blocked in this pass. Six uncertain file intervals $14466..68, $184C3, $1C20E, $1CE1D..1F, $1D914, $1EE46..48. See [questions and next tests](investigation.md#d1-residual--blocked-for-this-pass-hand-off-to-redirect) for local jump/return, possible marker and NOP evidence. Continue with current-source commentary then redirect. This is an easy-gain handoff, no terminal review.

Internal map.validate, map.save and map.export succeeded. [Internal state](state.json), [current map](../maps/current.json) and [checkpoint map](../maps/pass-001.json) SHA256 752814d1ea40216eb234f7d2a86a01b74dc6105d780712795ffad3cb508cef11 at handoff. python3 run.py checkpoint pass-001 validated, generated [assembly](../generated/pass-001/game.asm) and [verified](pass-001-verification.json) byte-identical to unchanged af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active
Input pass-001 verified, D1-residual pending redirect. Coordinator independently counted classified bytes and reported the percentage.

### Round 1 commentary accepted, redirect active
[Handoff](../commentary/progress.md) on unchanged pass-001. All 1372 entries reviewed, 1878 units, corrected title branches and aliases, [verification](../commentary/verification.json) byte-identical, reading refreshed. D1-residual carried to redirect via [questions](../commentary/uncertainties.md), no new structural lead from commentary. Final editorial audit pending.

### Round 1 redirect • r1-contracts handoff

Input pass-001, state SHA256 752814d1ea40216eb234f7d2a86a01b74dc6105d780712795ffad3cb508cef11, [verified reviewed source](../commentary/verification.json). Unchanged 196612/196624 classified, 12 unknown. [Plan](redirect/r1-contracts/plan.md), [ledger, findings and rejection review](redirect/r1-contracts/review.md), [lead history](leads.json). New static comparisons of transfer pairs, cloned strip bodies, IRQ resumption, NOP controls and synthetic frames. No replay, debugger edits or classification changes. Five ready leads propose 11 bytes, none accepted here. Review R1-bypass, R1-zero, R1-player, R1-strip and R1-nops together in disassembly. R1-player concerns an isolated JMP with a separate stack contract, not an edge from the warning. R1-day remains blocked at file $1C20E, bank 14 CPU $C1FE. No new gameplay shortcuts needed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · disassembly active
Input pass-001, five R1 proposals as above, retain R1-day review.

### Pass-002 disassembly handoff • incomplete

ROM classification: 100.00% (196623 / 196624 bytes classified; 1 bytes unknown).

| Storage | Code | Data incl. padding | Unknown |
|---|---:|---:|---:|
| Header | 0 | 16 | 0 |
| PRG 0 | 0 | 8192 | 0 |
| PRG 1 | 0 | 8192 | 0 |
| PRG 2 | 7038 | 1154 | 0 |
| PRG 3 | 0 | 8192 | 0 |
| PRG 4 | 0 | 8192 | 0 |
| PRG 5 | 0 | 8192 | 0 |
| PRG 6 | 0 | 8192 | 0 |
| PRG 7 | 3148 | 5044 | 0 |
| PRG 8 | 8028 | 164 | 0 |
| PRG 9 | 8044 | 148 | 0 |
| PRG 10 | 7843 | 349 | 0 |
| PRG 11 | 7016 | 1176 | 0 |
| PRG 12 | 2200 | 5992 | 0 |
| PRG 13 | 4195 | 3997 | 0 |
| PRG 14 | 8083 | 108 | 1 |
| PRG 15 | 7767 | 425 | 0 |
| CHR 0 | 0 | 8192 | 0 |
| CHR 1 | 0 | 8192 | 0 |
| CHR 2 | 0 | 8192 | 0 |
| CHR 3 | 0 | 8192 | 0 |
| CHR 4 | 0 | 8192 | 0 |
| CHR 5 | 0 | 8192 | 0 |
| CHR 6 | 0 | 8192 | 0 |
| CHR 7 | 0 | 8192 | 0 |
| Total | 63362 | 133261 | 1 |

Rounded percentage only. The single gap remains file $1C20E, PRG 14 CPU $C1FE, effective slots [–,–,14,15]. R1-day remains blocked. $C081 calls $C1FF separately. Main dispatch loops via $C1FB to $C0F1, reset enters by JMP and the $C17F/$C1C8 synthetic frames return to $C182/$C1CB. No enclosing return frame or independently matching body as at $D904. A spare RTS and separator remain competing roles. Carry [R1-day review](redirect/r1-contracts/review.md) to full current-source commentary and redirect. Look for independent evidence distinguishing procedure-ending conventions from data separation. No replay of unchanged calendar routes warranted.

Verified [five leads](leads.json) as Static via [banked decode and annotations](pass2/accept.py), using [walk](pass1/walk.txt) and [redirect comparisons](redirect/r1-contracts/check.txt). No new edge or natural entry asserted. All connected destinations already classified. Revisit only on new conflicting use or entry evidence.

- R1-bypass $14466–68 [–,10,14,15] at $A456 matches $A48D exactly. Both mismatches set carry and equality preserves clear into $A497 RTS. This stub preserves incoming carry under an ordinary return frame.
- R1-zero $184C3 [12,–,14,15] at $84B3 is generic data. $84B0 loops and $821F calls $84B4. BRK resumes after $DAC6–DB05 at $84B5, skipping event setup and consuming one INX as STY operand, changing X modulo four for $8502. No command or descriptor evidence for a specific role.
- R1-player $1CE1D–1F [–,–,14,15] at $CE0D is the second JMP in a pair like $CEDA/$CEDD. It targets precisely $CC56's first-player branch destination $CCA5 reading the same energy field as $CDEB. Requires $0100 and the saved pointer above the return frame. Reject warning fallthrough because $CE0A jumps away and $CC3F's nested return conflicts with $CDA5's pulls.
- R1-strip $1D914 [–,–,14,15] at $D904 matches the $D9D9 RTS after matching 88-byte bodies, except immediate coordinates $D8E8 ($10 vs $14) and $D8EC ($03 vs $02) and inserted JMP to equivalent $D8A8 RTS. $D6CB and $D696 separately call $D8A9 and $D905.
- R1-nops $1EE46–48 [5,–,14,15] at $EE36 preserves both resource pointers and Y before $EE39. Five matching NOP triples including $EE64 after palette work, no EA bank fill. Both $EE31 and $EE33 bypass it. No timing claim.

[Report](pass2/report.py) confirms unchanged 1366 prior regions and evidence on all 1371 regions. 44929 Static code bytes. [Scenarios](scenarios.json) reused without reruns or edits, including bonus, Continue, final city and staff roll. Execution unchanged at 9105 observed instruction starts covering 18433 bytes (10899 controller, 7534 additional artificial). Current-source editorial review pending.

map.load, map.validate, map.save, map.export and python3 run.py checkpoint pass-002 succeeded. [Internal state](state.json), [export](../maps/current.json) and [checkpoint](../maps/pass-002.json) SHA256 ef60b01dee355f6d40fcbbce043e157bf27745c43fc43de6ecbe6042be0cadbf. [Source](../generated/pass-002/game.asm) [verified](pass-002-verification.json) byte-identical to unchanged af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 · commentary active
Input pass-002 verified. Coordinator confirmed classified count and reported rounded percentage with one unknown. Carry forward pass-001 review by physical range.

### Round 2 commentary accepted, redirect active
[Handoff](../commentary/progress.md), pass-002 unchanged, all entries and 1882 units, [verified](../commentary/verification.json) and reading refreshed. R1-day only residual. Earlier round commentary preserved at round-1/commentary/.

### Round 2 redirect • r2-loops
[Plan](redirect/r2-loops/plan.md) against pass-002 and reviewed commentary. Reassess R1-day through unframed loop endings and singleton separators under the newly accepted disconnected fragment criteria.

[Review and complement](redirect/r2-loops/review.md) · [comparison](redirect/r2-loops/compare.txt) · [leads](leads.json). Incomplete. 196,623/196,624 classified, sole unknown $1C20E PRG14 $C1FE [–,–,14,15]. Reset and session are the only closed paths in the comparison. No independent unframed counterpart or separator pattern. Zero proposed, zero accepted, no ready leads or productive frontier. No changes to pass-002, execution, scenarios or commentary. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 terminal handoff · ROM classification incomplete

ROM classification: 100.00% (196623 / 196624 bytes classified; 1 byte unknown).
The displayed percentage rounds up. 63,362 code bytes, 133,261 non-code, 18,433 code bytes observed, of which 7,534 were added by artificial scenarios. See [scenarios](scenarios.json) and [gameplay](gameplay.md). The [pass-002 checkpoint](../maps/pass-002.json), exported and internal maps and frozen commentary inputs all match ef60b01dee355f6d40fcbbce043e157bf27745c43fc43de6ecbe6042be0cadbf. [Checkpoint verification](pass-002-verification.json) and [commentary audit](../commentary/audit.json) both byte-identical to the input. Current [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [editorial review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) cover all 1372 entries and 1882 units.

Coordinator reviewed [R1-day rejection](redirect/r2-loops/review.md), [comparison and program](redirect/r2-loops/compare.txt), [walk](pass1/walk.txt), [word checks](redirect/r1-contracts/check.txt), [strip comparison and frames](redirect/r1-contracts/controls.txt) and the current source. At file $1C20E (PRG 14 $C1FE), $60 could encode a detached RTS. Reset sets SP and jumps to the session. The two module frames resume at $C182 and $C1CB. AdvanceCalendar returns to $C1FB, which jumps back, and $C081 calls the next routine at $C1FF directly. This excludes a normal return there on those paths only. The 23 similar returns have separate entries. The other detached one at $D904 has a corresponding 88-byte strip body and return, while the session lacks an independent template. No corresponding $60 separator pattern or reader supports generic data either. A computed entry is possible but no candidate producer emerged. These limits concern structure itself. Forcing a return frame or replaying the calendar cannot discriminate. No revised test or productive route remains on this evidence. Reopen for an independent loop template, return producer or data contract. [Lead ledger](leads.json) retains five verified and one unresolved. This is terminal incomplete after review, with no pending process or phase.

[Archive options](../archive-options.json) preserve both redirect plans and reviews and round 1 commentary handoffs, omitting only superseded instruction copies from extra documents. Verified all 19 Markdown paths against archive.py selection. No archive, publication or cleanup performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 3 · pass-003 disassembly handoff

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

Under the user's one-byte exception, this includes 196,623 evidence-backed bytes and one Manual Data fallback of unknown meaning. [Preflight and annotation](pass3/fallback.py) verified the terminal [pass-002](../maps/pass-002.json) identity, the entire physical complement `[[115214,1]]` (decimal offset and length) and the ten-byte limit. Only file $1C20E, PRG 14 CPU $C1FE [–,–,14,15], changed. All 1,371 prior regions remain identical. New region 1372 has confidence 0, no label and no execution view.

[R1-day](leads.json) remains structurally unresolved. The [prior review](redirect/r2-loops/review.md) found $C1FB loops away and $C081 calls $C1FF directly. Neither a detached RTS nor a separator could be established for $60. The user authorized generic Data for this exact range despite that ambiguity. No new evidence or reachability claim. The other five verified leads and [scenarios](scenarios.json) stand unchanged. No research or replay. Observed code remains 18,433 bytes including 7,534 additional artificial observations.

| Storage | Code | Evidence-backed non-code | Manual Data | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 0 |
| PRG 0 | 0 | 8192 | 0 | 0 |
| PRG 1 | 0 | 8192 | 0 | 0 |
| PRG 2 | 7038 | 1154 | 0 | 0 |
| PRG 3 | 0 | 8192 | 0 | 0 |
| PRG 4 | 0 | 8192 | 0 | 0 |
| PRG 5 | 0 | 8192 | 0 | 0 |
| PRG 6 | 0 | 8192 | 0 | 0 |
| PRG 7 | 3148 | 5044 | 0 | 0 |
| PRG 8 | 8028 | 164 | 0 | 0 |
| PRG 9 | 8044 | 148 | 0 | 0 |
| PRG 10 | 7843 | 349 | 0 | 0 |
| PRG 11 | 7016 | 1176 | 0 | 0 |
| PRG 12 | 2200 | 5992 | 0 | 0 |
| PRG 13 | 4195 | 3997 | 0 | 0 |
| PRG 14 | 8083 | 108 | 1 | 0 |
| PRG 15 | 7767 | 425 | 0 | 0 |
| CHR 0 | 0 | 8192 | 0 | 0 |
| CHR 1 | 0 | 8192 | 0 | 0 |
| CHR 2 | 0 | 8192 | 0 | 0 |
| CHR 3 | 0 | 8192 | 0 | 0 |
| CHR 4 | 0 | 8192 | 0 | 0 |
| CHR 5 | 0 | 8192 | 0 | 0 |
| CHR 6 | 0 | 8192 | 0 | 0 |
| CHR 7 | 0 | 8192 | 0 | 0 |
| Total | 63362 | 133261 | 1 | 0 |

map.load, map.annotate, map.validate, map.save and map.export succeeded. [State](state.json), [export](../maps/current.json) and [pass-003](../maps/pass-003.json) share SHA256 5e9b73a2d9e2d07f2fb55b1237ddbdba7efd23050e545c2c11eb217b5158df4e. `python3 run.py checkpoint pass-003` [verified](pass-003-verification.json) the new [source](../generated/pass-003/game.asm) byte-identical to unchanged input af3a6dd82755df81d1be1def17336db953ab50001cd8f2f6654e91db7f8e65ad. Carry the exception through current-source review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 3 commentary active
Coordinator verified pass-003 against pass-002 and reported the percentage with the one-byte exception. Reconcile the prior review at the same physical boundaries.

### Round 3 commentary accepted and redirect closure active
[Commentary](../commentary/progress.md) retained pass-003, covering all regions and units. The only source difference is the two-line explanation of R1-day. [Verification](../commentary/verification.json) passed and the reading copy was refreshed. No new leads. Review closure against the unchanged round 2 rejection under the user exception.

### Round 3 redirect closure

[Pass-003](../maps/pass-003.json), current map and state match the digest above. Sorted physical regions cover all 196,624 bytes without gaps or overlap. The original 1,371 regions match pass-002. [Commentary verification](../commentary/verification.json) reports a byte-identical rebuild and matches the current source and input hashes.

[Lead ledger](leads.json) retains five verified leads and one blocked structural hypothesis. For R1-day, the [comparison](redirect/r2-loops/compare.txt) and [source](../commentary/source/game.asm#L28271) still support the [round 2 review](redirect/r2-loops/review.md). The loop jumps away and the next routine has its own caller. Neither a detached RTS nor a separator is established. Only the user-authorized Manual Data exception at `[[115214,1]]` closes that gap. No new execution claim, proposals, accepted redirect bytes or ready leads. Strict final audit remains with the coordinator.
 

## Round 3 terminal handoff

ROM classification: 100.00% (196624 / 196624 bytes classified; 0 bytes unknown).

The map is complete under the authorized exception. Structural evidence covers 196,623 bytes. The user authorized generic Manual Data only for decimal physical [[115214,1]]. Its meaning remains unknown. The byte could be a detached RTS or a separator. The [investigation](investigation.md) retains the reasoning. Five leads verified, R1-day structurally unresolved, no ready leads or pending phases. Observed code remains 18,433 bytes, including 7,534 additional bytes in artificial scenarios.

[Pass-003](../maps/pass-003.json) matches both validated maps and the frozen commentary inputs. [Generated source verification](pass-003-verification.json) and the [strict editorial audit](../commentary/audit.json) both rebuilt byte-identically. [Reviewed source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [review](../commentary/editorial-audit.md) and [uncertainties](../commentary/uncertainties.md) cover all 1,372 regions and 1,882 units. Only two comment lines changed from round 2.

[Archive options](../archive-options.json) retain the exception and verified US game profile. All 25 Markdown files checked against the archive selection rules, with nine additional documents selected and six superseded instruction copies marked for omission. Prior work stays local. No archive, cleanup, publication or toolkit changes. [No toolkit issues found](toolkit-issues.md).
