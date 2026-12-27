# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly in progress
Input initialized workspace, no baseline/checkpoint or incoming leads.

Verified raw baseline once (maps/baseline.json, generated/baseline, map SHA256 8d309324719e3dea2a507367c153b916ff7b9c737156b4b9314bde58c06b57f1). No classification imported. MMC1 reset at $BFB0 in [0,1,30,31], NMI $C02F, IRQ $FFDB. 33 candidates from bounded static discovery at these vectors. Title and password exploration underway.

## Disassembly pass 001 — incomplete

ROM classification: 100.00% (262152 / 262160 bytes classified; 8 bytes unknown).

Code 34220, data including text and header 227932. 1047 regions with evidence. Observed 5423 unique opcode starts (11503 instruction bytes), including 3251 starts in natural windows. No editorial review yet.

Unresolved single bytes (file hex, 16 KiB pair and CPU address) $280CC (A:$80BC), $387A8 (E:$8798), $3A363 (E:$A353), $3A36F (E:$A35F), $3B7C2 (E:$B7B2), $3BCB0 (E:$BCA0), $3BFA5 (E:$BF95), $3C094 (F:$C084).

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3647 | 4544 | 8191 | 1 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3527 | 4664 | 8191 | 1 |
| 29 | 6959 | 1228 | 8187 | 5 |
| 30 | 7752 | 439 | 8191 | 1 |
| 31 | 6607 | 1585 | 8192 | 0 |

[Pass 001 evidence, remaining tests and handoff](d1/handoff.md). No incoming leads. Verified vectors, dispatch tables, static paths, generic records and broad gameplay including artificial ending, duel and battle. Initial title input and password blink failures superseded by successful tests in [scenarios](scenarios.json). Unresolved isolated RTS/RTI roles require structural review. [Internal state](state.json), [export](../maps/current.json), [checkpoint](../maps/pass-001.json) and [byte-identical verification](pass-001-verification.json) saved. [Toolkit issues](toolkit-issues.md) records one confirmed input diagnostic bug, NES-01, with workaround. No blocker.

## Round 1 — commentary in progress
Input pass-001, no lead IDs. Coordinator verified classified union and checkpoint hash and reported the rounded percentage with eight unknown bytes.

[Commentary handoff](c1/handoff.md) completed on pass-001 with 1055 reviewed regions and 1650 units, no lead IDs. [Verify](../commentary/verification.json) and reading refreshed, byte-identical. Final editorial audit reserved.

## Round 1 — redirect in progress
Input pass-001 with eight isolated returns and [commentary questions](../commentary/uncertainties.md).

[Round 1 redirect](redirect/r1/handoff.md) on pass-001 finished. [R1-01 through R1-05](leads.json) propose seven static RTS suffixes for independent review. R1-06 remains blocked, with no discriminating interrupt contract for $C084. Zero new accepted bytes. Exact complement unchanged at eight. Existing byte-identical verification and scenario checklist reused. [Toolkit report](toolkit-issues.md) has one confirmed diagnostic bug NES-01 and no blocker.

## Round 2 — disassembly in progress
Input pass-001, review R1-01 through R1-05 independently. R1-06 held separately.

## Disassembly pass 002 — incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).

Internal map has 1054 regions with evidence, 34227 code and 227932 data bytes including header and text. [Independent review](d2/handoff.md) verified R1-01 through R1-05 as seven Static RTS suffixes using routine bounds, stack contracts and comparative layout. R1-06 still blocked at file $3C094, resident $C084, ambiguous interrupt stub or residue. No further connected gaps. [Scenarios](scenarios.json) reused through wedding, battle and duel. Unchanged execution coverage of 5423 opcode starts (11503 bytes), including 3251 natural starts. Commentary refresh pending.

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3648 | 4544 | 8192 | 0 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3528 | 4664 | 8192 | 0 |
| 29 | 6964 | 1228 | 8192 | 0 |
| 30 | 7752 | 439 | 8191 | 1 |
| 31 | 6607 | 1585 | 8192 | 0 |

Loaded and validated the [internal map](state.json) with seven additions, saved and [exported](../maps/current.json). [Pass-002 checkpoint](../maps/pass-002.json) matches both. [Byte-identical verification](pass-002-verification.json) passed. [Toolkit report](toolkit-issues.md) unchanged, one confirmed diagnostic bug NES-01 with workaround, no blocker.

## Round 2 — commentary in progress
Input pass-002. Coordinator confirmed the single residual and reported percentage. Carry forward pass-001 review with R1-01 through R1-05 changes.

[Round 2 commentary](c2/handoff.md) verified byte-identical on pass-002, reading refreshed, 1055 regions and 1657 units reviewed. Preserved round 1. No new lead IDs.

