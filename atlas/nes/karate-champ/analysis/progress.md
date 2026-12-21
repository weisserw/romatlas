# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Initialized workspace, no prior checkpoint or incoming leads. Baseline pending.

### Pass 001 · incomplete

ROM classification: 99.99% (65548 / 65552 bytes classified; 4 bytes unknown).

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte_identical true, map.validate ok. [Internal](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json), [source](../generated/pass-001/game.asm). [Investigation](investigation.md) records static roots, data review and next questions. No incoming leads. [Gameplay](gameplay.md) and [scenarios](scenarios.json) cover title, natural combat, artificial late arena, bonus, loop, terminal and versus.

|Physical region|Code|Data including Image/Text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|6997|1195|0|
|PRG 1|5502|2686|4|
|PRG 2|393|7799|0|
|PRG 3|0|8192|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|Total|12892|52656|4|

334 structural annotations. [Fetch sample](../traces/pass1-fetch.json) includes 1578 natural PCs plus 654 additional artificial PCs, 4610 bytes of observed instructions. Remaining 8282 code bytes Static. No editorial review yet. Unknown file $381C-$381E and $3C7E in sound driver need redirect review. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 commentary active

Input pass-001 verified above. No formal lead IDs produced by disassembly. Two sound questions recorded in investigation.

### Round 1 commentary handoff

Pass-001 current-source readability complete. [Review and scope](../commentary/progress.md), [reading](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json). All 336 regions reviewed, 472 distinct units. [Questions](../commentary/uncertainties.md) for redirect remain the PRG 1 slot and isolated zero, four bytes total. No classification changes or final audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

### Round 1 redirect active

Input pass-001 with verified round 1 commentary. No prior lead IDs.

### Round 1 redirect handoff · r01-sound

Input and output pass-001 unchanged. Verified commentary and byte-identical checkpoint retained. No incoming IDs. [Leads](leads.json) added R1-slot ready for independent disassembly validation (three bytes Static Code proposed), R1-zero blocked (one byte). Zero bytes newly accepted, four still unknown. [Review, ledger and next recipe](redirect/r01-sound/review.md) adds service stride and stack-array constraints, whole stream walk, control scan, rejection review and progression assessment. No unresolved productive investigation beyond review of the proposal. No toolkit issues found.

## Round 2 — disassembly active

Input pass-001. Independently test R1-slot. Keep R1-zero separate.

### Pass 002 · incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 bytes unknown).

Rounded from 99.99847%. [Investigation](investigation.md#pass-002--independent-slot-review) verifies R1-slot as Static Code, +3 bytes. R1-zero remains blocked, file $3C7E (CPU $BC6E). [History](leads.json). Review NullAudioSlot in commentary, revisit the zero only on a new separator convention, consumer or entry constraint. [Scenarios](scenarios.json) reused including arena wrap and game over. No new fetches. Observed code 4610 bytes, Static 8285. Confirmed all 334 original annotations retained among 335. map.validate ok, [state](state.json), [export](../maps/current.json), [snapshot](../maps/pass-002.json), [generated](../generated/pass-002/game.asm), [verification](pass-002-verification.json) byte_identical true. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

|Physical region|Code|Data including Image/Text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|6997|1195|0|
|PRG 1|5505|2686|1|
|PRG 2|393|7799|0|
|PRG 3|0|8192|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|Total|12895|52656|1|

### Round 2 commentary active

Input pass-002. Carry valid prior review and update affected dependencies.

### Round 2 commentary handoff

Pass-002 current-source readability complete, 336 entries and 475 distinct units. [Scope](../commentary/progress.md), [reading](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json), [prior commentary](round-1/commentary/). R1-slot documented as NullAudioSlot. [R1-zero](../commentary/uncertainties.md) remains unknown at file $3C7E, one byte. No new leads, classification changes or final audit. No toolkit issues found.

### Round 2 redirect active

Input pass-002 and refreshed commentary. R1-slot accepted. Review remaining R1-zero against prior evidence.

### Round 2 redirect handoff · incomplete

[Pass-002](../maps/pass-002.json), [review and exact ledger](redirect/r02-parser/review.md), [leads](leads.json), [scenarios](scenarios.json). Only file $3C7E CPU $BC6E PRG 1 remains unknown. Compared shared music dispatcher and triangle bias against generic data and BRK alternatives. Neither resolves the isolated zero. No new proposals, accepted bytes, execution or pending tests. No toolkit issues found. Coordinator review pending.

### Coordinator rejection review and final acceptance

Pass-002. I accept [the round 2 review](redirect/r02-parser/review.md) after checking the [control and stream results](redirect/r01-sound/results.txt), [walk](redirect/r01-sound/check.py), vectors and current assembly. ParseEffect loops via an unconditional jump, ParseNote has no corresponding interposed byte, and handler pulls remove whole return pairs. The bounded stream walk rules out a need for this zero in the traversed streams only. Neither the separate mapper latch with its own store nor the repeated service jump template establishes a data convention at $BC6E. A BRK signature could overlap the next opcode because reset reinitializes the stack, but that possibility alone supplies no trap contract. Isolation supports the exact one-byte boundary without resolving code versus generic data. No supported narrower claim, further distinguishing test or missed progression shortcut identified. R1-zero exhausted on present evidence. No ready IDs. Final editorial acceptance active.

## Terminal handoff — classification incomplete

ROM classification: 100.00% (65551 / 65552 bytes classified; 1 byte unknown).

Rounding only. Pass-002 remains final with 12,895 code and 52,656 data bytes. [R1-slot verified and R1-zero unresolved](leads.json). See [rejection review](redirect/r02-parser/review.md) for the isolated $00 at file $3C7E, PRG 1, CPU $BC6E. No ready lead, pending test or unfinished worker. Reopen if an independent access, entry contract or placement pattern supports a distinction.

Both current map and internal store validated with the configured binary. Confirmed checkpoint, frozen map and state matches, exact non-overlapping complement, original input hash and current source digest. [Editorial audit](../commentary/editorial-audit.md) passed all 336 regions, 623 records across 475 distinct units. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) current. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) retain both redirect plans and reviews plus prior commentary findings. Only duplicate prior instructions omitted among extra Markdown files. No archive, cleanup or publication performed.

