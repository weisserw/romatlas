# Round 1 disassembly handoff

- Scope: first pass on a fresh workspace (Dynowarz, NTSC, MMC1, 128K PRG / 128K CHR).
  Baseline established once; static bank-aware discovery from vectors; broad gameplay
  scenarios (title, stage 1, all 29 scenes via RAM shortcut, game over, ending credits,
  password menu).
- Output checkpoint: **pass-001** (maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json). Verification: map validate ok, generation ok,
  verify ok=true, byte_identical=true. Internal store analysis/state.json, export maps/current.json.
- ROM classification: 87.63% (229740 / 262160 bytes classified; 32420 bytes unknown).
  Code 29372, Data 58175, Padding 11121, Image (CHR) 131072. Per-bank table in analysis/progress.md.
- Status: incomplete.

## Findings
- Bank layout, RAM contracts ($84 scene, $B6 exit code, $D0 current PRG bank, $12/$D6 pad),
  SetPrgBank $C85D (`lda #n / jsr $C85D`), dispatcher JSR $A31C with inline tables: see
  analysis/investigation.md and analysis/gameplay.md.
- All 7564 observed instruction starts agree with the static traversal (0 overlaps/conflicts).
- 65C02 PHX/PLX bytes at $E56D/$E57D execute as NOPs (L-006).

## Unresolved / deferred (analysis/leads.json)
- L-001 16K bank 1 $8484-$9FFF (7036 B): table + apparent stale sound-code copies.
- L-002 8K banks 3/5/7 $A000-$B863 (3 x 6244 B): duplicated common segment with an
  unreferenced code-like routine at $A78D.
- L-003 8K bank 11 $A000-$B863 (6244 B): near-copy of bank 9 code/tables.
- L-004 small unreferenced code-like fragments in 16K banks 2/3/4 (~585 B), likely targets of
  unresolved indirect jumps (sound engine, object engine).
- L-005 fixed bank $C75C, $DF7F, $ED88-$ED9A (divide-by-10 routine, no caller found).
- L-007 natural ending/password entry not achieved (ending reached only with $B6=3 patch).
- Static code (14132 bytes) has static-only reachability; no unused/dead claims were made.

## Artifacts
- analysis/progress.md, analysis/investigation.md, analysis/leads.json, analysis/scenarios.json,
  analysis/gameplay.md, analysis/toolkit-issues.md (TK-001 confirmed bug: NES emulator.input
  needs `buttons` array; TK-002/TK-003 missing features; no blockers).
- traces/round01-observed-aggregates.json (coverage/edges/contexts dump),
  traces/round01-rom-reads-sample.json, traces/snap_title.json, traces/snap_st1_start.json
  (same-build snapshots).
- Local tools: tools/sdis.py (traversal), tools/build.py/final.py (roots, tables),
  tools/classify.py/plan_data.py (gap classification), tools/annotate_code.py,
  tools/annotate_data.py, tools/rpcd.py + tools/rpc.py (persistent serve bridge; NES input via
  `hold()`), tools/scen.py/scen2.py (scenario scripts).
