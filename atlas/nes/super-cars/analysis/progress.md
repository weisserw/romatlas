# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Initialized input, no baseline or prior checkpoint, no incoming leads.

### Round 1 disassembly · pass-001 · incomplete

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

Code 25050, non-code 106031 including header. All 665 regions have evidence. Sampled execution covers 4573 distinct physical opcode positions (4310 natural), spanning 9766 instruction bytes (9200 natural). No commentary review yet.

| PRG 8 KiB | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 4390 | 3800 | 8190 | 2 |
| 1 | 516 | 7676 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 864 | 7328 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 2518 | 5674 | 8192 | 0 |
| 11 | 1060 | 7132 | 8192 | 0 |
| 12 | 3490 | 4700 | 8190 | 2 |
| 13 | 549 | 7643 | 8192 | 0 |
| 14 | 5992 | 2199 | 8191 | 1 |
| 15 | 5671 | 2519 | 8190 | 2 |

Unknown file offsets inclusive $01399 $01A11 $1830A $1830B $1CC43 $1FD90 $1FD91

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. Internal map validated and saved, exported [current](../maps/current.json) equals [frozen map](../maps/pass-001.json). Map SHA-256 389c9cf20077a39d295a36d88e28b647a716bfc37e0e318a41e25508fac32c46. [Generated assembly](../generated/pass-001/game.asm).

No incoming leads. [Investigation](investigation.md) details vectors, static flow, indirect handlers, CHR transfers, table inspections and overlap at $E77A. [Scenarios](scenarios.json) include natural class 1 track 1, turning, pause, specs, sales and garage, artificial class 3 track 9, crash, season and trophy states. [Toolkit issue NES-01](toolkit-issues.md) concerns debugger buttons. Next is full source commentary followed by redirect on three isolated RTS bytes, the page 6 store and monitor prefix. No terminal assessment.

## Round 1 · commentary in progress

Input pass-001 verified identical. Coordinator confirmed 131081 unique classified bytes. Seven bytes deferred to redirect after current-source review.

[Commentary handoff](handoffs/round-1-commentary.md) on pass-001 reviewed 670 spans with fresh byte-identical verification. Coordinator checked the season tests, decimal account update (corrected credit versus reset), stripe overlap, fixed-point two-axis contact and sorted object search in the reading copy. No new lead IDs.

## Round 1 · redirect in progress

Input pass-001 and round 1 commentary, five open spans. Investigate structural evidence separately from live use.

[Redirect plan](redirect/r1-contracts/plan.md) checks duplicate tails, stack and direction contracts and monitor patch destinations against pass-001.

### Round 1 redirect • pass-001 • incomplete

ROM classification: 99.99% (131081 / 131088 bytes classified; 7 bytes unknown).

[Review](redirect/r1-contracts/review.md) combined parallel collision rollbacks, paired scroll axes, jump tails, caller stacks and monitor patch destinations. [Handoff](handoffs/round-1-redirect.md) proposes five bytes across R1-TRAVEL, R1-SCROLL, R1-MENU and weaker R1-ACCOUNT. R1-PREFIX blocked. No new acceptances, runtime samples or toolkit issues. [NES-01](toolkit-issues.md) remains a confirmed nonblocking API mismatch. [Counts](pass1/counts.md), 665 annotated regions and [verification](pass-001-verification.json) unchanged.

## Round 2 · disassembly in progress

Input pass-001 and round 1 redirect. Independent review of R1-TRAVEL, R1-SCROLL, R1-MENU and R1-ACCOUNT. R1-PREFIX deferred.

## Round 2 disassembly · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Code 25055, non-code 106031 including header. All 669 regions have evidence. Sampled execution reused from pass-001 covers 4573 opcode positions (4310 natural), spanning 9766 instruction bytes (9200 natural).

| PRG 8 KiB | Code | Non-code | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 4392 | 3800 | 8192 | 0 |
| 1 | 516 | 7676 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 0 | 8192 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 0 | 8192 | 8192 | 0 |
| 6 | 864 | 7328 | 8192 | 0 |
| 7 | 0 | 8192 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 0 | 8192 | 8192 | 0 |
| 10 | 2518 | 5674 | 8192 | 0 |
| 11 | 1060 | 7132 | 8192 | 0 |
| 12 | 3492 | 4700 | 8192 | 0 |
| 13 | 549 | 7643 | 8192 | 0 |
| 14 | 5993 | 2199 | 8192 | 0 |
| 15 | 5671 | 2519 | 8190 | 2 |

Unknown file offsets inclusive $1FD90 $1FD91

