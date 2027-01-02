# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 disassembly, pass-001

ROM classification: 99.99% (262141 / 262160 bytes classified; 19 bytes unknown).

Incomplete. Round 1 D1, 43,788 code bytes and 218,353 non-code bytes. All 1,381 regions carry evidence. Reviewed structure only. Full-source commentary and editorial review pending.

| Physical storage | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 3472 | 4710 | 8182 | 10 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 1254 | 6938 | 8192 | 0 |
| PRG 3 | 105 | 8087 | 8192 | 0 |
| PRG 4 | 3745 | 4446 | 8191 | 1 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 6997 | 1193 | 8190 | 2 |
| PRG 7 | 3314 | 4878 | 8192 | 0 |
| PRG 8 | 4608 | 3583 | 8191 | 1 |
| PRG 9 | 2222 | 5969 | 8191 | 1 |
| PRG 10 | 332 | 7860 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7713 | 479 | 8192 | 0 |
| PRG 13 | 6092 | 2099 | 8191 | 1 |
| PRG 14 | 3926 | 4263 | 8189 | 3 |
| PRG 15 | 8 | 8184 | 8192 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 1024 | 0 |

[Baseline](baseline-verification.json) established once. Loaded empty internal map, annotated and validated via serve, saved state.json and exported maps/current.json. [pass-001 verification](pass-001-verification.json) passed map validation and byte-identical ca65 rebuild of [source](../generated/pass-001/game.asm) with the [checkpoint map](../maps/pass-001.json). Map SHA-256 0de68387f5fef9c74d72dc21cdfdfdcba7d43376edd06db76d6092d50ac3b695. Input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

No supplied lead IDs. D1-VECTORS and D1-FLOW verified fixed vector paths and pair dispatch. D1-PLAY verified solo and both versus modes. D1-LATE verified artificial round 80. D1-87 rejected as ending transition because the new board displayed round 81. D1-84 verified the final interlude path under artificial state. [Scenarios](scenarios.json) and [gameplay](gameplay.md) record controls, patch contexts and budgets. [Root samples](d1/) yielded 3,839 distinct PRG instruction starts, 8,213 instruction bytes including operands. Controller-only routes accounted for 2,757 starts and 5,834 bytes. The other 2,379 observed bytes occurred in edited runs only. Samples were cleared between branches, aggregate drops zero. Capacity zero intentionally dropped details. Startup timeout and successful continuation are recorded. No claim of complete execution coverage.

D1-RESIDUAL blocked at ten half-open file gaps in hex, including header in offsets. 00872–00873, 008C8–008D0, 00994–00995, 08B86–08B87, 0C2B0–0C2B1, 0DA3D–0DA3E, 10071–10072, 124D7–124D8, 1A225–1A226, 1CBB9–1CBBC. No observed entry or direct inbound edge. Investigate common dispatcher epilogues and rejected-sprite cursor increments before classifying. Renew only with independent structural evidence. See [investigation](investigation.md) for the disassembly review.

## Round 1 commentary in progress

Input [pass-001](disassembly-1.md). Frozen commentary baseline prepared. No redirect leads consumed. Resume [commentary progress](../commentary/progress.md) until the current reading copy passes review.
## Round 1 commentary in progress on pass-001

Prepared frozen comparison and byte-identical source. Current per-stage notes in analysis/c1/notes use PRG-relative indices, add 16 for file offsets. Fixed pair drafted. Remaining review covers PRG pairs 0–6, header and CHR, then full symbol application, reading check and verification. Sprite rejection question in commentary/uncertainties.md.

Inspected the classified instructions and data for pairs 0–7. Per-stage notes and RAM dictionary in analysis/c1. Fresh lead on the empty title conditional in commentary/uncertainties.md. Applying the reviewed notes to assembly and completing symbol, verification and reading checks for the entire source.

## Round 1 commentary handoff, pass-001

Completed current-source readability on [pass-001](pass-001-verification.json). ROM classification remains incomplete at 262,141 of 262,160 bytes, comprising 43,788 code and 218,353 non-code bytes. Execution coverage and all ten half-open gaps are unchanged from D1. No new runtime scenarios or map edits. Frozen map, frozen state, current map and current state all have SHA-256 0de68387f5fef9c74d72dc21cdfdfdcba7d43376edd06db76d6092d50ac3b695.

