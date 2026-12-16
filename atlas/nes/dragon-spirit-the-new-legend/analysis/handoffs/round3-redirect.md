# Round 3 redirect handoff (attempt r3-a1) - FINISHED: no conflicts; recommend final acceptance

## Checkpoint
- Input: pass-004 (maps/current.json == maps/pass-004.json, map sha256 19e7ad9c...7d9b),
  262160/262160 bytes classified, 0 unknown. Commentary round 3 verified byte-identical.
- Unchanged by this phase: input/game.nes, maps, analysis/state.json, commentary source, toolkit
  binary. Proposed bytes: 0. Accepted bytes: n/a.

## 1. Fidelity trace of the late-game route (previously untraced)
Novelty/periodic chunk tracing (analysis/redirect/r3-a1/tools/tracerun.py; deterministic replay of
each 60-frame chunk) over: castle sub-stages 9->10->11->13->12, multi-head dragon boss, sorcerer,
final boss, blue ending/credits (10800 frames), gold route end + gold ending, and the
prologue -> new-game screens. 8 runs, 13,920 traced frames, 6964 distinct fetched opcodes,
18888 distinct ROM read offsets (table: analysis/redirect/r3-a1/notes.md).
- Fetches in Data/Image: 0. Mid-instruction fetches: 0. CPU address/bank-context mismatches: 0.
  Same result for the legacy traces (trace_r1b, r1-a1 trace_bt0/trace_end1).
- Data reads landing in Code: 0 unexplained; all were hardware dummy reads (after 1-byte opcodes,
  branch next-opcode, page-crossing taken branch, page-crossing indexed read), two verified per
  instruction with tools/whoreads.py.
- No conflict, so no fidelity lead.

## 2. Whole-bank data / large L010 ranges vs new traces
0 fetches in any Data region. Data reads observed in whole-bank Data banks 0,2,3,4,7,8,9,10,12 and
in the large L010 ranges (bank 1 text, bank 11 animation/palette tables, bank 13 tables, ObjOp
tables). Banks 5/6 and two fill/table ranges were not read in the sampled windows (no conflict).
Details: analysis/redirect/r3-a1/traces_summary.json.

## 3. Uncertainty questions pursued (commentary/uncertainties.md)
- NextAreaGold extent: runtime-confirmed 7 entries. The gold Area_Advance reads NextAreaGold+6 =
  the byte labelled CastleStageMusic[0] ($0C), so the gold route is areas 1, 3, 4, 7, then the final
  castle stage (AreaIndex 12). Gold ending visited: picture + "I'm scared of the dark..." text,
  then a held "The End" with no credits. Scenario S13 (artificial patches).
- MS0E/MS21/MS22: observed on a natural, unpatched route. After the prologue the game goes
  $18 -> $22 (scores) -> MS0E picture (objects $E9-$EB) -> $0F -> area card. MS0E is not an ending
  state. Scenario S14.
- L012 (lowest confidence): neither piece was fetched or read in any run. $C15C was touched only
  by the RTS dummy read. The decision stands, with no reachability claim.
- Blue ending: after "PRESENTED BY NAMCO", Start/A/B leave the game in state $1A.

## Leads
- L014 READY (low, commentary-only, 0 bytes): NextAreaGold 7 entries / gold route / gold ending /
  MS0E role corrections. It can be applied during the final editorial audit, and no
  disassembly cycle is needed.
- L015 OPTIONAL (low): 191 Static code regions (6465 B) now have observed fetches. This is a
  provenance upgrade only and not required.
- L005, L012: attempts appended (no change). Passes entry added.
- Records updated: analysis/leads.json, analysis/scenarios.json (S08/S11/S12 updated; S13, S14 new),
  analysis/progress.md.

## Rejection review (compact; full text in notes.md)
- "Execution contradicts classification": ruled out along all traced routes (above). Unexecuted
  Static code rests on unchanged static closure/dispatch evidence.
- L012: only static evidence exists, and the data competitor is still unsupported. Keep as is.
  This does not block.
- Banks 5/6 had no reads here. Hidden code has no fetch, reference or execution bank path, so
  generic data stands.
- Remaining uncertainties are semantic only (opcode/PlayerState meanings, MS20 scene). They are
  not pursued because they have no classification consequence. Unvisited: sound test and the
  continue screen; no open question depends on them.

## Recommendation
Proceed to final acceptance: the final editorial audit (`commentary.py audit`, applying L014's
comment corrections) and byte-identical verification. Optionally fold in L015. No disassembly
round is required.

## Evidence
analysis/redirect/r3-a1/{notes.md, traces_summary.json, traces/r3a1_union_coverage.json, tools/,
frames/, snapshots/gold_area12_card.json, snapshots/gold_ending_start.json}. Scratch removed.
