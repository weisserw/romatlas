# Round 1 / disassembly handoff

Status: **finished** (single easy-gain pass complete; ROM classification incomplete; no resume needed).

## Scope
Fresh workspace. Game identified from the title screen as *Uncle Fester's Quest: The Addams Family*
(Sunsoft 1989, US), MMC1, 8x16K PRG + 128K CHR. Baseline created (maps/baseline.json, verified).
Static whole-PRG discovery, bounded traced gameplay windows, generic data/padding/image classification.

## Output checkpoint
- `pass-002` (final): maps/pass-002.json (sha256 6466494f...f885, identical to maps/current.json),
  generated/pass-002/, analysis/pass-002-verification.json.
- `pass-001`: same classification, coarser provenance (superseded).
- Internal store: analysis/state.json (629 regions). Map generator: tools/build_map.py
  (uses tools/sdis.py, tools/gaps.py, traces/contexts-A*.json); loaded with map.load and validated.

## Verification
map.validate ok (server and CLI); `run.py checkpoint pass-002`: ok, byte_identical true;
generator diagnostics empty.

ROM classification: 99.54% (260954 / 262160 bytes classified; 1206 bytes unknown).

| Bank (16K, file range) | Code | Data | Padding | Image | Unknown |
|---|---|---|---|---|---|
| header 0x0-0x10 | 0 | 16 | 0 | 0 | 0 |
| PRG 0 (0x10) | 7 | 15625 | 752 | 0 | 0 |
| PRG 1 (0x4010) | 7 | 15625 | 752 | 0 | 0 |
| PRG 2 (0x8010) | 7 | 15625 | 752 | 0 | 0 |
| PRG 3 (0xC010) | 2269 | 13762 | 46 | 0 | 307 |
| PRG 4 (0x10010) | 5958 | 9953 | 160 | 0 | 313 |
| PRG 5 (0x14010) | 2146 | 14191 | 46 | 0 | 1 |
| PRG 6 (0x18010) | 6505 | 9202 | 160 | 0 | 517 |
| PRG 7 fixed (0x1C010) | 5833 | 10437 | 46 | 0 | 68 |
| CHR (0x20010) | 0 | 0 | 0 | 131072 | 0 |
| **Total** | 22732 | 104436 | 2714 | 131072 | 1206 |

Code provenance: 8,520 bytes Observed (every instruction start fetched), 14,212 Static.
Execution coverage: 3,978 unique observed opcode addresses (traces/contexts-A3.json superset).

## Findings
- Architecture: reset stub $FFF3 -> Reset $C19B; NMI $C364 (OAM/PPU, joypad $C053, sound driver
  in bank 3 at $8000). SetPrgBank $C9D2 (shadow $C8, 16K mode, last bank fixed); SetChrBanks
  $C96D (4K CHR); JumpTableDispatch $C072 (inline word tables). Main loop mode request $C5
  (0 play, 1 enter area, 2 boss, 3 ending), $C9 boss/3D flag, $CB area type -> data bank 0/1/2/1.
- Static analysis subsumes all observed execution; gameplay now has low expected byte gain.
- Banks 0-2 are map-data banks; bank 3 is sound driver + music data; banks 4-6 mixed code and
  tables; fixed bank has ~10 KB of tables after $EC50 and around $C44A/$D2E1/$E362.
- Gameplay (analysis/scenarios.json, analysis/gameplay.md): intro, title, credits, menu, street,
  item menu, area types 1-3, boss, game over, full ending visited (some via RAM patches).
- Toolkit (analysis/toolkit-issues.md): TK-001 confirmed bug (NES emulator.input ignores the
  documented button/pressed form), TK-002 missing feature (MMC1 static discovery stops at every
  JSR/indexed store), TK-003 missing feature (tracing ~10x slowdown). None blocking.

## Leads
Produced: L-001..L-007 (analysis/leads.json). Consumed: none (none existed).

## Unresolved questions
- Are the code-like fragments in bank 4 ($8631, $9272) and bank 6 ($8BCD, $8C7D, $8D68, $9035,
  $90B1, $99BE) reachable through an undiscovered dispatch, or dead code? (L-001, L-002)
- Bank-3 residual pieces: music data vs. code (L-003). $C00D joypad entry (L-004, ready).
- House/3D hallway entry contract, boss index and inventory RAM (L-006).

## Deferred work
Semantic splitting of generic data (map rows, music streams, metasprites, area tables) for
commentary (L-007); readable labels/comments for code (commentary phase).

## Resume point
None required. Next phase: commentary on generated/pass-002 source, then redirect on L-001..L-006.
Restore with map.load analysis/state.json; snapshots traces/snap-street0-f2090.json /
traces/snap-ingame-start.json; input frames in traces/input-log.jsonl.