Reviewed the complete [inventory](../commentary/review.json), including header, all eight PRG pairs, 128 physical CHR pages and honest boundary notes for all 19 ambiguous bytes. All 1,391 records and 2,555 units have source locations. The [buildable source](../commentary/source/game.asm) covers 20,256 classified instructions, 39 dispatch arrays and 206 inline far-call records. Named every direct code and memory operand and added contextual aliases for reused scratch, player fields, hardware registers and control constants. Verified the unit partition and location bounds. No deferred current-source ranges. Final editorial review remains pending.

[Reading copy](../commentary/reading-after.asm) checks include the following examples.

* Lines 3540–3750 follow voice priority, pair cursors, command ranges, envelope selection and loop control.
* Lines 10434–10491 show the interlude clock, selector bound, 32 motion words and the independent unknown byte.
* Lines 15573–15780 trace a shape and orientation through four signed offsets, column bounds, collision checks, alternate descent paths and the failure return.
* Lines 23803–23975 trace signed sprite offsets into the pitch-scaled board probes. Lines 24414–24595 show five-byte match records, their score accounting, cursor and display clipping. Lines 26109–26395 follow direct and recursive support checks before gravity.
* Lines 28772–28844 explain stacked return correction, inline arguments, pair mapping and restoration. Lines 29514 onward show the generated tile and attribute substitutions for two parallel piece lists.

[Fresh verification](../commentary/verification.json) passed after the last pointer and alias changes. The rebuilt image matches SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. Source SHA-256 ed06a985619a519991b32ebe4b6e3bcdcf958598a274000cba4b193af203a7c1. Refreshed reading copy SHA-256 29c811307fbbaf90262eb5e17039e73053d063f201bc7f2c300db12e3cc53957. No toolkit issues found in this phase, see [toolkit report](toolkit-issues.md).

D1-RESIDUAL remains open for redirect. C1-CONDITIONAL identified an independent empty branch in SlideTitle at reading line 5021, file $083C2. Compare the seven bytes at $008C9 separately from the preceding $60 at $008C8. C1-CURSOR found that the part index has already advanced at LoadPartOrigin, line 29211. The rejection tail at 29240 advances Y from field one to four, leaving it on the X displacement. Test a distinct entry contract for the bypassed prefix against both indices. See [uncertainties](../commentary/uncertainties.md) for this and the remaining semantic limits. Preserve the current commentary tree on a changed baseline. The local C1 scripts and notes are tied to this frozen checkpoint and use PRG-relative offsets. Do not apply them over later source.

## Round 1 redirect on pass-001

[Handoff](redirect-1.md), [new R1 attempt](redirect/r1-dispatch/plan.md), [leads](leads.json). No map or source changes. Same 262,141 classified of 262,160, 19 unknown at the [exact complement](redirect/r1-dispatch/ledger). Combined local predicate, empty title branch and paired cursor/stride contracts yield C1-CONDITIONAL and C1-CURSOR ready for 10 static bytes. D1-RESIDUAL split and retained on nine ambiguous return-like bytes. [Structural review](redirect/r1-dispatch/review.md). [Replay](redirect/r1-dispatch/comfinal.log) added artificial COM trophy and tile and music tests. All samples within accepted code, no aggregate drops, capacity zero intentionally drops details. [D1 + R1](redirect/r1-dispatch/samples) physical execution union 4,423 starts, 9,474 instruction bytes (5,834 controller-only coverage, 3,640 edited-only). No provenance edits. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 2 disassembly, pass-002

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

Incomplete. 43,798 code bytes and 218,353 non-code bytes. Evidence present on all 1,383 regions. All 1,381 prior records preserved.

| Physical storage | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| iNES | 0 | 16 | 16 | 0 |
| PRG 0 | 3479 | 4710 | 8189 | 3 |
| PRG 1 | 0 | 8192 | 8192 | 0 |
| PRG 2 | 1254 | 6938 | 8192 | 0 |
| PRG 3 | 105 | 8087 | 8192 | 0 |
| PRG 4 | 3745 | 4446 | 8191 | 1 |
| PRG 5 | 0 | 8192 | 8192 | 0 |
| PRG 6 | 6997 | 1193 | 8190 | 2 |
| PRG 7 | 3314 | 4878 | 8192 | 0 |
| PRG 8 | 4608 | 3583 | 8191 | 1 |
| PRG 9 | 2222 | 5969 | 8191 | 1 |
| PRG 10 | 332 | 7860 | 8192 | 0 |
| PRG 11 | 0 | 8192 | 8192 | 0 |
| PRG 12 | 7713 | 479 | 8192 | 0 |
| PRG 13 | 6092 | 2099 | 8191 | 1 |
| PRG 14 | 3929 | 4263 | 8192 | 0 |
| PRG 15 | 8 | 8184 | 8192 | 0 |
| CHR 0–127, each 1 KiB | 0 | 1024 | 1024 | 0 |

