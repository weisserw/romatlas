# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly in progress

Input is initialized state, no checkpoint or leads. Inspect and baseline pending.

## Round 1 disassembly · incomplete

ROM classification: 99.99% (65544 / 65552 bytes classified; 8 bytes unknown).

Internal Static code 13384, Data 19370, Text 22, Image 32768. Header 16/0, PRG 0–3 8188/4, 8191/1, 8189/3, 8192/0 and CHR 0–3 each 8192/0 classified/unknown. Fixed PRG [0,1,2,3]. Vector and dispatch closure, independent contracts and data review in [investigation](investigation.md), confidence .90–.97. Natural startup through 1-1, artificial 5-1, 9-4, ending, Game Over and Continue as recorded in [scenarios](scenarios.json). Sampled execution confirmed existing static paths. No incoming leads. Residual file bytes $01DE, $1EFE–1F00, $21CF and $5051–5053 need independent stub review.

map.validate OK, saved state.json and ../maps/current.json. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) validated and verified byte-identical, generated/pass-001/game.asm. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

PRG detailed counts for pass-001. Data includes text. Header and CHR contain only data and graphics.

PRG 0 code/data 2670 5518

PRG 1 code/data 4260 3931

PRG 2 code/data 3980 4209

PRG 3 code/data 2474 5718

Sampled execution coverage, unique ROM instruction starts in cov*.json. Natural 1074 artificial 1221 union 1397

Additional natural probes confirmed two-player selection and right disk ride. See alt1.log and disk1.log via scenarios.json. No new structural gaps.

## Round 1 · commentary in progress

Input pass-001 verified. No lead IDs consumed or produced in disassembly. Four fragments reserved for review.

## Round 1 · commentary complete

Input pass-001, unchanged map. Output [source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm) and [review](../commentary/review.json). All current-source regions have explanatory coverage, including the four unresolved gaps. 170 entries and 471 units checked. [Fresh verification](commentary1-verification.json) byte-identical and reading copy refreshed. Final editorial acceptance pending. No lead IDs consumed or created. No source ranges deferred.

[Handoff](../commentary/progress.md) and [redirect questions](../commentary/uncertainties.md). DiskCells occupies file $441A–4427, read through a one-byte bias. For redirect, inspect analogous indexed references crossing boundaries and compare the two possible jump tails to their live counterparts before reviewing the single-byte gaps. Classification unchanged at 65544/65552.

## Round 1 · redirect in progress

Input pass-001 and verified round 1 commentary. Review four residuals and related evidence.

## Round 1 · redirect complete

Input verified pass-001 and round 1 commentary. Unchanged 65544/65552 classified, 8 unknown. [Exact complement, contracts and dispositions](redirect/r1-tails/results.md), [leads](leads.json). Added round-tail $1EFE–1F00 and trigger-tail $5051–5053 ready for independent Static review. Six bytes proposed, zero accepted here. Added append-return $01DE and pause-return $21CF blocked. Fixed PRG [0,1,2,3]. Compared sibling stack and state contracts, biased indexed references, stream domains and neighboring dispatch. No observed entry claimed. Reused [progression](scenarios.json) including later rounds and ending. No new runtime scenario or map edits. No toolkit issues found ([report](toolkit-issues.md)). Next phase disassembly.

## Round 2 · disassembly in progress

Input pass-001. Ready round-tail and trigger-tail. Preserve blocked return records.

## Round 2 disassembly · pass-002 incomplete

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Input pass-001. [Independent decoding and byte counts](pass2.log) via [pass2.py](pass2.py) (omit save on replay), [original contracts](redirect/r1-tails/results.md) and [lead history](leads.json). Fixed CNROM PRG [0,1,2,3]. Verified two Static jumps at confidence 0.91. Their exact boundaries, local alternatives and complete return contracts favor code over embedded pointers. No caller or observation claimed. Targets and continuations already covered.

* round-tail verified. The exact three-byte gap $1EFE–1F00 targets the same entry as BEQ $A07F. Starting at round 0, 3 or 35 increments to 1, 4 or 36 and selects phase 3, 1 or 12. The first two exit via HideActors then ClearScreens and EnableDisplay, the last via RTS $A0CE. A single dispatch return suffices with no input register dependency.
* trigger-tail verified. The exact gap $5051–5053 duplicates $CFFB within the same tone/triangle/trigger split. Descriptor $5540 selects voice 5 at CPU $DB9A. D6 B1 schedules 12 ticks. B indexes sound 1 on voice 3, StartSound preserves Y, and $D2AA commits $DB9C to voice 5 before RTS.

All 168 internal regions have evidence. Code 13390, Data 19370, Text 22, Image 32768. PRG code/data including text/unknown and classified totals follow.

