# Round 1 disassembly handoff

- Scope: one disassembly pass from an empty map: baseline, observed + static code discovery, broad gameplay
  scenarios (some via RAM patches), structural/generic data classification.
- Checkpoint: **pass-001** (maps/pass-001.json, generated/pass-001). Verification: analysis/pass-001-verification.json
  — ok, byte_identical true. Internal store analysis/state.json; export maps/current.json (validated).
- Baseline: maps/baseline.json, generated/baseline (verified).

ROM classification: 94.69% (248233 / 262160 bytes classified; 13927 bytes unknown).

Per-bank counts: table in analysis/progress.md (Round 1 section). Unknown by 8K PRG bank: 0:1151 1:118 2:933 3:4815
4:614 5:331 6:1698 7:878 8:252 9:0 10:225 11:402 12:994 13:1128 14:115 15:273; header and CHR fully classified.
Status: incomplete.

## Findings
- Game: Dungeon Magic: Sword of the Elements (US). MMC1, 16K PRG mode with bank 7 fixed at $C000; `$C223`
  (SetPrgBank16K) writes A to $E000 (16K bank n -> 8K banks 2n,2n+1); `$1F` = current bank.
- Frame loop entirely in NMI `$C0BE`; reset at `$C000` ends in `JMP $C096` idle loop. State machine `$02`
  (0 boot,1 title,2 intro,3 menu,4 game,5 ending) via inline jump-table dispatcher `$C63E`; 13 inline tables found.
- Code is concentrated in banks 14/15 (fixed), 5 (16K bank 2: per-frame $AB00), 12 (16K bank 6: $8010 per frame),
  1, 7, 8, 4, 10. Banks 3, 9, 13 contain no discovered code.
- Text strings use ASCII letters with $0A newline, $A0-$AF punctuation, $FF terminator.
- Method and evidence: analysis/investigation.md; tools in analysis/tools/ (sa.py, build_map.py, data_rules.py,
  data_gaps.py, finalize.py, play.py). Local evidence: traces/observed.json, snapshots traces/snap_f200.json,
  traces/snap_forest.json.

## Leads produced
L-001 residual unknown spans; L-002 per-bank $8010 word tables; L-003 area-transition RAM contract;
L-004 battle victory/shops coverage; L-005 bank-4 $9800 entry; L-006 RAM/state map for commentary;
L-007 power-on reset-stub classification review; L-008 toolkit discovery workaround (analysis/leads.json).

## Unresolved questions
- Whether residual unknown spans (esp. bank 3, 4815 B) are structured tables or undiscovered code.
- Specific roles of generic data (65995 B classified generic Data via the no-plausible-decode test, confidence 0.6).
- Area/town/dungeon selection contract; shops, inn, victories, bosses not visited naturally.

## Deferred work
- Redirect: L-001..L-005. Commentary: labels/comments for state machine, NMI, bank switching (L-006).
- Toolkit issues: TK-001 (confirmed bug), TK-002, TK-003 (missing features) in analysis/toolkit-issues.md; no toolkit changes made.
