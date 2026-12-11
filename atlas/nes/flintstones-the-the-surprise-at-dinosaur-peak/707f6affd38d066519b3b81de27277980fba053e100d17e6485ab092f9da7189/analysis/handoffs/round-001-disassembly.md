# Round 001 disassembly — incomplete, easy-gain stop

ROM classification: 85.38% (335747 / 393232 bytes classified; 57485 bytes unknown).

Scope: exactly prompts/disassembly.txt plus required workflow/policy/context;
no other phase executed, toolkit unchanged, input/game.nes unchanged. All work local.

Checkpoint: maps/pass-001-final.json; generated/pass-001-final;
analysis/pass-001-final-verification.json. map.validate passed; regenerated assembly
verified byte_identical:true. Internal analysis/state.json and maps/current.json
match accepted final map. Earlier baseline/initial/intermediate checkpoints retained.
Counts/per-bank: analysis/round-001/counts.json; exact residual:
analysis/round-001/unknown.json. Code15810 (Observed11775, Static4035), CHR262144,
remaining classified bytes Data. Full source commentary has not run.

Findings: Taito1993 The Flintstones: The Surprise at Dinosaur Peak confirmed on
local screens. Effective contexts preserved per execution view. Reset F7C1 at
physical128977; static propagation conservatively stops at mapper writes. Natural
and built-in debug-selector trace contexts merge into supported connected closure.
Static new1823 instruction starts reviewed with no BRK/unofficial artifacts.
RAM execution at backing01FD retained as RAM evidence, excluded from ROM annotations.
Asset PRG banks1–7 generic Data supported by positive repeated event/coordinate/grid
and encoded-text patterns plus boundary/reference/conflict inspection; exact schemas
remain unresolved.14-byte FF-terminated debug input sequence has consumer support.

Gameplay: title → documented code (A B Right A Down×4 B Left×2 B A Start), then
additional Start and transition wait → Debug Mode. Down selects Nohit. Selector
snapshot round-001/level-select.snapshot; Right held2/released2 increments display,
Start4/release then180 frames initializes selected stage. visit.py preserves route.
00 house,05 surfing,09 story,60 purple cave,77 quarry; mechanics sampled each with
right+jump6, right+weapon6, select2, right+jump+weapon6, release2.40 malformed tiles.
Numeric order is NOT established chronological progression. Boss/ending unknown;
practical last-slot/late-slot tests did not reach terminal screen. No RAM/register
patches used because built-in selector supplies initialized transitions.
Exact scenario ledger: analysis/scenarios.json and stage-N-result.json snapshots.

Consumed leads:none (empty initial list). Produced5 in analysis/leads.json:
R001-DISPATCH (seven concrete indirect targets), R001-PROGRESSION (selector03CE→05FB
and boss/ending contract), R001-ASSET-SCHEMAS, R001-RAM-EXEC, R001-RESIDUAL.
These are redirect questions, not ready blanket annotations. Follow connected
handlers/data and remaining code-bearing banks; no arbitrary RAM brute force.
This is a bounded easy-gain handoff, not terminal methodological exhaustion.

Evidence: round-001/combined-contexts.json, combined-decodes.json;
static-candidates.json, static-decodes.json, static-0.json diagnostics/references;
asset-bank-inspection.json; generic-data-inspection.json; accepted-regions.json;
final-annotation-results.json. Initial rejected annotation requests had no state
effects; initial purported button/pressed routes actually held no input.

Toolkit:1 confirmed bug NES-001, no suspected bugs/missing features, no blockers.
See analysis/toolkit-issues.md: NES input silently ignores documented button/pressed;
use emulator.input {buttons:[...],port:1}, release buttons:[], reassert after restore.
NES discovery root shape is {offset,cpu_address,context:{prg_banks:[...]}};
budget max_instructions. New map record id:0; nonzero edits existing record.

Live bridge: persistent PTY server session92301 via round-001/server.py;
atomic file request client round-001/client.py. Avoid competing clients; use batch()
for independent requests. It currently holds final map. Direct old PTY session36681
holds earlier trace/map only; do not save it over current state. A new server must
map.load state and emulator.start then import a durable snapshot. Every snapshot
contains ROM and stays local. Unix sockets denied by environment; file bridge works.
Disk27GiB free, scratch188KiB. No publication or sharing deliverables produced.
