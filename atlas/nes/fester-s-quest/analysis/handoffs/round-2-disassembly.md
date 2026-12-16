# Round 2 / disassembly handoff

Status: **finished** (one pass; ROM classification incomplete: 1 byte unknown; no resume needed).

## Scope
Input checkpoint pass-002 (1,206 unknown). Applied the ready redirect leads from
analysis/handoffs/round-1-redirect.md: L-001..L-005, L-008..L-010, L-012 (1,205 B).
An earlier worker of this phase was interrupted after producing pass-003; this worker
verified pass-003 in detail (no defect found, so no pass-004), recorded outcomes, and made a
bounded house-interior gameplay attempt.

## Output checkpoint
- `pass-003`: maps/pass-003.json (sha256 5bf420ce...78fc) = maps/current.json = analysis/state.json
  (606 regions); generated/pass-003/; analysis/pass-003-verification.json.
- Generator: tools/build_map.py + tools/sdis.py (round-2 changes; round-1 copies in tools/round1/).

## Verification
- `romatlas map validate maps/pass-003.json` ok; `romatlas verify --generated generated/pass-003`
  ok, byte_identical true (re-run in this session).
- pass-002 -> pass-003: only previously unknown bytes changed; 0 kind/provenance changes on
  classified bytes; 0 labels lost. All 207 L-002 rerun instructions (464 B) present. Every new or
  extended Code region decodes with official opcodes to its exact end; fall-through ends continue
  into adjacent Code. New code is Static (Observed stays 8,520 B). Bank contexts: bank 4
  [8,9,14,15], bank 6 [12,13,14,15], fixed bank [-,-,14,15]. New data pieces are in Static Data
  regions whose evidence names each piece and its consumer.

ROM classification: 100.00% (262159 / 262160 bytes classified; 1 bytes unknown).
(Rounded; not complete: 1 byte remains unknown.)

| Bank (16K, file range) | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|
| header 0x0 | 0 | 16 | 0 | 0 | 0 |
| PRG 0 (0x10) | 7 | 15625 | 752 | 0 | 0 |
| PRG 1 (0x4010) | 7 | 15625 | 752 | 0 | 0 |
| PRG 2 (0x8010) | 7 | 15625 | 752 | 0 | 0 |
| PRG 3 (0xC010) | 2269 | 14069 | 46 | 0 | 0 |
| PRG 4 (0x10010) | 6222 | 10002 | 160 | 0 | 0 |
| PRG 5 (0x14010) | 2146 | 14191 | 46 | 0 | 1 |
| PRG 6 (0x18010) | 6969 | 9255 | 160 | 0 | 0 |
| PRG 7 (0x1C010) | 5855 | 10483 | 46 | 0 | 0 |
| CHR (0x20010) | 0 | 0 | 0 | 131072 | 0 |

## Lead outcomes (analysis/leads.json, pass entry "round 2 disassembly")
| Lead | Outcome |
|---|---|
| L-002 | verified: 6 bank-6 continuations, Code Static (artificial-spawn fetches noted, not Observed) |
| L-001 | verified: $8631-$8702 + callee $9272-$92A7, Code Static, unreferenced (reachability unknown) |
| L-004 | verified: $C00D single-read joypad entry, Code Static, unreferenced |
| L-005 | verified: $C0F1 delay loop, Code Static, confidence 0.8, unreferenced |
| L-003 | verified: 22 sound-stream / DMC-record pieces merged into bank-3 Data |
| L-008, L-010, L-012 | verified: consumer-bounded pieces merged into neighbouring Data |
| L-009 | verified: Data `WhipSwingSounds` $CE9A-$CE9D |
| L-006 | partly visited: building maze 0 entered (artificial), see below |

## Gameplay (analysis/scenarios.json)
- House interior: from traces/snap-street0-f2090.json write $04F9-$04FC = B8 01 68 00 (door 0),
  $015D=2 keys, $04EB=1, $C5=1; run 90 frames; press A. UseKey/BuildingDoor and bank-5 BuildingMaze
  executed, key count 2->1, $0508=0, 3D hallway rendered and steerable. All 1,378 fetched ROM
  opcodes lie inside Code. Artifacts: analysis/captures/round2/house_entry.py, house_entry.json,
  house-entry.png; snapshot traces/snap-house0-r2.json. Artificial entry, not natural reachability.
- Ending: already visited in round 1 (artificial $C5=3); not repeated.

## Unresolved
- bank 5 physical 0x14254 ($8244, 1 B, $60) between `jmp $817C` and entry $8245: no caller,
  branch or fetch (also not fetched in the house run). No new evidence or method, so left unknown.
  Missing fact: any reference to $8244 or a format that bounds it.
- Commentary must cover the new code (L-001, L-002, L-004, L-005; map labels are generic
  b4_sub_8631 / b4_sub_9272 / sub_C00D / sub_C0F1 etc.) and replace the round-1 "unknown" notes
  for all applied pieces.

## Deferred
- Family rooms ($56/$57 doors), locked house ($B6/$B7), buildings 1-5: same UseKey mechanism; optional.
- L-007 data semantics (documentation depth only).

## Toolkit
No new toolkit issues found; TK-001..TK-003 unchanged (analysis/toolkit-issues.md).

## Housekeeping
scratch/ cleaned (superseded intermediate map and helpers removed; round-1 tool copies moved to
tools/round1/). Disk: 25 GB free.
