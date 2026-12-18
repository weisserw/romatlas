# Round 1 disassembly handoff

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

- Scope: one full disassembly pass from an empty map. Checkpoint `pass-001-final` (maps/pass-001-final.json,
  generated/pass-001-final), byte-identical. Toolkit: no toolkit issues found.
- Counts per bank and method: [progress.md](../progress.md). Questions: [investigation.md](../investigation.md).
- Scenarios: [scenarios.json](../scenarios.json); all 25 linked nodes, both boss fights, game over, continue, ending and credits.
  Most are RAM-patched. Unpatched: boot, title, map, one stage, high scores, title cheat, ending text.
- Findings: MMC1 with bank 7 fixed; 17 stage slots (index 15 is a dummy); 117 object handlers; Ocean sound driver
  fully decoded; title cheat reveals the ending.
- Names: routines with a known role have names; the rest use Sub_/Handler_/Code_ plus bank and address, and
  object handlers use ObjTypeXX. These are the main work for commentary.
- Weak points: 153 code regions never seen executing; specific roles of small object tables rest on static reading;
  fill noise is generic data.
- Deferred: name entry, player 2 turn, full play-through without patches. Open leads: L1-L3 in [leads.json](../leads.json).
- Reproduce: tools/build_map.py, load_map.py, tour.py, terminal.py (need scratch/state-new.json and the snapshots, kept in evidence/).