D1-RESIDUAL remains blocked on nine isolated $60 bytes at physical file offsets $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7, $1A225.

[Checks](d2/verify.py), [decoded instructions and cursor tests](d2/results), [counts](d2/count.py), [lead history](leads.json). Both new regions are Static with unknown entry and natural reachability. Downstream handlers, queue and sprite loop were already classified.

* C1-CONDITIONAL verified at file [$008C9,$008D0), CPU $88B9 [0,1,14,15]. PlayMode compare matches $8893 and $8A0B through BCC. Like title $83B2 in pair 2, the branch displacement is zero. Both edges reach $88C0 with stack and indices untouched. $8A06 overwrites A and renews comparison flags before testing carry, then $88D2 seals the queue. This local predicate and exact join distinguish the fragment from row words. Exclude the preceding $60.
* C1-CURSOR verified at file [$1CBB9,$1CBBC), CPU $CBA9 [null,null,14,15]. From the state after $CB88 INY before saving X, Y=5i+1 and $0A=i. For four origins the prefix and $CBAC tail yield (5,1), (10,2), (15,3), (20,4) and branch to $CB76 with X and stack intact, matching the negative-tag skip. Four increments at the same vertical wrap fork in $C3D6 and $CC86 plus the added origin update support the exact prefix. Live wrap jumps past it with the origin already advanced, reaching Y=5i+4. Substitution there would double-count. Preserve that distinction in commentary.

[R1 controls](redirect/r1-dispatch/controls) and [review](redirect/r1-dispatch/review.md) still apply. Seven post-table bytes lack selected exits, one pre-table byte lacks the guard present at analogous returns, and the adjacent return at $08B86 lacks a separate selector. An optional separator and a spare return both fit. Reopen only on a discriminating binding or structure. No new reference from these five instructions. No ordinary replay or forced PC would resolve their role on this evidence.

Reused [scenarios](scenarios.json) and [samples](redirect/r1-dispatch/samples) covering solo, versus, edited round 80, final interlude, COM trophy and test modes. No distinct boss identified. No new execution runs. Coverage remains 4,423 physical starts and 9,474 instruction bytes including operands, 5,834 controller-only and 3,640 edited-only.

Loaded state, validated, saved and exported via configured server. [Checkpoint map](../maps/pass-002.json), current map and state SHA-256 511bb59c3363930fb8b8e8758942417cf67e33b6dc71838437d93669e6a939a3. [Verification](pass-002-verification.json) passed stock validation and byte-identical [source](../generated/pass-002/game.asm) rebuild matching input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Commentary unchanged on pass-001. Next review pass-002 in full, especially generated lines 1265 and 24978, before redirect. Editorial audit pending.

## C2 handoff on pass-002

Current-source readability complete. [C1 preserved](round-1/commentary/) before baseline replacement. [Review](../commentary/review.json) covers all 1,392 regions including explained gaps, 2,556 units. [Progress](../commentary/progress.md) records physical carry checks and reading review. No deferred ranges. Editorial audit pending.

[Reading copy](../commentary/reading-after.asm) lines 2368–2423 and 2615–2630 show CheckModeBeforeSpeed converging on ChangeSpeedRow, EditSpeeds renewing the comparison and EndOptionQueue sealing the buffer. Lines 29195–29270 contrast SkipPartBeforeIndex (next tag and origin) with wrap after LoadPartOrigin (X offset and next origin). Both added fragments are static with no established entry. Lines 18602–18688 and 25993–26066 follow the chain queue from candidate filters and surviving colors to the separate input and output indices. Lines 2012–2044 clarify the two-row scores.

[Pass-002](disassembly-2.md) remains incomplete at 262,151 of 262,160 bytes. No map edits or new execution claims. [Lead history](leads.json) retains C1-CONDITIONAL and C1-CURSOR as verified. D1-RESIDUAL still covers nine ambiguous $60 bytes listed in [uncertainties](../commentary/uncertainties.md). No new reference or discriminating layout evidence. Individual artwork, alternate routes and some data subdivisions remain tentative.

[Fresh verification](../commentary/verification.json) passed byte-identically against input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. Reading copy refreshed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## R2 pass-002 in progress

