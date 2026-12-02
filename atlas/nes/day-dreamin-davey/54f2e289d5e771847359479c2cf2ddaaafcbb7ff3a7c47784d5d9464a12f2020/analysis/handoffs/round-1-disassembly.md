# Round 1 disassembly handoff

- Scope: first pass on a fresh workspace: baseline, gameplay scenarios (boot -> credits via passwords), observed+static code classification, structural/generic data.
- Checkpoint: **pass-002** (maps/pass-002.json, generated/pass-002, analysis/pass-002-verification.json: ok, byte_identical). Earlier intermediate: pass-001.
- Verification: map.validate ok; checkpoint rebuild byte-identical.
- Result: ROM classification: 50.41% (198244 / 393232 bytes classified; 194988 bytes unknown). Per-bank: analysis/round1-stats.txt.
- Status: finished (easy-gain pass complete), ROM INCOMPLETE.

## Findings
- MMC1 PRG mode 3 throughout; fixed banks 30/31; SetPRGBank $E337 and constant setters; NMI via RAM vector $0091; game-mode / command / sound dispatch tables bounded (analysis/investigation.md).
- All 11 published passwords + credits work on this ROM; route recipes in analysis/scenarios.json; snapshots traces/snaps/*.json (title, menu, stage1-10, final; same-build only).
- Code: 29,151 bytes (20,312 observed). Static rules and limits in analysis/investigation.md; generator scripts tools/build_code.py, tools/build_data.py, tools/build_map.py (`--fresh` rebuilds state from analysis/round1/*.json + traces/obs-round1.json reproducibly).

## Unresolved questions / deferred work (see analysis/leads.json)
- L001 banked JSR continuations; L002 banked JMP (zp) dispatch tables; L003 unreached fixed-bank fragments (~1 KB).
- L004 largest residual: 8K banks 0-23 (mostly level/map-like data, no consumer evidence yet). Suggest Read-event tracing during a stage load to identify loaders/consumers per bank.
- L005 truncated data gaps; L006 bosses/stage clear/death not visited (RAM contract for stage/HP unknown); L007 sound data formats.

## Toolkit
analysis/toolkit-issues.md: TK-001 (confirmed bug: NES emulator.input needs `buttons` array; documented button/pressed silently ignored), TK-002, TK-003 (missing features), TK-004 (suspected doc mismatch). No blockers.

## Tools for resume
tools/daemon.py + tools/c.py (persistent serve bridge over /tmp/ra54f2.sock; background job limits kill it after 2 h), tools/play.py (input token runner), tools/pw.py (password inputs), tools/batch1.py (full round-1 scenario batch, ~41 min with tracing).