R1-TRAVEL, R1-SCROLL, R1-MENU and R1-ACCOUNT verified as static code (+5 bytes) by [contract and alignment tests](pass2/review.md). R1-PREFIX blocked on monitor entry versus data. Reused [scenario ledger](scenarios.json) through class 3 and trophy, no new execution. All prior regions retained. Validated, saved and exported state equals [pass-002](../maps/pass-002.json), [byte-identical rebuild](pass-002-verification.json). [NES-01](toolkit-issues.md) input workaround remains available, no new issues. Next review current source including all four new fragments and retain prefix uncertainty.

## Round 2 · commentary in progress

Input pass-002 verified identical. Five new static code bytes. Preserve round 1 review and distinguish observed LDA from static BIT in uncertainty notes.

[Round 2 commentary](handoffs/round-2-commentary.md) verified identical with 670 reviewed entries. Coordinator checked all four fragments, their entry qualifications and the object clipping and column stride path. No new leads.

## Round 2 · redirect in progress

Input pass-002, R1-PREFIX and round 2 commentary. Review remaining monitor entry under evidence policy.

### Round 2 redirect · pass-002 · incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

[Handoff](handoffs/round-2-redirect.md) and [rejection review](redirect/r2-prefix/review.md). Common A=0 entry, BRK return alignment, palette use and local sums leave R1-PREFIX unresolved at $1FD90–91. No new proposals, annotations or runtime samples. [Counts](pass2/counts.md) and [verification](pass-002-verification.json) unchanged. [NES-01](toolkit-issues.md) remains one confirmed nonblocking documentation mismatch. No new issues.

### Coordinator rejection review · pass-002

Inspected [entry bytes, stores and palette operands](redirect/r2-prefix/results.txt), [decoder output](redirect/r1-contracts/views.txt), [monitor writes](redirect/r1-contracts/results.txt) and the corresponding menu, monitor and stripe paths in the reading copy. Accept the [limited rejection](redirect/r2-prefix/review.md). Both jumps establish the destination and zero accumulator but the actual three-byte instruction consumes the aligned STA opcode. BRK has vector zero with no supported trampoline. Unlike the stripe overlap there is no independently supported second continuation. A hypothetical replacement would not classify the stored bytes. The palette routine uses separate immediates, and neither sparse prelude nor checksum tests justify a generic data extension against the entry evidence. No narrower supported claim or discriminating test remains. Earlier progression reached trophy and restart logic is understood. No ready lead or interrupted investigation. Proceed to final editorial acceptance with classification incomplete.

## Terminal handoff · round 2 · classification incomplete

ROM classification: 100.00% (131086 / 131088 bytes classified; 2 bytes unknown).

Rounding masks the two remaining bytes at physical $1FD90–91, fixed CPU $FD80–81. [Per-bank counts](pass2/counts.md) include 25,055 code and 106,031 non-code bytes. [Pass-002](pass-002-verification.json) is the final checkpoint. Internal and portable maps both passed validation and match the commentary baseline. [Disassembly](handoffs/round-2-disassembly.md) verified four static proposals. [Redirect](handoffs/round-2-redirect.md) and [terminal review](redirect/r2-prefix/review.md) leave R1-PREFIX unresolved. No ready [leads](leads.json). Reopen only with discriminating evidence or a justified changed inference. [Scenarios](scenarios.json) distinguish ordinary and edited routes. Sampled instruction coverage remains 9,766 bytes, including 9,200 from ordinary play.

[Current commentary](../commentary/progress.md) passed [editorial acceptance](../commentary/editorial-audit.md) and the [audit](../commentary/audit.json) with 670 reviewed regions, 751 unit records and a byte-identical rebuild. [Reading copy](../commentary/reading-after.asm) refreshed. [NES-01](toolkit-issues.md) is a confirmed nonblocking input API documentation mismatch. [Document choices](../archive-options.json) retain both rounds' results and supporting plans. Only superseded copies of commentary instructions were designated for omission. No archive, cleanup or publication performed.

## Round 3 disassembly · pass-003 · complete under the batch exception

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

Of 670 regions, 669 retain their original evidence for 131086 bytes (25055 code and 106031 non-code including the header). The other 2 bytes are a user-authorized batch fallback. Mapped non-code totals 106033 bytes including this exception. No new execution evidence. [Prior scenarios](scenarios.json) sampled 9766 instruction bytes, 9200 during ordinary play.

The internal pass-002 state matched the checkpoint and current export. Independent physical byte coverage across the whole image left exactly decimal `[[130448,2]]`, within the 10-byte cap. The user waived structural proof solely for that range, file $1FD90–91, fixed bank 15 at CPU $FD80–81 with slots [*,*,14,15]. Added region 670 via `map.annotate` as unlabeled generic Data, Manual provenance, confidence 0.0, meaning unknown. All earlier annotations remain unchanged.

