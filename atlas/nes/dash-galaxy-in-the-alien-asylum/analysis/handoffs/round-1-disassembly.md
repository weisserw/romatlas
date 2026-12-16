# Round 1 disassembly handoff (pass-001)

Scope: one disassembly pass on a fresh workspace (Dash Galaxy in the Alien Asylum, NES mapper 3, 32K PRG + 32K CHR).

ROM classification: 99.98% (65541 / 65552 bytes classified; 11 bytes unknown).

- Checkpoint: pass-001 — maps/pass-001.json (sha256 c6634b16…7bf1), generated/pass-001, analysis/pass-001-verification.json (ok, byte_identical). Internal store analysis/state.json; export maps/current.json (525 regions). Baseline: maps/baseline.json (verified).
- Verification: map.validate ok; checkpoint generate+verify byte-identical.
- Per-bank counts and method: analysis/progress.md (Round 1 disassembly pass-001 section); ledger analysis/investigation.md.

## Findings
- Code 18817 bytes (12787 Observed, 6030 Static) via discover_context from vectors, 6 split jump tables, observed NMI-hook edges, 11 inspected unreferenced helpers.
- Data 46724 bytes: header, CHR (4 banks), named PRG tables, text, sound data, level data; large blocks generic.
- Key RAM/flow: main loop $9125 (FloorUpdate $a022 / RoomPhase $ae03 / FloorComplete $a9ef / EndingSequence $aa9b); NMI $919b with hook jmp ($0533) set by LoadScreenDescriptor $b9af; ReadJoypad $934c -> $053e; level-select cheat at $9d0f.
- Gameplay: analysis/scenarios.json (13 entries; ending, game over, death, rooms, floor 23 reached, several via RAM patches). Snapshots traces/pass-001/*.snap; coverage traces/pass-001/coverage.json. Notes analysis/gameplay.md.

## Unresolved questions
- 11 unknown bytes: $93d7, $964f, $9bf3-$9bf4, $b345-$b347, $b495-$b497, $e7c0 (orphan rts/jmp/iny/table-tail; see investigation.md).
- Generic data blocks lack semantic labels (sound $8394-$90ab, $baaf-$bf91, $c31b, $c5ac, $cec4, $df9f-$e576, $ed18-$fff9).
- Natural door/elevator entry and bomb mechanics not exercised (S-012/S-013).

## Leads produced
L-001..L-005 in analysis/leads.json.

## Deferred
Semantic labelling/commentary of data and routines; natural route to rooms; 2-player mode.

## Toolkit
analysis/toolkit-issues.md: TI-001 (confirmed: NES emulator.input ignores button/pressed), TI-002 (suspected doc: discovery uses max_instructions). Not blocking.

Status: incomplete (11 unknown bytes); pass completed normally.
