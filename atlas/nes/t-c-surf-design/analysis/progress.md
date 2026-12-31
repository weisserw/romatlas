# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 · disassembly active

Initialized workspace, no input checkpoint or prior leads. Baseline pending.
## Pass 001 disassembly

ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown).

All 110 regions carry structural evidence, 92 labels, no editorial pass yet. All static provenance. Header 16 data. PRG fixed slots [0,1,2,3], physical = CPU - $7FF0. Counts by physical 8 KiB bank (code / non-code / unknown)

- PRG0 $0010 7664 / 528 / 0
- PRG1 $2010 7513 / 679 / 0
- PRG2 $4010 1989 / 6203 / 0
- PRG3 $6010 3436 / 4756 / 0
- CHR0 $8010, CHR1 $A010, CHR2 $C010, CHR3 $E010 each 0 / 8192 Image / 0

Total 20602 code (9178 instructions), 12182 Data, 32768 Image. Natural sampled 1992 starts/4178 bytes, union including artificial 2859 starts/6006 bytes. [Scenarios](scenarios.json) link CPU start lists and trace summaries. Zero aggregate drops, all detailed events discarded by design (capacity 0), each window cleared before sampling. No natural claim for edited RAM. Initial long trace timed out, replaced with small windows. No incoming leads. No unknown intervals or open structural proposals.

[Baseline](baseline-verification.json) and [pass-001](pass-001-verification.json) byte-identical after inspect, map.validate, save/export, checkpoint. Map SHA256 0f68a7006f97c7825afc76581b5cd778d91fa5b88fdd2edfeea522b903ffaf59. [Checkpoint map](../maps/pass-001.json), [source](../generated/pass-001/game.asm), [state](state.json). Structural classification complete, overall work pending full commentary and editorial audit. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · commentary active

Input [pass-001](pass1/handoff.md), map and ROM hashes verified, no incoming or outgoing lead IDs. Disassembly percentage reported.
Round 1 commentary verified through physical $28A9. [Progress](../commentary/progress.md) tracks later ranges. No structural changes or leads.
Round 1 commentary second batch verified through $6794 inclusive, obstacle and surf coverage. No leads or classification changes.

## Round 1 · commentary handoff

[Input pass-001](pass1/handoff.md) → [current commentary](editor/handoff.md). ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). No lead IDs consumed or produced, map and state unchanged. All 110 regions and 327 units reviewed. [Reading checks](../commentary/progress.md) include upper lane, surf turn, strip decoder, music dispatch and physical CHR mapping. [Verified](../commentary/verification.json) byte-identical with refreshed reading copy, pending final acceptance audit. No toolkit issues found.

## Round 1 · redirect active

Input pass-001 and [commentary handoff](editor/handoff.md), no open lead IDs. Coordinator verified file hashes and inspected reading copy at ProbeUpperLimit, SurfDown, SelectWaveSpeed, PackQuadrants and DispatchMusicCommand. Follow-up comments now explain collision priorities, paired poses, palette bits, carry and biased return addresses. Readability gate accepted.

## Round 1 · redirect handoff

[pass-001 redirect](redirect/r1-fixed-prg/handoff.md) confirmed 65552/65552 bytes classified (100.00%), 0 unknown. Independent instruction length, incoming edge and record checks found no conflicts. Prior sampled scenarios reused without runtime edits. [Leads](leads.json) empty, no proposals or classification changes. Prior byte-identical [verification](../commentary/verification.json) retained. Final editorial audit pending. [Toolkit report](toolkit-issues.md) — no toolkit issues found.

## Round 1 · final editorial acceptance

[Redirect findings](redirect/r1-fixed-prg/handoff.md) incorporated without classification changes. [Editorial review](../commentary/editorial-audit.md) and [fresh audit](../commentary/audit.json) passed, 110 regions and 327 units, byte-identical and [reading copy](../commentary/reading-after.asm) refreshed. ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). No lead IDs or toolkit issues found.

## Round 1 · terminal handoff

Whole-ROM classification and current-source editorial acceptance complete at [pass-001](pass1/handoff.md). ROM classification: 100.00% (65552 / 65552 bytes classified; 0 bytes unknown). No outstanding [leads](leads.json). The [redirect checks](redirect/r1-fixed-prg/handoff.md) reproduced exactly. Internal store and portable map both passed validation against unchanged input and match the checkpoint and frozen copies. [Final audit](../commentary/audit.json) and verification match the current source hashes. All 327 unit locations resolve to their named labels and the units cover every physical byte. Final [reading copy](../commentary/reading-after.asm) SHA256 a26de72fa8fce7a8478c48fe5eb6f5697581823b3bca197aea83e6834ec0f8dc. See [limits](../commentary/uncertainties.md) and [sampled gameplay](scenarios.json) for the distinction between static structure and execution.

[Archive options](../archive-options.json) preserve all three additional phase handoffs. All 13 Markdown paths accounted for under the toolkit selection rules, no disposable Markdown omissions. Release references in [gameplay](gameplay.md). About 20 GiB available, 404 KiB pass scratch retained. No archive, cleanup or publication performed. [Toolkit report](toolkit-issues.md) — no toolkit issues found.
