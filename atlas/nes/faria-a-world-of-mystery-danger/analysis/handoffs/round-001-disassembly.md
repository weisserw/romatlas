# Round 1 disassembly handoff

Status: incomplete (easy gains taken; 1,522 bytes unknown; commentary not started).

## Scope
Fresh workspace: inspect + baseline, game identification, traced gameplay (startup, town, overworld, battle,
death/revival), bank-aware static recursive descent, generic-data classification of non-code gaps, CHR/header.

## Checkpoint / verification
- Checkpoint `pass-001`: maps/pass-001.json, generated/pass-001, analysis/pass-001-verification.json
  (validate ok, generate ok, byte_identical true). Internal state: analysis/state.json; export maps/current.json.
- ROM classification: 99.42% (260638 / 262160 bytes classified; 1522 bytes unknown).
- Per-bank table: analysis/progress.md ("Round 1 disassembly").

## Findings
- Game: Faria - A World of Mystery & Danger! (USA assumed). MMC1 16K PRG mode, bank 7 fixed at $C000 (verified on all observed contexts).
- Key routines: Reset $FFD0 (inc $FFFE; jmp $C000), NMI $CF35, MMC1 write $C889, far call $C075 with
  122-entry tables $D2F4/$D36E/$D3E8 (16K bank numbers), dispatcher $E3C9/$E3DD, joypad $CA7F/$CA92 -> $F7, frame wait $CA5E.
- Code 74,171 bytes (28,030 Observed, 46,141 Static); data 186,467 (incl. 131,072 CHR); details analysis/investigation.md.

## Gameplay scenarios exercised
S1 startup/menu/name/intro, S2 town/interior dialogue, S3 overworld/battle/death->inn (analysis/scenarios.json;
snapshots analysis/snapshots/*.json; route tools/route_startup.sh; input log analysis/input-log.jsonl).

## Unresolved questions
1. Bank context of fixed-bank calls into $8000 window ($F7xx-$FFxx, $D4xx-$D6xx); bank-4 code candidates $ACE9/$BE62 (L-001).
2. 50 residual code-like/small unknown ranges (L-002; analysis/round-001/unknown-ranges.txt).
3. Far-call entries 117/118 pointing at non-code (L-003); formats of ~55 KB generic data (L-004).
4. Progression RAM contract for towers/caves/bosses/ending (L-005); low observed coverage of bank 3 (L-006).

## Deferred work
Later-game milestones (S4 deferred), text encoding, data-table semantics, labels/commentary.

## Toolkit findings
analysis/toolkit-issues.md: TK-001 confirmed bug (NES emulator.input ignores documented button/pressed; use
{port,buttons}), TK-002 performance limitation (tracing ~0.3 s/frame), TK-003 missing feature + param bug
(static discovery halts at JSR on MMC1; `budget` ignored, uses `max_instructions`). None blocking.

## Artifacts
- Tools: tools/daemon.py, tools/rpc.py, tools/act.py, tools/shot.py, tools/closure.py, tools/buildmap.py, tools/ambig.py, tools/m6502.py
- Closure input: analysis/round-001/closure-config.json; observed coverage: analysis/round-001/coverage-observed.json
- Scratch (disposable, ~10 MB): scratch/ (closure outputs, contexts dump) — safe to prune.
