# Round 1 - disassembly phase handoff

## Scope

One disassembly pass on a fresh workspace (Eliminator Boat Duel, NES MMC1, 128 KiB PRG + 128 KiB CHR).
Covered: baseline, bank/mode model, observed execution from natural and RAM-patched gameplay,
a static code closure, data classification of all remaining PRG gaps, CHR/header classification.
input/game.nes unchanged (run.py hash check passed at every checkpoint).

## Checkpoint

- **pass-001-final** (current): maps/pass-001-final.json, generated/pass-001-final,
  analysis/pass-001-final-verification.json. An earlier pass-001 checkpoint is kept; it differs only in
  data-region provenance (Observed there, Static now).
- Internal store analysis/state.json; exported maps/current.json (map.validate ok).

## Verification

`python3 run.py checkpoint pass-001-final` -> ok=true, byte_identical=true
(map sha256 9710dabc...35e5).

## Classification

ROM classification: 100.00% (262156 / 262160 bytes classified; 4 bytes unknown).

This is rounding: 4 bytes remain unknown, so the ROM is **incomplete**.

| Segment | Classified | Unknown | Notes |
|---|---|---|---|
| iNES header | 16 | 0 | Data |
| PRG bank 0 ($8000, title) | 16384 | 0 | Code 714 (568 Obs) / Data 15670 |
| PRG bank 1 (DRYDOCK) | 16384 | 0 | Code 1160 (696 Obs) / Data 15224 |
| PRG bank 2 (behind-view race) | 16381 | 3 | Code 3789 (2337 Obs) / Data 12592 |
| PRG bank 3 (intro/map, text) | 16384 | 0 | Code 934 (641 Obs) / Data 15450 |
| PRG bank 4 (sound driver) | 16384 | 0 | Code 1644 (1521 Obs) / Data 14740 |
| PRG bank 5 (top-down data) | 16384 | 0 | Code 62 (reset stub) / Data 16322 |
| PRG bank 6 (side-view race) | 16384 | 0 | Code 2124 (1512 Obs) / Data 14260 |
| PRG bank 7 (fixed $C000) | 16383 | 1 | Code 9379 (8038 Obs) / Data 7004 |
| CHR ROM | 131072 | 0 | Image, 32 x 4 KiB |

Unknown bytes: file offsets 38099-38100 ($94C3 bank 2), 39591 ($9A97 bank 2), 126023 ($EC37 fixed).

## Scenarios exercised (analysis/scenarios.json)

S-001..S-015: power-on/title, Select menu, opponent intro, course map, race start (false start), top-down,
behind-view and finish segments, result screen (natural loss), DRYDOCK purchases/exit, rematch intro
(all natural); RAM-patched mode entries ($0474 = 1/3/9/11/13/15) for behind-view race, DRYDOCK, result,
harbor top-down, alternate course map; timer patch at finish for a win and second course; $0470 dialog
stage patches (to "championship" dialog). Ending/credits and two-player mode not reached.
Frames: analysis/round-001/frames/; reusable snapshots (same-build): analysis/round-001/snapshots/.

## Findings

- MMC1 PRG mode 3 (control $1E); bank switching via SetPrgBank $C16B and the NMI; per-mode NMI handler
  table $C07D + bank table $C09F; each 16K bank has a JMP entry table at $8000 and a replicated reset stub.
- Mode map (gameplay.md): 1/2 behind-view race (bank 2), 3/4 DRYDOCK (bank 1), 5/6 title (bank 0),
  7/8 side-view start/finish (bank 6), 9/10 result (fixed), 11/12 top-down (fixed code + bank 5 data),
  13-16 intro/map (bank 3). Sound driver = bank 4, entered from NMI.
- RAM routine at $04A3-$04C1 is copied from fixed-bank $CE01 (classified Data, L-007).
- ASCII dialog text in bank 3; "SUPER SLO MO" string in bank 6 (L-004).

## Leads

Consumed: none (fresh workspace). Produced: L-001 (4 residual bytes), L-002 (refine generic data into
tables/text/nametables), L-003 (progression/ending), L-004 (SUPER SLO MO), L-005 (two-player mode),
L-006 (confirm Static-only code), L-007 (RAM blit template).

## Unresolved questions

- Are $94C3 (clc/rts), $9A97 (pla) and $EC37 (rts) dead code or data? No reference found (L-001).
- Opponent/progression state: $0470 is a dialog/stage selector reused in races; opponent never changed.
- Exact extents/semantics of the large generic data blocks (one region per gap; no table schema claimed).

## Deferred work

- Ending/credits, later opponents, difficulty progression, two-player mode (L-003, L-005).
- Splitting generic data into labeled tables (commentary/redirect, L-002); routine labels beyond
  the ~40 structural labels given (Reset, Nmi, SetPrgBank, ReadJoypads, mode handlers, bank entries).

## Toolkit issues

analysis/toolkit-issues.md: 1 confirmed bug (TI-001 `emulator.input` button/pressed form silently
ignored), 1 documentation bug (TI-003 discover_context parameter names), 2 missing features
(TI-002 MMC1 static discovery stops at every JSR/indexed store; TI-004 tracing ~10x slowdown and
trace.clear wiping coverage aggregates), 1 workflow note (TI-005 reset clears snapshots). No blockers.