## Round 2 — redirect in progress
Pass-002, consider R1-06 independently against the accepted structural standard.

[Round 2 redirect and rejection review](redirect/r2/handoff.md) on pass-002 reassessed [R1-06](leads.json) by comparing the timing helpers, IRQ templates, double returns and data consumers. No ready leads, zero bytes proposed or accepted. Sole residual $3C094, resident $C084, possible spare RTI or stray data. [Scenarios](scenarios.json) and [byte-identical verification](pass-002-verification.json) unchanged. [Toolkit report](toolkit-issues.md) records one confirmed diagnostic bug with workaround. Coordinator review pending.

### Coordinator rejection review and final acceptance in progress

I accept the [R1-06 review](redirect/r2/handoff.md). Checked [raw seams, destinations, operands and template differences](redirect/r2/results.txt), [interrupt vectors](redirect/r1/results.txt), [JMP/RTS controls](d2/check.txt) and current LaunchBattle, VerticalBlank, WaitFrame and CopyBattleWalls. The consecutive calls independently pin the starts on either side. The taken tick branch repeats the comparison and the other path consumes the subroutine frame. A separate RTI would be legal with an interrupt frame, even without demonstrated use. The repeated reset template predicts one RTI between JMP and its helper, with only the helper page varying. It does not predict an additional exit after an RTS. The timing association alone leaves both a spare stub and residue plausible. No discriminating data field or repeated padding layout fits. Thus neither the accepted tail-return argument nor generic non-code evidence extends to this byte. No productive revised test remains. Terminal structural outcome incomplete on pass-002 with only $3C094 unknown. Proceed to final editorial acceptance.

## Terminal handoff — round 2, pass-002, structural classification incomplete

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 byte unknown).

The display rounds up. Physical $3C094 in PRG bank 30 is unresolved. Classified totals are 34,227 code and 227,932 other bytes, including 1,777 text and the 16-byte header. Observed 5,423 opcode starts over 11,503 bytes including artificial scenarios, with 3,251 natural starts. No new observations in round 2. [Scenarios](scenarios.json) include the ending under edited conditions. [Lead history](leads.json) has R1-01 through R1-05 verified, R1-06 unresolved with no actionable next test after [rejection review](redirect/r2/handoff.md) and coordinator inspection above. A demonstrated alternate interrupt layout or independently bounded data record could reopen that decision.

[Checkpoint](../maps/pass-002.json), [current map](../maps/current.json), [internal state](state.json) and frozen commentary inputs match SHA-256 7cc4f20f3cb03d1dc7bf623ff19eea5818e807fed5f282d210f269aff8025989. Both map validators passed. [Checkpoint verification](pass-002-verification.json), [current source verification](../commentary/verification.json) and [final audit](../commentary/audit.json) passed byte-identically. [Editorial review](../commentary/progress.md) covers all 1055 regions and 1657 units. [Reading copy](../commentary/reading-after.asm) matches the final assembly. [Uncertainties](../commentary/uncertainties.md) remain in resource formats and script meanings. [Toolkit report](toolkit-issues.md) records one confirmed diagnostic bug NES-01, worked around using complete controller arrays. No workflow blocker.

[Archive options](../archive-options.json) preserve the [verified game profile](gameplay.md), phase handoffs, investigations, plans and historical editorial results. The three omitted files are duplicate round-one operating instructions. All 14 additional Markdown paths accounted for under the archive selection contract. No archive or publication performed. Scratch 7 MiB, 21 GiB free.

## Round 3 disassembly — pass-003 with one authorized exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The user's batch exception to structural proof covers only the exact pass-002 complement `[[245908,1]]` (decimal file offset and length), physical [$3C094,$3C095) including the iNES header. Before writing, state and export matched pass-002. Unique coverage left one byte, within the ten-byte limit. In PRG bank 30 this is resident $C084 with effective slots [unknown, unknown, 30, 31]. Region 1055 records generic Data of unknown meaning via map.annotate, Manual confidence 0. The [R1-06 rejection review](redirect/r2/handoff.md) stands. The RTS at $C083 and called entry at $C085 fix the bounds, but $40 could be a spare RTI or incidental residue. No new structural or execution evidence. The exception accounts for one byte of the total. The other 262159 retain their original evidence.

All 1054 earlier regions are unchanged. Totals are 34227 code and 227933 other bytes including header and text. [Scenarios](scenarios.json) unchanged, 5423 observed opcode starts including 3251 natural starts. Loaded and validated [state](state.json) before and after annotation. Saved state, [export](../maps/current.json) and [pass-003](../maps/pass-003.json) match SHA-256 c25d0782ba9ae1bb16560882ac2353da2ca6d2fd0cafc974194db3ffd1910dae. Checkpoint validation and [byte-identical verification](pass-003-verification.json) passed against unchanged input. [Toolkit report](toolkit-issues.md) unchanged, NES-01 has a workaround. Next phase is commentary refresh for pass-003.