| Bank | Code | Data | Unknown | Classified |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 0 | 16 |
| PRG 0 | 2673 | 5518 | 1 | 8191 |
| PRG 1 | 4260 | 3931 | 1 | 8191 |
| PRG 2 | 3983 | 4209 | 0 | 8192 |
| PRG 3 | 2474 | 5718 | 0 | 8192 |
| CHR 0–3 each | 0 | 8192 | 0 | 8192 |

Reused [routes](scenarios.json) through disk, late stages, ending and loss. Boss unavailable. No new gameplay discriminator or debugger edits. Sampled instruction starts unchanged at 1074 natural, 1221 artificial, 1397 combined. Internal validation passed, state saved and current map exported. [Checkpoint](../maps/pass-002.json) validated and [rebuilt byte-identically](pass-002-verification.json). [Toolkit report](toolkit-issues.md) — no toolkit issues found.

Next refresh full commentary including BeforePlay and BeforeTriangle. For redirect, append-return file $01DE and pause-return file $21CF remain blocked. Neither new jump changes the two independent exits or branch destinations around these isolated $60 bytes. Reopen for evidence distinguishing a separate return from residue, such as a new control-flow origin or storage pattern. No unchanged retry advised.

## Round 2 · commentary in progress

Input pass-002. Carry round 1 review and revise both accepted jump fragments.

## Round 2 · commentary complete