## Round 3 disassembly handoff · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user waived further research and proof for precisely the remaining pass-002 physical range `[[15486,1]]`. Independent coverage and analysis.unknown agreed. [R1-zero](investigation.md#pass-003) is classified as generic Manual Data by authorization at file $3C7E, PRG 1, CPU $BC6E. Prior ambiguity between data and BRK remains. Meaning unknown. Annotation 336 is the sole addition, with all 335 prior annotations unchanged. No new gameplay or research. Execution evidence unchanged at 4610 Observed code bytes and 8285 Static.

|Physical region|Code|Data including Image/Text|Unknown|
|---|---:|---:|---:|
|Header|0|16|0|
|PRG 0|6997|1195|0|
|PRG 1|5505|2687|0|
|PRG 2|393|7799|0|
|PRG 3|0|8192|0|
|CHR 0|0|8192|0|
|CHR 1|0|8192|0|
|CHR 2|0|8192|0|
|CHR 3|0|8192|0|
|Total|12895|52657|0|

[Reloaded state](state.json) and [export](../maps/current.json) validated and identical to [checkpoint](../maps/pass-003.json). [Fresh assembly](../generated/pass-003/game.asm) [verified byte-identical](pass-003-verification.json). Input SHA-256 unchanged. [Toolkit report](toolkit-issues.md) — no toolkit issues found. Classification complete under the authorized exception. Current-source commentary and editorial acceptance pending.

### Round 3 commentary handoff · pass-003

[Current-source readability](../commentary/progress.md) complete for all 65,552 bytes. Preserved [pass-002 commentary](round-2/commentary/) and reconciled 336 regions and 623 records covering 475 distinct units. [BetweenEvents](../commentary/source/game.asm#L8992) documents the user-authorized generic zero and remaining BRK ambiguity. [Other uncertainties](../commentary/uncertainties.md) retained. No deferred source ranges or new structural questions. [Verification](../commentary/verification.json) byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. Redirect and coordinator editorial acceptance pending.

### Round 3 redirect closure · pass-003

[State](state.json), [current map](../maps/current.json) and [pass-003](../maps/pass-003.json) agree. Sorted coverage spans [0, 65552) exactly once across 336 regions. Unknown complement `[]` (0 bytes). All 335 prior regions match pass-002. Only [BetweenEvents](../commentary/source/game.asm#L8992), file $3C7E, PRG 1, CPU $BC6E, changed classification by user exception to generic Manual Data.

[Prior review](redirect/r02-parser/review.md) still applies. The parser jump and next entry fix the bounds but leave BRK possible. [R1-zero](leads.json) closed by authorization with meaning unresolved. [Current commentary](../commentary/progress.md) reports no deferred scope. No ready leads, new investigations or pending tests. Coordinator editorial acceptance pending.

## Round 3 terminal handoff · pass-003 accepted under the user exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

Evidence supports 65,551 bytes, including 12,895 code and 52,656 data. The remaining physical range `[[15486,1]]` is generic Manual Data solely by explicit user authorization. The isolated zero could still be BRK. Its meaning is unknown. [Prior rejection review](redirect/r02-parser/review.md) remains sound. The bounded stream results and unconditional parser jump do not discriminate the two roles. [R1-zero](leads.json) closed by exception. No new lead, research or pending phase.

Validated [state](state.json) and [current map](../maps/current.json) against the unchanged input. Both match [pass-003](../maps/pass-003.json) and the commentary baseline. [Generated checkpoint](pass-003-verification.json) and [annotated source](../commentary/verification.json) both rebuilt byte-identically. The [strict editorial audit](../commentary/audit.json) passed 336 regions and 623 records, with 475 distinct units. [Reading copy](../commentary/reading-after.asm) checked against source. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

[Archive options](../archive-options.json) preserve the exception, NES description, redirect reviews and prior commentary findings. Only superseded instruction copies omitted among extra Markdown files. Disk space sufficient and no workspace scratch directory present. No archive, deletion or publication performed.