| Physical 8 KiB PRG | Code | Data | Classified | Unknown |
|---|---:|---:|---:|---:|
| Header | 0 | 16 | 16 | 0 |
| 0 | 0 | 8192 | 8192 | 0 |
| 1 | 64 | 8128 | 8192 | 0 |
| 2 | 0 | 8192 | 8192 | 0 |
| 3 | 64 | 8128 | 8192 | 0 |
| 4 | 0 | 8192 | 8192 | 0 |
| 5 | 64 | 8128 | 8192 | 0 |
| 6 | 0 | 8192 | 8192 | 0 |
| 7 | 613 | 7579 | 8192 | 0 |
| 8 | 0 | 8192 | 8192 | 0 |
| 9 | 64 | 8128 | 8192 | 0 |
| 10 | 0 | 8192 | 8192 | 0 |
| 11 | 64 | 8128 | 8192 | 0 |
| 12 | 0 | 8192 | 8192 | 0 |
| 13 | 64 | 8128 | 8192 | 0 |
| 14 | 0 | 8192 | 8192 | 0 |
| 15 | 64 | 8128 | 8192 | 0 |
| 16 | 0 | 8192 | 8192 | 0 |
| 17 | 64 | 8128 | 8192 | 0 |
| 18 | 0 | 8192 | 8192 | 0 |
| 19 | 64 | 8128 | 8192 | 0 |
| 20 | 3648 | 4544 | 8192 | 0 |
| 21 | 64 | 8128 | 8192 | 0 |
| 22 | 0 | 8192 | 8192 | 0 |
| 23 | 64 | 8128 | 8192 | 0 |
| 24 | 0 | 8192 | 8192 | 0 |
| 25 | 64 | 8128 | 8192 | 0 |
| 26 | 1531 | 6661 | 8192 | 0 |
| 27 | 2816 | 5376 | 8192 | 0 |
| 28 | 3528 | 4664 | 8192 | 0 |
| 29 | 6964 | 1228 | 8192 | 0 |
| 30 | 7752 | 440 | 8192 | 0 |
| 31 | 6607 | 1585 | 8192 | 0 |

[Disassembly handoff](d3/handoff.md)

## Round 3 terminal redirect

[Commentary complete](c3/handoff.md). [Physical coverage check](redirect/r3/handoff.md) confirmed 262160/262160 mapped and zero unknown bytes after the sole user-authorized Manual Data exception at $3C094. No structural proof or reachability claim for that byte. [Leads](leads.json) R1-01 through R1-05 remain verified and R1-06 remains blocked. No ready or changed leads, zero bytes proposed or accepted in redirect. No research reopened.

## Round 3 coordinator acceptance on pass-003

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

The map is complete under the user's one-byte batch exception. Pass-002 supplies 262159 evidence-backed bytes. Only decimal `[[245908,1]]`, physical [$3C094,$3C095), was assigned Manual Data of unknown meaning without structural proof. At bank 30 CPU $C084 a detached RTI or incidental residue could occupy the gap between WaitFrame's return and CopyBattleWalls. R1-06 remains unresolved. This adds no execution coverage. See [disassembly](d3/handoff.md), [reviewed rejection](redirect/r2/handoff.md), [lead outcomes](redirect/r3/handoff.md) and [scenarios](scenarios.json).

[Commentary](c3/handoff.md) and [redirect](redirect/r3/handoff.md) both entered and left on [pass-003](../maps/pass-003.json) with no new leads. I checked all physical intervals and prior regions, validated state and portable map, and matched both frozen inputs to the checkpoint. [Checkpoint rebuild](pass-003-verification.json), [strict audit](../commentary/audit.json) and [source verification](../commentary/verification.json) passed against the unchanged input. All 1055 regions and 1657 units reviewed. Checked 1698 ordered source locations and 16235 instruction mnemonics. [Reading copy](../commentary/reading-after.asm) matches current source. See [remaining semantic uncertainties](../commentary/uncertainties.md).

[Archive options](../archive-options.json) retain the exception and [verified NES profile](gameplay.md). Checked scripts/archive.py selection rules against both trees. All 16 extra final documents selected, six byte-identical copies of operating instructions omitted. No unaccounted Markdown. [Toolkit report](toolkit-issues.md) has one confirmed controller input bug with workaround, no workflow blocker. Scratch 7 MiB, 21 GiB free. Ready for archive. No archiving, cleanup or publication performed.
