# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace, no baseline/checkpoint or prior leads.

## Round 1 disassembly — pass-001, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

All 1,186 internal regions carry structural evidence. 18,940 code bytes, 243,218 non-code bytes. Accepted instruction coverage 2,923 unique opcode addresses spanning 5,947 bytes, of which 3,578 have ordinary input evidence and 2,369 only debugger-assisted evidence in the retained sample. Other code is static. No editorial review claimed.

| Physical 8 KiB PRG | Code | Non-code | Classified | Unknown | Fetched instruction bytes |
|---|---:|---:|---:|---:|---:|
| 0 |1748|6444|8192|0|838|
| 1 |0|8192|8192|0|0|
| 2 |5819|2373|8192|0|1803|
| 3, 4 each |0|8192|8192|0|0|
| 5 |6431|1760|8191|1|1680|
| 6 through 13 each |0|8192|8192|0|0|
| 14 |2586|5605|8191|1|0|
| 15 |2356|5836|8192|0|1626|
| CHR 0 through 15 each |0|8192|8192|0|0|
| iNES header |0|16|16|0|0|

No incoming lead IDs. Baseline verified once. [Scenarios](scenarios.json) cover normal menu, password entry, base movement and inventory. Assisted experiments cover three bases across the two types of evidence, initial and final cockpit, successful landing, hero portrait and final taunt. Direct scheduled tasks bypass objectives. No proof of natural victory. Trace detail drops expected at capacity zero. All saved context sets match summary counts with no aggregate drops or budget stops. [Vector discovery](d1/vectors.json) and [control traversal](d1/static.py) inform [annotations](d1/annotate.py). Scripts document original pass, do not replay annotation against populated state.

One missing feature, no confirmed or suspected bugs. [NES-01](toolkit-issues.md) blocks physical $C00F and $1C010, two halves of ADC #1 at $BFFF in [4/6/7,5,14,15]. See [reproducer](d1/split.py), run in an empty map session. Keep both unknown. Redirect should review representation support, not infer data from an operand or count a raw emission. More gameplay cannot change this physical discontinuity.

Internal map.validate and stock validation passed. [Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) verified byte-identical. [State](state.json), [checkpoint map](../maps/pass-001.json), [generated assembly](../generated/pass-001/game.asm). Ready for full commentary. Scratch 6.7 MiB, free 23 GiB at handoff.

## Round 1 — commentary active

Input pass-001, byte-identical. No prior leads consumed or produced in disassembly. Preserve NES-01 for redirect.

## Round 1 — commentary handoff

Input pass-001. Output [maintained assembly](../commentary/source/game.asm), [inventory](../commentary/review.json), [reading copy](../commentary/reading-after.asm), [phase report](../commentary/progress.md). [Fresh verification](../commentary/verification.json) byte-identical. Reviewed 1,188 entries including all classified code and data, with scene aliases, bank-specific task symbols, guard logic, instrument conversion and graphics consumers. No deferred readability ranges. Final editorial audit pending.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

No lead IDs consumed or produced. [Uncertainties](../commentary/uncertainties.md) include cockpit labels and unused pattern or sound fields. Carry NES-01 to redirect for a bounded representation check at file $C00F and $1C010. No map changes.

## Round 1 — redirect active

Input pass-001 and verified commentary b3e4749235b9. Map and state match frozen inputs. Investigate NES-01 and remaining questions.

## Round 1 redirect — pass-001, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

[Exact complement, rejection review and behavior](redirect/r1/review.md) · [evidence](redirect/r1/evidence.txt) · [leads](leads.json) · [scenarios](scenarios.json). No lead IDs added or updated, none ready. Proposed and accepted zero bytes. Same map 8c74766d8d3b and verified source b3e4749235b9. Checked linked views against the validator, beyond previous length tests. Both physical $C00F and $1C010 form one static ADC in [4/6/7,5,14,15]. One missing feature [NES-01](toolkit-issues.md) blocks both. No confirmed or suspected bugs. No further supported classification method identified.

Revised launch timing and outbound selectors exposed middle radio and tactical map, final outbound controls and combat, all assisted. New accepted addresses already in Code. Prior disassembly coverage remains a separate sample. Resolved shared sound tail and radio reply grouping. No pending experiment. Coordinator rejection review required. Free 23 GiB, scratch 7.4 MiB.

## Round 1 — coordinator rejection review and final acceptance

Inspected [redirect review](redirect/r1/review.md), [measurements](redirect/r1/evidence.txt), the physical bytes, ground mapper setup and guard calculation in the verified assembly, and the toolkit Entry, View, RegionKind, decode_region and decoder length checks. The branch lands at $C001 and the Y calculation supplies a contiguous comparison for the X absolute difference. The byte after physical $C00F is $03 in mission data, whereas CPU $C000 supplies $01 at file $1C010. Both roles are established statically. The original two length tests alone would leave linked fragments open. The actual decoder requires every view to contain the full instruction with consecutive physical resolution, and the schema offers no linked fragment kind. Neither byte has an independent data role. More traces cannot change that constraint. Accept the rejection for this format only. Resume with the linked-span test in the review if NES-01 is resolved. No actionable lead, gameplay experiment or investigation remains. Proceed to final editorial acceptance of pass-001 with classification incomplete.

