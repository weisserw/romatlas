# Round 3 disassembly handoff (Cowboy Kid, NES MMC3) - pass-003

Status: COMPLETED pass (not interrupted). Input pass-002, output checkpoint pass-003.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

## Checkpoint and verification
- maps/pass-003.json, generated/pass-003, analysis/pass-003-verification.json: ok true,
  byte_identical true, map sha256 3def28c567f9...e856.
- map.validate ok. analysis/state.json == maps/current.json == maps/pass-003.json.
- input/game.nes is unchanged (sha256 f020fe86...). The configured binary
  /root/romatlas/target/release/romatlas was used through `run.py serve`. The toolkit was not
  modified. All servers I started are stopped.

## What changed in the map
- **Annotation-only.** Evidence strings were appended on 238 Static code regions.
- Nothing else changed: offsets, lengths, kinds, provenance (still Static), confidence, labels,
  views and region ids are the same as in pass-002. This was verified with a field-by-field
  diff: 0 regions differ outside `evidence`.
- Commentary should carry over unchanged. The next commentary phase only needs to sync.

## L013 (verified)
- 238 Static code regions are recorded as having observed instruction fetches in
  artificial-state scenarios:
  - all 219 regions listed by r02-a;
  - 5 more fetched by the r02-a runs;
  - 14 fetched only by the round-3 arena runs.
- The note says that this is not natural reachability. Provenance is deliberately kept Static.
- Contradiction check: 0 executed offsets lie outside Code, and none lies in the
  confidence-0.6 stubs.
- Region list: analysis/round-03/l013-regions.json. Tool: analysis/round-03/tools/l013.py.

## L011 (verified, one bounded attempt series)
- The missing fact was the entry-point id for each arena. It comes from the exit records
  (cellA, cellB, flags, entry; $E6 = flags & $3F), found statically in StageExitTables
  (28:$AF2B) with tools/scanexits.py.
- The warps used the door contract ($E6, $E9, $E5=1, $81=4):
  - **S25**: stage 2 ($84=1), from st2_town, $E6=$1A $E9=$3D. Reached area $51. The boss fight
    started (BossPhase 2), with the boss and henchmen in the fenced arena.
  - **S26**: stage 4 ($84=3), from a new st3_town snapshot, $E6=$17 $E9=$52. Reached area
    $2D. Script $0D dialogue ("COME MY EAGLES..."), then the boss appeared (BossPhase 4).
  - **S27**: stage 5 ($84=4), $E6=$26 $E9=$68. Reached area $3C. The dialogue played ("I AM
    RIDER OF THE WINDS. COME IN MY TENT..."), but the fight did not start. The tent-entry
    contract is unknown and deferred.
- Coverage: the arena runs executed 631 ROM offsets not in the redirect coverage, all of
  them in Code. This is artificial state, not natural reachability.
- Kept: analysis/round-03/scratch/st3_town.bin and st4_town.bin, the three coverage JSONs and
  the frames. Scratch is 15 MB.

## Other leads
- L012 is commentary-only and was left for the commentary phase. L011 and L013 are closed. No
  correction leads.

## Toolkit
No new toolkit issues found (analysis/toolkit-issues.md; TK-001..TK-004 unchanged).

## Recommendation
No classification work remains. Next: a commentary sync for L012, plus the new arena facts
(the exit-record entry points; area $51/$2D/$3C arenas), then final acceptance.
