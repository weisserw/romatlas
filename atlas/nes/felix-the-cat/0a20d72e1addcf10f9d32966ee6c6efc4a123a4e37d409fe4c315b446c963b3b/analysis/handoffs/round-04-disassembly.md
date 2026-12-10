# Round 4: disassembly handoff

Input: checkpoint pass-003 plus the ready redirect leads L030 and L031
(analysis/handoffs/round-03-redirect.md; evidence in analysis/redirect/r03-a/).

## Checkpoint
- pass-004: maps/pass-004.json (= maps/current.json), generated/pass-004,
  analysis/pass-004-verification.json: ok true, **byte_identical true**,
  map_sha256 c258b30994f3f2c48112428e2866493281a77ff7711754c7c89dc84fdcfbf1da.
- State: analysis/state.json (1401 regions). The input ROM is unchanged (sha256 checked by
  run.py). The server was started for this pass and has been stopped.

## Classification
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).
No region kind, extent, label or provenance changed. The per-bank table is in
analysis/progress.md (Round 4).

## Lead outcomes
| Lead | Outcome | Map change |
|---|---|---|
| L030 | verified | 0x106C0 (32, Data): evidence rewritten as boss bonus display animation (metasprite +$00-$1C, frame list +$1D-$1F, consumer DrawObjectMetasprite via type-$27 animation 1 = $6F1D); conf 0.95; label StatusBarTemplate kept. 0x43D4 evidence notes the RAM word $6F1D at $83D2 |
| L031 | verified | 0x1E07E: $E0DB generic defeat-setter note. 27 Static code regions: artificial-only fetch notes (768 starts, r03-a runs); provenance kept Static |

ROM checks: traces/round-04/verify_leads.json. Tool: traces/round-04/tools/annotate_r4.py.
Changed records: traces/round-04/annotate_r4_changed_regions.json.

## Gameplay
There were no new runs. The saved r03-a evidence was reused. scenarios.json S009 and S010 now
have a map_use note. Bosses for worlds 4-8 are still unvisited; they share handlers that have
already run.

## For commentary
- Rewrite the StatusBarTemplate header with the P/ts tiles, frame list and DrawObjectMetasprite
  consumer.
- Update the RamVramCmd symbol note and the type-$27 animation list note ($6F1D).
- Rewrite the BossDefeated_Explode header, replacing "probably set by the shared hit code" with
  the $E0DB chain.
- Update the BossDefeated_Tally text: the count byte hides leading zero digits.
- Update the StateList_Type27 note: states 4/5/11 were observed artificially.
- Then drop uncertainty items 1 and 2.
- The label is still the misnomer StatusBarTemplate. A rename to BossBonusDisplayTemplate is
  optional and would need a matching map edit.

## Status
**Incomplete** for completion gates. There are 0 unknown bytes, but the commentary refresh,
final acceptance and the editorial audit are still pending. Natural reachability of the
Static boss code is still unproven.
Toolkit: no new issues (TK-001..TK-003 unchanged, analysis/toolkit-issues.md).