[R1-PREFIX](redirect/r2-prefix/review.md) remains structurally ambiguous. Two jumps target $FD80 but the stored instruction overlaps the setup store and reaches BRK without an established handler. No independent data format was found. The [blocked hypothesis](leads.json) stays on record. The administrative fallback makes no execution or reachability claim. No investigation or gameplay repeated.

| PRG 8 KiB | Code | Supported non-code | Manual fallback | Classified | Unknown |
|---|---:|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 | 0 |
| 0 | 4392 | 3800 | 0 | 8192 | 0 |
| 1 | 516 | 7676 | 0 | 8192 | 0 |
| 2 | 0 | 8192 | 0 | 8192 | 0 |
| 3 | 0 | 8192 | 0 | 8192 | 0 |
| 4 | 0 | 8192 | 0 | 8192 | 0 |
| 5 | 0 | 8192 | 0 | 8192 | 0 |
| 6 | 864 | 7328 | 0 | 8192 | 0 |
| 7 | 0 | 8192 | 0 | 8192 | 0 |
| 8 | 0 | 8192 | 0 | 8192 | 0 |
| 9 | 0 | 8192 | 0 | 8192 | 0 |
| 10 | 2518 | 5674 | 0 | 8192 | 0 |
| 11 | 1060 | 7132 | 0 | 8192 | 0 |
| 12 | 3492 | 4700 | 0 | 8192 | 0 |
| 13 | 549 | 7643 | 0 | 8192 | 0 |
| 14 | 5993 | 2199 | 0 | 8192 | 0 |
| 15 | 5671 | 2519 | 2 | 8192 | 0 |

Internal validation passed before and after annotation. Saved state and portable export match [pass-003](../maps/pass-003.json), SHA-256 `043d8aa4cd1e3826fe07953d0bb30eb52fa8afd36480bc05b372e279c5545b6d`. Checkpoint map validation passed and [verification](pass-003-verification.json) confirmed a byte-identical rebuild. [NES-01](toolkit-issues.md) remains nonblocking. No new findings. Hand off to commentary to reconcile the new region and retain its uncertainty.

[Round 3 disassembly handoff](handoffs/round-3-disassembly.md)

## Round 3 · commentary review · pass-003

The first [commentary handoff](handoffs/round-3-commentary.md) covered all 670 regions and verified byte-identically. Coordinator checked the Manual prefix, monitor transfer counters, projectile offsets, impulse components and lap gates. Returned two inclusive speed thresholds to commentary for correction in the listing and inventory. No lead changes.

The [revised commentary](handoffs/round-3-commentary.md) retains 284 distinct units and reviews the pair separately as region 670. Confirmed the inclusive comparisons, copy destinations and refreshed [verification](../commentary/verification.json). No deferred ranges. Input and output checkpoint pass-003.

## Round 3 · redirect closure · pass-003

No open-ended investigation authorized. Confirm the empty complement and retain R1-PREFIX as unresolved in meaning.

[Redirect closure](handoffs/round-3-redirect.md) confirmed all 669 prior regions unchanged and the sole Manual addition covering exactly the prior two-byte gap. Physical complement now empty. No redirect proposals or acceptances. Retained the [round 2 rejection review](redirect/r2-prefix/review.md) and blocked R1-PREFIX unchanged. Coordinator editorial acceptance and verification pending.

## Terminal handoff · round 3 · pass-003

ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown).

The map is complete under the user's batch exception. Structural evidence covers 131,086 bytes. The user authorized only decimal `[[130448,2]]` as generic Manual Data of unknown meaning. The two bytes at $1FD90–91 remain ambiguous because decoding at the common jump target crosses into setup and no independent field format explains them. R1-PREFIX remains unresolved in the [lead history](leads.json). No new leads. The [scenario record](scenarios.json) remains unchanged.

[Disassembly and counts](handoffs/round-3-disassembly.md) · [commentary](handoffs/round-3-commentary.md) · [redirect closure](handoffs/round-3-redirect.md). Internal and portable maps validated. [Checkpoint verification](pass-003-verification.json) and [final source verification](../commentary/verification.json) both matched the input. The [editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed for all 670 regions and 751 unit records. [Reading copy](../commentary/reading-after.asm) refreshed. [NES-01](toolkit-issues.md) remains one confirmed nonblocking documentation mismatch.

[Archive options](../archive-options.json) preserve the waiver, game metadata and final records. Only superseded commentary instruction copies are marked for omission. No archive, cleanup or publication performed.
