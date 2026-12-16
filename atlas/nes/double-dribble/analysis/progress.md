# Disassembly progress

Workspace initialized. Baseline and classification had not run before round 1.

## Coordinator log

| Round | Phase | Status | Input checkpoint | Output checkpoint | Verification | Leads consumed/produced | Handoff |
|---|---|---|---|---|---|---|---|
| 1 | disassembly | complete (easy gains exhausted; incomplete overall) | none (fresh; baseline created) | maps/pass-001.json, generated/pass-001 | byte-identical (analysis/pass-001-verification.json) | consumed none; produced L-001..L-007 | analysis/handoffs/round-1-disassembly.md |
| 1 | commentary | complete (readability; classification unchanged) | maps/pass-001.json | commentary/source (no new map) | byte-identical (commentary/verification.json) | consumed none; structural questions in handoff | analysis/handoffs/round-1-commentary.md |
| 1 | redirect | complete (ready leads; recommend disassembly round 2) | maps/pass-001.json + commentary round 1 | - (research only) | - | consumed L-001..L-007; updated all; added L-008..L-010; ready L-003, L-004, L-006, L-008, L-009 (+1757 B expected) | analysis/handoffs/round-1-redirect.md |
| 2 | disassembly | complete (all ready leads verified; 13 B unknown; incomplete overall) | maps/pass-001.json | maps/pass-002.json, generated/pass-002 | byte-identical (analysis/pass-002-verification.json) | consumed L-003,L-004,L-006,L-008,L-009 (all verified; L-009 sub-range 7:$C261 rejected); produced L-011 | analysis/handoffs/round-2-disassembly.md |
| 2 | commentary | complete (readability; classification unchanged) | maps/pass-002.json | commentary/source (no new map; round-1 commentary archived at analysis/round-1/commentary) | byte-identical (commentary/verification.json) | consumed none; structural questions in handoff | analysis/handoffs/round-2-commentary.md |
| 2 | redirect | complete: terminal incomplete (no ready leads; rejection review in handoff) | maps/pass-002.json + commentary round 2 | - (research only) | - | consumed L-005,L-010,L-011; updated all three (L-005 verified); added none; ready none (+0 B) | analysis/handoffs/round-2-redirect.md |
| 2 | coordinator review | terminal incomplete accepted (rejection review in analysis/handoffs/round-2-redirect.md checked against evidence-policy.md: lone unreferenced RTS/LDA bytes remain materially ambiguous code-vs-data; no corrected inference found) | maps/pass-002.json | - | - | L-010, L-011 remain blocked | analysis/handoffs/final-coordinator.md |
| 2 | final acceptance (commentary) | editorial accepted (commentary audit ok: 576 regions/610 units reviewed, editorial_audit reviewed); classification still incomplete (13 B Unknown, L-010/L-011, explained); current-audit.json/annotations.json not produced (no supported toolkit export) | maps/pass-002.json + commentary round 2 | commentary/source (no new map) | byte-identical (commentary/verification.json, via commentary.py audit) | consumed redirect r2-a1 findings; L-010, L-011 remain blocked | analysis/handoffs/final-acceptance.md |

## Round 1 disassembly pass (2026-12-06)

ROM classification: 98.65% (129320 / 131088 bytes classified; 1768 bytes unknown).

Status: incomplete (1768 bytes unknown). Checkpoint maps/pass-001.json -> generated/pass-001,
verification byte_identical=true (analysis/pass-001-verification.json, map sha256
3be3da2cfd8ad77093a726e544e75aabf65e40ac4483b5b561af68f16dea1605). Internal state
analysis/state.json, export maps/current.json (531 regions, map.validate ok).

| Bank (CPU) | Code | Data | Padding | Text | Unknown |
|---|---|---|---|---|---|
| header | - | 16 | - | - | 0 |
| 0 ($8000) | 12140 | 2467 | 190 | 0 | 1587 |
| 1 ($8000) | 3346 | 9254 | 3718 | 0 | 66 |
| 2 ($8000) | 641 | 14142 | 1596 | 0 | 5 |
| 3 ($8000) | 0 | 16119 | 265 | 0 | 0 |
| 4 ($8000) | 0 | 15478 | 906 | 0 | 0 |
| 5 ($8000) | 0 | 15988 | 396 | 0 | 0 |
| 6 ($8000) | 0 | 15439 | 945 | 0 | 0 |
| 7 ($C000 fixed) | 4999 | 11186 | 75 | 14 | 110 |

Code provenance: 16818 bytes Observed (opcode fetches), 4308 Static (recursive descent).
Execution coverage (separate metric): 7792 distinct ROM opcode addresses observed across
scenarios S01-S12 (analysis/scenarios.json). Evidence and methods: analysis/investigation.md;
leads: analysis/leads.json (L-001..L-007); toolkit findings TK-001..TK-004 in
analysis/toolkit-issues.md (input API mismatch, discovery budget name, discovery stops at
every JSR on banked mappers, tracing slowdown).

## Round 1 commentary pass (2026-12-06)

