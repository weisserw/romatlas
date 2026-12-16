# Round 1 disassembly handoff

## Scope
One disassembly pass on a fresh workspace (Defenders of Dynatron City, NES MMC3, 128K PRG + 128K CHR).
Baseline created; four traced gameplay segments; custom bounded static walker; dispatch-table seeding;
generic non-code data test.

## Checkpoint and verification
- Checkpoint `pass-001`: maps/pass-001.json (= maps/current.json, analysis/state.json), generated/pass-001.
- analysis/pass-001-verification.json: ok=true, byte_identical=true, rom sha256 7ed3cc25...251f, map sha256 e8a22320...6266.

## Classification
ROM classification: 94.91% (248806 / 262160 bytes classified; 13354 bytes unknown).
- Image (CHR-ROM) 131072; Data 92207; Code 25527 (Observed 10953 / Static 14574). Incomplete.
- Per-bank code/data/unknown: analysis/investigation.md (banks 8: 3524 unknown, 9: 1370, 15: 885, 14: 844, 12: 756 ...).

## Findings
- Reset $FFF2 sets MMC3 PRG mode 0; banks 14/15 fixed at $C000/$E000 in every observed context.
- Joypad read bank 8 $80CA (buttons -> $54/$55, previous -> $52). NMI $C08E, IRQ $FE80.
- Four jump tables with handler targets (labels B9_Dispatch*, B13_ObjDispatch*, B10_Dispatch*, ScriptCmd*);
  ScriptCmd extent (98) is an adjacency inference - reviewers should check it (investigation.md item 4).
- Generic data blocks rely on a calibrated non-code test (0 false flags on 10934 observed code bytes);
  meaning/format of most blocks unknown. Methods: analysis/tools/noncode.py, walk2.py, seeds.py.
- Code regions use a minimal view context (own slot + 14/15); the other switchable slot is null.

## Unresolved questions / deferred work
- L-001: code-like gaps in bank 8 ($840B, $9A88, $9724, $8B4A) never executed in chapter 1.
- L-002: residual gaps in banks 9/12/13/14/15; two rejected dispatch targets ($A5CF bank 13, $A046 ScriptCmd[87]).
- L-003: ~4.3 KB residue in data banks 0-7.
- L-004: other pointer tables (list in investigation.md).
- L-005: later chapters/blimp/boss/ending not reached; need chapter/progress RAM contract (chapter-1 scroll stops at Mega Mall).
- L-006: RAM jump vectors $92/$94/$96/$D5/$D7/$C3 writers. L-007: walker stop sites.

## Artifacts
- analysis/state.json, maps/current.json, maps/pass-001.json, generated/pass-001
- traces/obs-seg01-boot-title.json, obs-seg02-select-ch1.json, obs-seg03-menu-hero2.json, obs-seg04-menu-hero-switch.json
- traces/romreads-noncode.json (noisy: includes dummy reads), traces/snap-ch1-start.json (chapter 1 start snapshot, same binary)
- analysis/scenarios.json, analysis/leads.json, analysis/investigation.md, analysis/gameplay.md
- analysis/toolkit-issues.md (TK-001 confirmed bug, TK-002 missing feature; none blocking)
- analysis/tools/*.py (RPC daemon/client, walker, non-code test, table seeding, stats)
