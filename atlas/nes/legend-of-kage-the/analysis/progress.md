# Disassembly progress

Workspace initialized. Baseline and classification have not run.

## Round 1 — disassembly active

Input initialized workspace a4b8960a…99cf9. No checkpoint or prior leads. Baseline pending.
## Pass 001, structural classification complete

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

[Map](../maps/pass-001.json) records 95 physical intervals, all Static with rationale. Fixed CNROM PRG [0,1,2,3], CPU addresses below map to file by subtracting $7FF0. Per bank code/data/unknown, including text, image and fill as data

| Area | Code | Data | Unknown |
|---|---:|---:|---:|
| Header |0|16|0|
| PRG 0 |7399|793|0|
| PRG 1 |6407|1785|0|
| PRG 2 |1125|7067|0|
| PRG 3 |141|8051|0|
| CHR 0 |0|8192|0|
| CHR 1 |0|8192|0|
| Total |15072|34096|0|

Verified [baseline](baseline-verification.json) once and [pass-001](pass-001-verification.json) byte identical to unchanged input a4b8960a…99cf9. Internal store matches maps/current.json and maps/pass-001.json, SHA256 2d9f7b98ceb388ee29610fc3552c3f6b09fa2b578492853a9ab4d837febd1c1f. map.validate succeeded. [Source](../generated/pass-001/game.asm). No input leads. [Investigation](investigation.md) explains corrected discovery barriers and data evidence.

[Scenarios](scenarios.json) and [gameplay](gameplay.md) cover title, forest, artificial moat, climb, castle, boss mode and epilogue. [Counts](stats1.py) from same-named JSON fetch sets in physical offsets. 2127 unique natural instruction starts, 3581 union including artificial runs (7281 instruction bytes), all within static code. Initial startup 557, intro 1202 cumulative, forest 2127. Distinct artificial paths increased coverage, ending verified visually and via PPU. Zero aggregate drops, detail intentionally discarded at capacity zero, bounded frame calls completed. No claim of full execution or natural ending. No toolkit issues found in [report](toolkit-issues.md). Disk 22 GiB free, scratch 4 KiB.

Next phase full commentary and review on pass-001. Prioritize $817A stage machine, $88F9 NMI, $9E2D scripted states, $B99F sprite builder, $C7DD audio, $D234/$E27A decompressors and the mixed background tables. All intervals have structural evidence. Routine and variable labels, full semantic explanations, editorial and final fidelity review pending.

## Round 1 — commentary active

Input pass-001, no lead IDs consumed or produced in disassembly. Verified unique coverage of 49168 bytes. Current-source review pending.

## Round 1 — commentary complete on pass-001

All 95 physical entries reviewed across 49168 bytes. [Inventory](../commentary/review.json) has 321 code units and 308 data units with checked locations and coverage. [Source](../commentary/source/game.asm), [reading copy](../commentary/reading-after.asm), [fresh byte-identical verification](../commentary/verification.json) and [handoff](../commentary/progress.md). No pending ranges or structural leads. [Open meanings](../commentary/uncertainties.md) include shared castle lookup spans, natural encounter conditions and actor identities. Editorial audit remains pending for final acceptance. Next phase redirect.

## Round 1 — redirect active

Input pass-001 and round 1 commentary handoff. No queued IDs. Review remaining structural and behavioral questions.

## Round 1 — redirect r1 complete, final acceptance active

Input and output pass-001 unchanged. No IDs consumed, added or updated in [ledger](leads.json). No residual intervals. [Redirect handoff](redirect/r1/notes.md) checks decoder endpoints, table overlaps, out-of-directory reads, HUD bound and the rescue-to-boss transition after controlled positioning. No further structural proposals. No toolkit issues found in [report](toolkit-issues.md). Final editorial review and verification pending.

## Final editorial acceptance complete

Pass-001 unchanged. [Editorial review](../commentary/editorial-audit.md) incorporated the redirect findings. [Audit](../commentary/audit.json) passed for 95 regions and 629 units, with byte-identical rebuild and [reading copy](../commentary/reading-after.asm) refreshed. [Uncertainties](../commentary/uncertainties.md) remain on visibility of the floor-four overread, gameplay identities and unassisted progression. No unread ranges or new lead IDs.

## Round 1 terminal handoff — whole ROM complete

ROM classification: 100.00% (49168 / 49168 bytes classified; 0 bytes unknown).

Final checkpoint [pass-001](../maps/pass-001.json). Store and portable map validated independently, matching the checkpoint and frozen baseline. All 95 structural intervals have evidence. All 629 reviewed units together cover the image exactly once. [Audit](../commentary/audit.json) and [verification](../commentary/verification.json) match the final assembly hash and original input. Reading copy checked against current source. No outstanding [leads](leads.json). This does not establish a natural win or exhaustive execution. No toolkit issues found in [report](toolkit-issues.md). [Archive options](../archive-options.json) preserve both additional handoffs, with no scratch Markdown to omit. No archive or publication performed. Free space 22 GiB, scratch 4 KiB.