Input verified pass-002. Preserved [round 1](round-1/commentary/) and prepared a fresh baseline. [Handoff](../commentary/progress.md), [review](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [byte-identical verification](commentary2-verification.json). All 170 entries and 471 units covered, including round-tail and trigger-tail. No deferred source or new leads. Editorial acceptance pending. Classification unchanged at 65550/65552. Redirect has [two blocked bytes](../commentary/uncertainties.md), append-return $01DE and pause-return $21CF. The new jumps supply neither with an entry.

## Round 2 · redirect in progress

Input pass-002 and matching verified commentary. Evaluate append-return and pause-return against primary evidence.

## Round 2 · redirect incomplete

Pass-002 and matching commentary. [Ledger and rejection review](redirect/r2-exits/results.md), [comparison](redirect/r2-exits/compare.log), [lead history](leads.json). Zero proposed or accepted. Fixed PRG [0,1,2,3], 65550/65552. File $01DE ($81CE) and $21CF ($A1BF) still ambiguous between independent returns and residue. Comparable classified exits have distinct control roles. No consistent sound epilogue or storage rule. A possible extra stack pop gives low $B6, excluding both. Later gameplay and ending previously visited. No ready leads or useful continuation found. Coordinator review pending.

## Round 2 · coordinator rejection review and final acceptance input

I accept the [redirect assessment](redirect/r2-exits/results.md) at pass-002. I checked [decoded edges, bytes and stack paths](redirect/r2-exits/compare.log), [word and indexed operand search](redirect/r1-tails/check.log) and the corresponding [source](../commentary/source/game.asm). AppendRaw has already returned. The next JSR destination starts one byte later. TogglePause exits via the balanced RequestSound or branches around the gap. The comparable HoldPlayerState and WaitAttractExit returns skip specific work, and HoldLoss has a dispatch role. None predicts an additional independent exit here. The potential second pull at RejectClimb leaves low byte $B6 after RTS from that specific call, excluding both $CE and $BF. This does not rule out every hypothetical entry. Unlike the accepted jumps, neither singleton specifies a destination or operation distinctive to its neighbors. A spare return and stray byte both fit. The data runs and alignment comparisons support no repeatable non-code boundary here. No justified revised test or ready lead remains. Structural outcome terminal incomplete, pending editorial acceptance and final checks. Correct the climb stack explanation in final review.

## Round 2 · final editorial acceptance

Pass-002 unchanged. [Editorial review](../commentary/editorial-audit.md) corrected the possible second PLA at RejectClimb and board address byte order. [Audit](../commentary/audit.json) passed for 170 entries and 471 units, byte-identical rebuild, refreshed [reading copy](../commentary/reading-after.asm). No deferred editorial work or lead changes. Classification still incomplete at 65550/65552. [Residual review](redirect/r2-exits/results.md) stands.

## Terminal handoff · round 2 · incomplete classification

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

Rounded only. [Pass-002](pass-002-verification.json) is final. The [lead history](leads.json) retains verified round-tail and trigger-tail and unresolved append-return ($01DE) and pause-return ($21CF). [Rejection review](redirect/r2-exits/results.md) accepted as above. No ready continuation. Execution evidence remains 1397 sampled instruction starts across natural and artificial routes. No toolkit issues found ([report](toolkit-issues.md)).

Revalidated internal and portable maps with the configured binary. Matched frozen state, checkpoint, ROM and current [source](../commentary/source/game.asm) hashes against [verification](../commentary/verification.json) and [audit](../commentary/audit.json). [Reading copy](../commentary/reading-after.asm) body matches the source. [Archive options](../archive-options.json) retain both redirect plans and conclusions and earlier commentary handoffs. Only redundant historical instruction copies are marked for omission. Checked all nine additional Markdown paths against scripts/archive.py and verified [US game metadata](gameplay.md). No archive, publication or cleanup performed.

## Round 3 · disassembly · pass-003

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

The user authorized Manual generic Data of unknown meaning for the exact pass-002 complement `[[478,1],[8655,1]]` in physical offset and length. File $01DE (PRG 0, CPU $81CE) follows AppendRaw's return. File $21CF (PRG 1, CPU $A1BF) is bypassed by the pause paths. Both remain ambiguous between an independent RTS and residue. Structural evidence covers 65550 bytes, with 2 manual exceptions at confidence 0. Header 16 proven, PRG 0 and 1 each 8191 proven plus 1 manual, PRG 2 and 3 and CHR 0–3 each 8192 proven. Zero unmapped per bank. No new execution or lead changes. append-return and pause-return remain structurally blocked.

[Handoff and prior evidence](manual-fallback.md). All 168 prior regions preserved. Validated, saved, exported and [verified byte-identically](pass-003-verification.json). No toolkit issues found ([report](toolkit-issues.md)). Refresh commentary with both uncertainties intact.

## Round 3 · commentary to redirect

Pass-003 unchanged. The [commentary handoff](../commentary/progress.md) reconciled 170 entries and 471 units. I checked the source delta against round 2. Only the manual headers and explanations at AfterAppend and PauseGap changed. [Verification](commentary3-verification.json) passed and the reading copy is current. No deferred ranges or new leads. Carry append-return and pause-return into the closing review only.

Evidence-only calculation before the exception, rounded to two decimals

ROM classification: 100.00% (65550 / 65552 bytes classified; 2 bytes unknown).

The [authorized fallback](manual-fallback.md) accounts for both remaining bytes in pass-003. The PRG distribution below separates static data from manual assignments.

| Physical PRG bank | Code | Static data | Text | Manual Data | Unmapped |
|---|---:|---:|---:|---:|---:|
| 0 | 2673 | 5518 | 0 | 1 | 0 |
| 1 | 4260 | 3915 | 16 | 1 | 0 |
| 2 | 3983 | 4209 | 0 | 0 | 0 |
| 3 | 2474 | 5712 | 6 | 0 | 0 |

Header 16 static data bytes. Each of four CHR banks has 8192 static image bytes. Execution remains at 1397 sampled instruction starts across the earlier [scenarios](scenarios.json).

## Round 3 · closing redirect

[Pass-003](../maps/pass-003.json) matches internal state. Sorted regions cover [0,65552) without gaps or overlaps. All 168 earlier regions remain intact. Unmapped complement `[]`. Structural evidence supports 65550 bytes. The only [Manual Data exceptions](manual-fallback.md) are file $01DE (PRG 0, CPU $81CE) and $21CF (PRG 1, CPU $A1BF), one byte each at confidence zero in fixed PRG [0,1,2,3].

The [round 2 review](redirect/r2-exits/results.md) still applies. [Decoded edges](redirect/r2-exits/compare.log) show AppendRaw already returns and the next call skips $81CE. TogglePause bypasses $A1BF or transfers its frame to RequestSound. These paths exclude fallthrough. Neither the exit comparisons nor storage patterns distinguish an independent RTS from residue at either byte. No reachability change. [Lead history](leads.json) retains both blocked questions and both verified jumps. No new tests, proposals, accepted bytes or ready leads in redirect. Final editorial acceptance pending.

## Round 3 · terminal handoff with authorized exception

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

This counts the [two Manual Data assignments](manual-fallback.md) at physical offset and length pairs `[[478,1],[8655,1]]` only by explicit user authorization. Evidence supports 65550 bytes. I checked the [rejection review](redirect/r2-exits/results.md) against the [word search](redirect/r1-tails/check.log), [exit comparisons](redirect/r2-exits/compare.log) and source. The adjacent exits need neither byte and the possible extra stack pull would produce a different low return byte. Those findings leave both an independent RTS and residue possible. No new proof, gameplay, ready [leads](leads.json) or changes in reachability.

Final [pass-003](pass-003-verification.json) and [commentary](../commentary/verification.json) rebuilt byte-identically. The configured binary validated both maps. Internal state, current export, frozen commentary baseline and pass-003 agree. The unchanged input hash matches workspace.json. [Final editorial review](../commentary/editorial-audit.md) and [strict audit](../commentary/audit.json) passed. Independently checked all 170 regions and 471 units through EOF, source locations, hashes and the refreshed [reading copy](../commentary/reading-after.asm). No pending editorial work. No toolkit issues found ([report](toolkit-issues.md)).

Checked scripts/archive.py selection against all Markdown paths. [Archive options](../archive-options.json) preserve ten additional documents including the exception record and earlier conclusions. Six identical historical instruction copies are marked for omission. Rechecked the [game metadata](gameplay.md) against NesCartDB and [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/q-bert.aspx/). No archive execution, publication or cleanup.