Status: complete for current-source readability; classification unchanged (98.65%,
1768 bytes unknown). Prepared commentary/ from maps/pass-001.json; all classified source
named and commented (411 named routines, ~150 RAM symbols, jump tables as .word labels,
notes on every data/Unknown block). Fresh verify: ok, byte_identical=true
(commentary/verification.json); reading copy commentary/reading-after.asm.
Source tooling: commentary/tools/apply.py + annotations.txt. Structural questions
(notably L-003 = 42x32 court-edge nametable columns at bank 0 $B5B1) in
analysis/handoffs/round-1-commentary.md. No new toolkit issues.

## Round 1 redirect pass (2026-12-06, attempt r1-a1)

Status: complete with ready leads. Classification unchanged (98.65%, 1768 unknown); research in
analysis/redirect/r1-a1/. Every unknown range now has a disposition: L-003 (1344 B) proven CHR
tile data uploaded to $1B00 by StreamCourtEdge (exact extent + natural Read trace); L-004/L-006
small tables and two bank-1 VRAM strings (159 B) with index-domain/terminator proofs; L-008
(20 B) branch fall-through code missed by the round-1 analyzer; L-009 (234 B) structural code
fragments for reviewer judgment; L-010 (11 B lone RTS bytes) blocked. Expected +1757 B if all
accepted. Gameplay leads deferred (no unknown range depends on them). No new toolkit issues.

## Round 2 disassembly pass (2026-12-06)

ROM classification: 99.99% (131075 / 131088 bytes classified; 13 bytes unknown).

Status: incomplete (13 bytes unknown). Checkpoint maps/pass-002.json -> generated/pass-002,
verification ok=true, byte_identical=true (analysis/pass-002-verification.json, map sha256
312151d535a506488f4dccade705c345c258fac60058e548ac6c372cbaf793a1). Internal state
analysis/state.json, export maps/current.json (565 regions, map.validate ok). +1755 B vs round 1.

| Bank (CPU) | Code | Data | Padding | Text | Unknown |
|---|---|---|---|---|---|
| header | - | 16 | - | - | 0 |
| 0 ($8000) | 12292 | 3898 | 190 | 0 | 4 |
| 1 ($8000) | 3346 | 9320 | 3718 | 0 | 0 |
| 2 ($8000) | 646 | 14142 | 1596 | 0 | 0 |
| 3 ($8000) | 0 | 16119 | 265 | 0 | 0 |
| 4 ($8000) | 0 | 15478 | 906 | 0 | 0 |
| 5 ($8000) | 0 | 15988 | 396 | 0 | 0 |
| 6 ($8000) | 0 | 15439 | 945 | 0 | 0 |
| 7 ($C000 fixed) | 5094 | 11192 | 75 | 14 | 9 |

Code provenance: 16818 Observed, 4560 Static. Lead outcomes: L-003 verified (1344 B CHR tiles,
Observed reads), L-004 verified (93 B), L-006 verified (66 B), L-008 verified (20 B; local
analyzer fixed), L-009 verified for 19 fragments (232 B Static code, reachability unknown) with
7:$C261-$C262 rejected -> L-011 (blocked). Residual unknown: L-010 lone RTS bytes (11 B) and
L-011 (2 B). Gameplay (L-005) deferred: no remaining unknown byte depends on a known state.
Toolkit: no new toolkit issues found (existing TK-001..TK-004 in analysis/toolkit-issues.md).

## Round 2 commentary pass (2026-12-06)

Status: complete for current-source readability; classification unchanged (99.99%,
13 bytes unknown). Round-1 commentary preserved at analysis/round-1/commentary/; fresh
commentary/ prepared from maps/pass-002.json and round-1 annotations carried by address.
New regions (court-edge CHR tiles, small tables, VRAM strings, L-008/L-009 code) named and
explained; round-1 defects corrected (team palette tables, OamBuffer, scratch $04/$05);
62 player-state + 13 ball-state constants; 0 mechanical branch labels remain. Fresh
verify: ok, byte_identical=true (commentary/verification.json); reading copy
commentary/reading-after.asm. Handoff analysis/handoffs/round-2-commentary.md. No new
toolkit issues.

## Round 2 redirect pass (2026-12-06, attempt r2-a1)

Status: terminal incomplete; classification unchanged (99.99%, 13 B unknown = L-010 11 B lone $60
bytes + L-011 7:$C261-$C262). New static methods found no reference: RTS-trick T-1 words, immediate
pairs, split lo/hi tables, RAM code, terminator statistics and the $FF fill value. Runtime fetch
coverage in the in-play dunk, free-throw, tie and GameMode 6/7 states (artificial RAM patches)
fetched no residual byte. The VramStream_00 decoder stops before $C689. Gameplay checklist: dunk
and free throws visited; overtime does not exist (a tie ends the game); natural full game (S14)
deferred. Rejection review in analysis/handoffs/round-2-redirect.md; research in
analysis/redirect/r2-a1/. No new toolkit issues.

## Coordinator terminal handoff (2026-12-06)

ROM classification: 99.99% (131075 / 131088 bytes classified; 13 bytes unknown).

Workflow reached its documented terminal handoff: justified terminal incomplete (not whole-ROM
completion). Residuals L-010 (11 B) and L-011 (2 B) stay Unknown; coordinator rejection-review
assessment, artifact links and archive document selection are in
analysis/handoffs/final-coordinator.md; archive-options.json written (archive not executed).
