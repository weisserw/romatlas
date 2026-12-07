# Round 1 disassembly handoff

- Scope: fresh workspace -> inspect, baseline (verified), one disassembly pass. Game identified:
  Destiny of an Emperor (Capcom, NES US 1989), MMC1 PRG mode 3, CHR-RAM, battery.
- Output checkpoint: **pass-001** (maps/pass-001.json, generated/pass-001,
  analysis/pass-001-verification.json). Verification: ok=true, byte_identical=true.
  State: analysis/state.json (== maps/current.json content).
- ROM classification: 48.07% (126008 / 262160 bytes classified; 136152 bytes unknown).
- Pass status: **complete for this pass's easy gains** (ROM incomplete). Not interrupted.

## Findings
- Fixed banks 30/31 hold the kernel: RESET $FFD8 -> $EFC9, NMI/IRQ $EE79, bank select $C4AA/$C4B7
  (MMC1 PRG reg via $FFF9), MMC1 reset/control $C460. Code banks (16K): 8 (file 0x20010, sound engine +
  battle?), 13 (0x34010), 14 (0x38010), 15 (fixed). Banks 0-9 graphics.
- Inline-argument contracts: $C25A (2-byte inline word), $C10C (inline jump table), $C4E4 (inline
  255-byte RAM routine). See analysis/investigation.md.
- Per-bank counts in analysis/progress.md; evidence/method in analysis/investigation.md;
  routes in analysis/scenarios.json; game notes in analysis/gameplay.md.
- Tooling (local scratch, not deliverables): analysis/scratch-tools/ (proxy.py/rpc.py JSON-RPC driver,
  closure.py static closure, data_regions.py + build_map.py compose the map that is map.load-validated,
  coverage.json/reads.json evidence, inputs.log raw input log). Snapshots: analysis/snapshots/*.json.
  Rebuild the map: python3 closure.py; python3 data_regions.py; python3 build_map.py; map.load
  candidate_map.json; gaprefs.select() regenerates gapdata.json from the saved state.

## Unresolved questions / deferred work
- ~100 KiB unknown in banks 10-15, 17-25, 27: data-like, consumers unknown (L004, L005 text compression,
  L006 sound data).
- Code-like gaps in fixed banks without callers incl. far-call trampolines at $E994 (L002, L003).
- RAM-executed inline routines after JSR $C4E4 (L001); switchable-target dispatch table at $F1B1 (L008).
- Gameplay: shop/inn/save, tactics, level-up, later chapters, ending were not reached; progression RAM
  contract unknown (L007). Traced emulation runs at ~1.3 fps (TK-004), which bounded gameplay breadth.

## Leads produced
L001-L009 (analysis/leads.json). None consumed.

## Toolkit issues
analysis/toolkit-issues.md: TK-001 (emulator.input button/pressed silently ignored; confirmed),
TK-002 (discover_context param names differ from docs; confirmed), TK-003 (static discovery stops at every
JSR on MMC1; missing feature), TK-004 (~12x tracing slowdown; missing feature), TK-005 (Read events appear
to include instruction bytes; suspected). None blocking.
