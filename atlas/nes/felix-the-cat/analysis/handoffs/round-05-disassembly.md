# Round 5: disassembly handoff (final acceptance)

Input: checkpoint pass-004 plus redirect r04-a (analysis/handoffs/round-04-redirect.md), lead L033.

## Checkpoint
- pass-005: maps/pass-005.json (= maps/current.json), generated/pass-005,
  analysis/pass-005-verification.json: ok true, **byte_identical true**,
  map_sha256 10a4279083e58f840298097a63c8d2153f00ea5d76b556ea6b22625a73e508bc.
- State: analysis/state.json saved (1401 regions). Input ROM unchanged (sha256 checked by run.py).
  The JSON-RPC server was started for this pass and has been stopped.

## Follow-up checkpoint (supersedes pass-005 as current)
- pass-006: maps/pass-006.json (= maps/current.json), generated/pass-006,
  analysis/pass-006-verification.json: ok true, **byte_identical true**,
  map_sha256 8d665488ece2fbccdcaca5010a5d440e679ea25e227c85ee5bbab73f8db1d4b9.
- Single edit: region 0x43D4 (id 2659) evidence wording StatusBarTemplate -> BossBonusDisplayTemplate;
  all other fields and regions unchanged (asserted). Tool traces/round-05/tools/fix_43d4.py,
  log traces/round-05/annotate_r5b_log.json. Server started and stopped.

## Classification
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
No region kind, extent, provenance or confidence changed (asserted on before/after dumps in
traces/round-05/scratch). Per-bank counts are as in Round 4.

## Lead outcomes
| Lead | Outcome | Map change |
|---|---|---|
| L033 | verified | 0x106C0 (bank 8 $86B0-$86CF, Data 0.95): label StatusBarTemplate -> BossBonusDisplayTemplate; evidence drops the "label kept" note and lists digit tiles for worlds 1-7/9. 11 Static code regions: S011 artificial-only fetch notes (233 starts from r04-a bv_11/14/16/18) |
| L032 | left ready (commentary-only) | none |

Tool: traces/round-05/tools/annotate_r5.py; checks traces/round-05/verify_leads.json;
changed records traces/round-05/annotate_r5_changed_regions.json.

## For final-acceptance commentary
- Apply L032: RoundInfoTable header and notes/15a-modes.txt -> "bit 7: longer time limit -
  RoundStartMode starts these rounds at 250 instead of 200 (set for 4-2, 4-3, 5-2, 6-1, 7-1, 9-3)".
- StateList_Type27 note: worlds 1-7 and 9 seen in states 3-9/11 in artificial arena visits;
  world 8 (state 10) not visited. Optionally cite the world-5 run for the BossFireControl
  state-7 walk.
- Source already uses BossBonusDisplayTemplate; map label now matches.
- Fixed (coordinator follow-up): region 0x43D4 evidence prose now says "BossBonusDisplayTemplate
  copy at $6F00" (checkpoint pass-006). The only remaining "StatusBarTemplate" text in the map is the
  intentional rename note on region 0x106C0.

## Gameplay
No new runs; scenarios.json unchanged (S011 visited, S012 world-8 boss attempted/not reached).

## Toolkit
No new issues (analysis/toolkit-issues.md unchanged).