## Round 1 — final editorial handoff, pass-001

[Editorial acceptance](../commentary/editorial-audit.md) and [audit](../commentary/audit.json) passed. All 1,188 entries and 1,173 unit records reviewed, byte-identical rebuild, refreshed [reading copy](../commentary/reading-after.asm). Updated radio, shared engine tail and assisted flight interpretation from redirect, retaining its source line references. Final [assembly](../commentary/source/game.asm) digest 2ae1eb400344. No deferred editorial ranges or new leads. Free 23 GiB and scratch 7.4 MiB.

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

Physical $C00F and $1C010 remain unclassified under NES-01. This is source acceptance only.

## Round 1 — terminal handoff, incomplete

ROM classification: 100.00% (262158 / 262160 bytes classified; 2 bytes unknown).

The percentage rounds up. [Pass-001](pass-001-verification.json) remains current. Independent checks matched the ROM identity, both rebuilt images, checkpoint, internal state, exported map, frozen commentary inputs, final assembly and reading copy to the applicable verification records. [Editorial audit](../commentary/audit.json) passed. [Rejection review](redirect/r1/review.md) accepted above. No [ready leads](leads.json) or pending phase work. The one missing feature [NES-01](toolkit-issues.md) prevents classifying $C00F and $1C010 as a single instruction. Retain both unknown and resume from this checkpoint if linked instruction support becomes available. No natural campaign completion claimed.

[Archive options](../archive-options.json) retain the disassembly handoff and redirect plan and conclusions. All additional Markdown accounted for, no scratch Markdown to omit. No archive or publication performed.

## Round 2 disassembly — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Report and handoff](d2/report.md) · [verified checkpoint](pass-002-verification.json). Exact residual [[49167,1],[114704,1]] tagged Manual generic Data of unknown meaning by user-authorized batch exception. [NES-01](toolkit-issues.md) remains open. Both bytes statically form ADC #$01. No independent data use or fetch claimed. Header 16/16, each PRG bank 8192/8192 and each CHR page 1024/1024. No lead or execution changes. Map validation and byte comparison passed. Ready for commentary.

## Round 2 commentary — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Handoff](../commentary/progress.md) covers all 1,188 entries and 1,173 unit records. [Prior commentary](round-1/commentary/) preserved. Both Manual Data exceptions retain the static split ADC interpretation and unknown independent meaning. [Verification](../commentary/verification.json) byte-identical, reading refreshed. No deferred readability work. Separate editorial acceptance pending.

## Round 2 redirect — pass-002

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

State, current map and checkpoint match. Sorted physical intervals cover the file exactly. The [exception](d2/report.md) accounts for both prior holes as Manual Data of unknown meaning. The [review](redirect/r1/review.md) still supports one static ADC #$01 at physical $C00F and $1C010. No independent data use or fetch is established. [NES-01](toolkit-issues.md) still prevents the split Code view. No new evidence or linked-span support warrants a retry. Zero bytes proposed or accepted in redirect, no [ready leads](leads.json). Proceed to final editorial acceptance.

## Round 2 — terminal handoff under the batch exception

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

[Pass-001](pass-001-verification.json) supplied 262,158 evidence-backed classifications. The user explicitly authorized [pass-002](d2/report.md) to cover exactly [[49167,1],[114704,1]] as Manual Data of unknown meaning. The [prior review](redirect/r1/review.md) supports an ADC immediate across two physical banks. No independent data role is proven. [NES-01](toolkit-issues.md) remains a missing feature for faithful Code representation. No confirmed or suspected bugs. No new execution claims or [lead IDs](leads.json) consumed or produced.

The state, [portable map](../maps/current.json), pass-002 checkpoint and frozen commentary inputs match SHA-256 7e7a71015a9c630ed22c9e4d032836caebd7566cef4a2682dbe5c1ea3b2d206c. Sorted intervals cover the file once. The [checkpoint](pass-002-verification.json) and [strict audit](../commentary/audit.json) both passed. I also linked both objects separately and compared the outputs with the unchanged input. Both match all 262,160 bytes. [Editorial acceptance](../commentary/editorial-audit.md) covers 1,188 entries and 1,173 units. The [assembly](../commentary/source/game.asm) digest starts feff662fa54c. The [reading copy](../commentary/reading-after.asm) matches the current source. No pending review.

Checked scripts/archive.py selection rules against [archive options](../archive-options.json). Seven additional documents preserve both rounds. Only the three superseded instruction copies are omitted. The game profile retains the US release year checked against the [NES list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=6) and [US cartridge record](https://www.arcade-history.com/game/55228/). No archive, cleanup or publication performed. Free space 23 GiB, scratch 7.9 MiB.