[Plan](redirect/r2-placement/plan.md) reviews defensive returns independent of selection after C2 acceptance. 19 GiB free and 380 KiB scratch.
## R2 redirect on pass-002

Incomplete. No ready leads. Zero proposed or accepted bytes. [Plan](redirect/r2-placement/plan.md), [exact ledger](redirect/r2-placement/ledger), [terminal rejection review](redirect/r2-placement/review.md) and [D1-RESIDUAL history](leads.json). The nine $60 bytes remain unknown at physical $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7 and $1A225. Ordered idle handlers and guarded exits have independent placement evidence. These seams admit an optional literal marker or spare return even after checking stack, order, alignment and indexed access. Two apparent next words reach unrelated internal steps without supporting selector or entry contract. No productive alternative test remains identified.

[Pass-002](disassembly-2.md) unchanged at 43,798 code, 218,353 non-code, 9 unknown. [Map](../maps/pass-002.json) and current state SHA-256 511bb59c3363930fb8b8e8758942417cf67e33b6dc71838437d93669e6a939a3. [Byte-identical verification](pass-002-verification.json) and [C2 readability](commentary-2.md) preserved. Editorial audit pending. [Scenarios](scenarios.json) reused, no execution changes to 4,423 starts and 9,474 instruction bytes including 3,640 edited-only. No toolkit issues found, see [report](toolkit-issues.md). Scratch 380 KiB, 19 GiB free.

## Coordinator rejection decision on pass-002

Accepted the [R2 review](redirect/r2-placement/review.md) after checking the [nine physical seams and 39 tables](redirect/r2-placement/ledger), [R1 controls](redirect/r1-dispatch/controls), [word comparisons](redirect/r1-dispatch/ledger) and [reading copy](../commentary/reading-after.asm). The seven post-array bytes have no common resume mechanism. DispatchInline pops both saved bytes, and direct tables end in indirect jumps. SetupMode0Idle instead occupies a defined slot. The apparent extra addresses enter WalkDepartureCurve during a partner update and LowestColumn after pointer setup. Their surrounding selectors and state do not support either entry. The lone pre-array byte at TickWinMarker lacks the independent guard found in TickPlayer and TickRisingSprite. EndActorHold already returns and no corresponding idle slot distinguishes the second byte. These findings limit particular contracts, without ruling out unobserved code. Repetition favors a convention but cannot distinguish a literal marker from a spare RTS. Neither forced execution nor generic data resolves this ambiguity. D1-RESIDUAL has no actionable successor. Reopen for an independently supported entry, exit convention or data use. Preserve the findings and resume redirect from pass-002 if that changes.

Current store and stock map validate with the configured binary. Both match the frozen commentary inputs and pass-002 byte for byte. C1-CONDITIONAL and C1-CURSOR remain verified Static. No classification changes after D2.

## Terminal handoff after round 2

ROM classification: 100.00% (262151 / 262160 bytes classified; 9 bytes unknown).

**Terminal incomplete.** Rounding hides the nine unresolved single bytes at file $00872, $008C8, $00994, $08B86, $0C2B0, $0DA3D, $10071, $124D7 and $1A225. The [disassembly checkpoint](disassembly-2.md) gives per-bank counts. See [R2 rejection review](redirect/r2-placement/review.md), [leads](leads.json), [progression](scenarios.json) and coordinator decision above. Physical instruction coverage remains 9,474 bytes including 3,640 seen only after edits. No toolkit issues found, see [report](toolkit-issues.md).

[Final editorial assessment](../commentary/editorial-audit.md), [audit](../commentary/audit.json) and [verification](../commentary/verification.json) supersede the interim C2 pending audit. Final source [game.asm](../commentary/source/game.asm) SHA-256 1a0bb33ad1b2ee264c4af9f0aeef2899b6d54e3db5f9033540c8fccbd266412b rebuilt byte-identically. [Reading copy](../commentary/reading-after.asm) matches current expansion. Checked both review partitions independently, 1,392 regions and 2,556 units spanning the full file with no pending entries. Checked the amended six-cell removal threshold and the filter passed by SaveHitColor separately from its stored color. No structural changes. Input identity unchanged.

[Archive options](../archive-options.json) checked against the toolkit selection contract and NES profile. Twelve additional documents retain both rounds and the historical commentary decisions. Three identical historical instruction copies are omitted from selection only. No archive, cleanup or publication performed. Free space 19 GiB, scratch 380 KiB.

