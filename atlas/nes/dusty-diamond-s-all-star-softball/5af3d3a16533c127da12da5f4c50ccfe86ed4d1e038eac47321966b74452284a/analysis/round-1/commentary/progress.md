# Commentary progress

## Round 1 (2026-12-08) - complete for current classified source

Prepared from checkpoint pass-001 (maps/current.json = maps/pass-001.json, analysis/state.json);
frozen baseline in before/, baseline.json, phase1-state.json (byte-identical at preparation).

### Method (resumable)
- source/ is produced by `python3 tools/build.py emit` from the frozen before/game.asm plus the
  knowledge base tools/kb_*.py (kb_ram.py: RAM/hardware/constants; kb_fixed.py; kb_bank0..6.py).
  Edit the kb files and re-emit; do not hand-edit source/*.asm (it would be overwritten).
  Bytes never change: every symbol/expression resolves to the original operand; ca65/ld65 and
  `commentary.py verify` prove identity.
- Source layout: game.asm (header, includes, CHR), hardware.inc, ram.inc, bank0..6.asm, fixed.asm.
  Each phase-1 region keeps a `; [phys 0x.....-0x..... Kind/Provenance]` marker.
- Automatic parts of build.py: bank-qualified routine/branch labels, cross-scope globals,
  data labels named after their consuming routine, `#<Label/#>Label` for immediate pointer
  pairs, SCENE_*/REQ_* constants, `.word` tables for phase-1 dispatch tables and the
  SceneFrameTable, far-call/trampoline/API naming, condition-derived branch labels, notes for
  every unknown range (neighbours, code-likeness, operand references, lead).
- tools/build.py listing -> tools/out/bankN.lst; tools/digest.py and compact.sh give compact
  views; tools/review.py refreshes review.json (scaffold untouched); tools/emu.py is a bounded
  read-only emulator probe (pass-001 snapshots gunzipped to /tmp/cm).

### Scope and results
- All 7 switched banks and the fixed bank: 1,141 code labels with routine-level names; 989 have
  hand-written header comments (kb), 150 trampolines/API slots/far-call stubs/dispatchers have
  generated one-line descriptions, 2 shared tails were named by hand.  No Sub_<addr> remain.
- 217 RAM symbols + scene-local aliases, 32 hardware names, SCENE_*/REQ_* constants.
- ~2,000 local branch labels: hand-named in core routines (NMI, FarCall, MainLoop, count
  resolution), otherwise mechanical (@return/@loop/condition-derived; 565 plain @skip).
- Data: phase-1 labels kept; referenced data named by consumer or role; 80 unknown ranges have
  honest notes (several now carry structural evidence for redirect, see uncertainties.md).
- review.json: all 1,593 scaffold entries reviewed with source locations; 1,456 units.
  editorial_audit stays pending (final acceptance is a separate gate).
- Runtime probes (bounded, read-only): SceneId values confirmed for title (1), batting view (2),
  field select (5), draft (6), lineup (7), local-rules sign ($0A), password ($0C), logo ($0D);
  SlowPitch ($F3) confirmed by the 2P slow-pitch snapshot.

### Verification
- `python3 /root/romatlas/scripts/commentary.py verify <workspace>` -> commentary/verification.json:
  ok=true, byte_identical=true (final run after the last edit).
- Reading copy refreshed: commentary/reading-after.asm.

### Remaining / deferred
- None for current-source readability.  Semantic depth limits and redirect questions are in
  commentary/uncertainties.md.  Classification is unchanged (98.57%, 3,749 unknown bytes).
