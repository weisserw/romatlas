# Round 1 — disassembly handoff

Scope: one easy-gain disassembly pass on Dragon's Lair (NES, UxROM mapper 2, 8x16K PRG, CHR-RAM).
Baseline created; static vector/bank analysis; traced gameplay scenarios with RAM/PC warps;
code from observed coverage + own bounded static traversal; data from specific consumers and a
non-code content heuristic. Toolkit not modified.

- Checkpoint: **pass-001** — maps/pass-001.json, generated/pass-001,
  verification analysis/pass-001-verification.json (ok=true, byte_identical=true).
- Internal map: analysis/state.json; export: maps/current.json (validated).

ROM classification: 96.63% (126674 / 131088 bytes classified; 4414 bytes unknown).

Per bank (code / data / unknown): header 0/16/0; bank0 0/16352/32; bank1 0/16320/64;
bank2 0/15808/576; bank3 1551/13873/960; bank4 9319/6551/514; bank5 188/14449/1747;
bank6 482/15424/478; bank7 (fixed) 14963/1378/43. Regions 757 (650 code: 432 Observed,
218 Static; 107 data).

## Findings
- Vectors NMI $EB2B / RESET $D4D8 / IRQ $F3BC (RTI). Bank switch: SetPrgBank $C51A (saves
  $0696), WritePrgBank $C51D, inline NMI switch at $F0EA; bus-conflict table $FFF0-$FFF7 = 00..07.
- Bank roles: 3 sound driver (jump table $8000), 4 level-event handlers (per-level record lists
  via $FF3D/$FF45; records [position, handler]), 5 level-4 code $87AD-$8868 + data, 6 code
  $8000-$81E1 incl. GOLD BONUS tally $808C, banks 0-2 data only (no code observed or reached).
- Level/progression RAM: $0681/$0682/$0683 start level/sublevel/demo; $05F1 current level
  (0..7); lives $05ED/$05EE, gold $05EA-$05EC (tile digits, $F6='0'). Warp recipe: options
  snapshot, write $0681=[L,0,0], PC=$D581. Details: analysis/gameplay.md.
- Every observed JSR returned to its continuation except the never-returning $DC04/$E060 calls.
- Method details/assumptions: analysis/investigation.md (round 1).

## Leads
Produced: L-001..L-007 (analysis/leads.json). Consumed: L-001 partially ($EAD6-$EAF3 head of the
unrolled PPU copy classified as Static code). None inherited.

## Unresolved questions
- Indirect dispatch tables (bank4 $A574 split tables, jmp ($0027) script continuations,
  bank3 $83BC, fixed jmp ($06A3) continuations) — L-003.
- Code-like unknown windows inside data banks (largest: bank5 $8240 352 B, bank3 $8B61 384 B,
  bank5 $8989/$8FE9, bank4 $AFA1 224 B) — need consumers (CHR upload / map decoders) — L-004.
- Level 4 purpose/reachability (black screen, no event list) — L-005.
- Small fixed-bank residues $C156-$C15F, $D0DA-$D0F8 — L-002.
- Generic data meanings (banks 0-2 graphics?, bank 3 music, bank 5 maps) — L-007.

## Deferred work
- 2-player mode and sublevels ($0682) — L-006; hub exit selection to specific levels/bosses.
- Data-read evidence: not collectable at scale (TK-005); data classification relies on
  static consumers and content heuristic (Static provenance, confidence 0.8-1.0).

## Scenario coverage summary
Natural: boot credits, options, level 0 start, title/TOP SCORES/attract demo of level 7.
Artificial (RAM/PC edits): warps to levels 0-7 (4 = black), level-1 completion -> hub (6),
GOLD BONUS tally, ending sequence (Congratulations screen), death -> game over -> TOP SCORES, pause.
Checklist and exact recipes: analysis/scenarios.json; frames: traces/round-01/frames/;
snapshots: traces/round-01/snapshots/; harvested coverage: traces/round-01/obs_final.json;
scripts: traces/round-01/scripts/.

## Toolkit
analysis/toolkit-issues.md: TK-001, TK-002 confirmed bugs (doc/param mismatches); TK-003,
TK-004, TK-005 missing features (static discovery stops at JSR/indexed stores on UxROM; ~10x
trace slowdown; no data-read aggregate). No blockers.

Status: incomplete — 4,414 bytes remain unknown and most data semantics are unestablished.