## Round 3 disassembly, pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Complete under the user's explicit exception to structural proof for the nine remaining bytes only. The [pass-002 map](../maps/pass-002.json), current export and loaded store matched before editing. Their physical complement matched the authorized list exactly, below the ten-byte limit. These are half-open hex file ranges including the iNES header in the offset.

| PRG bank | Manual Data ranges |
|---|---|
| 0 | [$00872,$00873), [$008C8,$008C9), [$00994,$00995) |
| 4 | [$08B86,$08B87) |
| 6 | [$0C2B0,$0C2B1), [$0DA3D,$0DA3E) |
| 8 | [$10071,$10072) |
| 9 | [$124D7,$124D8) |
| 13 | [$1A225,$1A226) |

The user authorized generic Data of unknown meaning. Applied map.annotate with Manual provenance, confidence 0.5 to reflect ambiguity, IDs 1384–1392. All 1,383 earlier records remain identical. The [R2 review](redirect/r2-placement/review.md) and [bank contexts](leads.json) still apply to D1-RESIDUAL. Seven bytes after arrays, one before an array and one adjacent to a return each permit a literal marker or spare RTS. Structural interpretation remains blocked pending an independent use or entry. The exception makes no claim of execution or non-execution. No new research, gameplay or lead tests. [Coverage](scenarios.json) remains 4,423 starts and 9,474 instruction bytes including 3,640 edited-only.

Internal store totals are 43,798 code and 218,362 non-code, including nine Manual bytes. The 16-byte header, PRG banks 0–15 at 8,192 bytes each and CHR banks 0–127 at 1,024 bytes each are fully classified with zero unknown in each bank. PRG code counts in bank order are 3479, 0, 1254, 105, 3745, 0, 6997, 3314, 4608, 2222, 332, 0, 7713, 6092, 3929, 8. All remaining bytes are classified as non-code.

Configured server validation passed before and after annotation. Saved state, exported current map and [checkpoint](../maps/pass-003.json) share SHA-256 0cb29746de33ad5ddab54f60ce6e4a1fe6f11a43f503d4657106f40bde56cfe7. Stock validation and [verification](pass-003-verification.json) passed. [Generated source](../generated/pass-003/game.asm) rebuilt byte-identically to input SHA-256 45fdc3bb616e939708b7e3e499ac13c550e13d7a9337c440c424081975c33b1b. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Preserve the pass-002 commentary and audit before reviewing pass-003.

[D3 handoff](disassembly-3.md)

## R3 closure on pass-003

[Redirect handoff](redirect-3.md) confirms zero gaps and nine Manual Data exceptions. [Leads](leads.json) retain two verified and one blocked on interpretation, none ready. No new proposals. Final editorial audit pending.

## Round 3 terminal handoff on pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[D3](disassembly-3.md) took pass-002 to pass-003. The user's explicit structural proof exception covers only decimal physical offset and length pairs [[2162,1],[2248,1],[2452,1],[35718,1],[49840,1],[55869,1],[65649,1],[74967,1],[107045,1]]. Of the total, 262,151 bytes have prior structural support and nine are Manual generic Data of unknown meaning. Each $60 could be a literal or spare RTS. This distinction survives the [prior rejection review](redirect/r2-placement/review.md). No new reachability claim.

[C3](commentary-3.md) then [R3](redirect-3.md) both entered and left on pass-003. C3 retained the [C2 tree](round-2/commentary/) and reviewed all current source. R3 closed with no ready leads. C1-CONDITIONAL and C1-CURSOR remain verified. D1-RESIDUAL is resolved administratively only. No new lead IDs. See [history](leads.json) and [scenarios](scenarios.json).

Both maps validated. [Checkpoint verification](pass-003-verification.json) and [final source verification](../commentary/verification.json) matched input byte for byte. [Strict audit](../commentary/audit.json) passed for 1,392 regions and 2,556 units. Independently checked both full-file partitions and all map IDs, kinds and bounds. [Editorial findings](../commentary/editorial-audit.md) supersede pending status. [Reading copy](../commentary/reading-after.asm) refreshed. No toolkit issues found, see [report](toolkit-issues.md).

[Archive options](../archive-options.json) retain the exception, NES game profile and 18 additional documents. All 34 Markdown files accounted for under scripts/archive.py. The six omissions are duplicate historical instructions. No archive, cleanup or publication performed. Free space 19 GiB and scratch 380 KiB.
