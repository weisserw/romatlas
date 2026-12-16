# Round 2 commentary handoff

- Status: **completed** (current-source readability scope).  ROM classification is separate
  and still INCOMPLETE: 99.91% (392887/393232 bytes, 345 unknown; pass-003).
- Checkpoint used: pass-003 (maps/current.json = analysis/state.json, sha256 9d3792d3...).
- Round-1 commentary preserved in full at analysis/round-1/commentary/ (plus
  analysis/round-1/tools/ and analysis/round-1/round-1-commentary.md).  A fresh baseline
  was prepared with `commentary.py prepare` (1567 scaffold entries, baseline byte-identical).
- Verification: `python3 /root/romatlas/scripts/commentary.py verify <ws>` -> ok,
  byte_identical (commentary/verification.json).  Reading copy refreshed:
  commentary/reading-after.asm.  editorial_audit stays pending (final acceptance only).

## Scope
- Carry-over by physical offset: the round-1 annotation spec (commentary/notes/*.txt) was
  re-applied to the pass-003 listing by `tools/cm.py emit`.  All round-1 instruction starts
  are unchanged in pass-003, so no carried label/comment was invalidated; records that new
  evidence contradicted were revised (see commentary/progress.md).
- New code: all ~8.8K bytes / 121 regions named and commented (commentary/notes/r2-b0d.txt,
  r2-b0e.txt, r2-misc.txt).  No auto `sub_`/`loc_` labels remain.
- New data: every block has a role/format note (format once per bank); zero runs inside a
  structure range are identified as such; the 18 unknown ranges carry an L020 note.
- review.json: 1567/1567 reviewed (1103 marked `carried_from: round-1`), 2249 units.

## Readability assessment
- Object behaviour system now complete at mechanism level: ObjBehaviourTable's 69 states
  (shooters, pursuers, pattern walkers, swoopers, biters, thieves, quake, rising objects),
  movement helpers, defeat reactions (18 classes) and player-contact handlers (16).
- Player items/attacks: item effects 1-11, beam/burst/swing/throw attack types, warp beam,
  slow effect (SlowMask/SlowTimer), projectile handler variants.
- Screens: shop/item-selection screen, light-gun style mini-game, special-scene phases.
- Sound: bank-6 effect stream opcodes 4-7 (loop, call table, call, return).
- Examples: ObjRunState, ObjAI_SwoopDown, ContactThief + DefeatReturnStolenItem, ShopBuy,
  ZapperPoll, AttackBurst/SpriteOffsetClip, SpecialScenePhase3, SfxOpLoop.

## Unresolved meanings / questions for redirect
1. Which object types use which ObjState (spawn records set ObjSpawnQueue+3): a static dump
   of the spawn lists ($A508/$A8AC/$AC0E/$AED3 bank $0E) against ObjBehaviourTable would tie
   ObjAI_* handlers to enemies.
2. Shop screen ($8551, ShopIndex $07AE, Money $043C): confirm by reaching a scene rectangle
   that sets $07AE (SceneRectCheck) in a bounded run; item handler table $B519 is unlabeled.
3. Mini-game ($8557) and ZapperPoll: is it a light-gun game or a d-pad cross-hair game?
   $07BF/$07B1 drivers; commands $62/$6F.  Not reached in traces.
4. Unreferenced code: fixed TrampolineB0D_851E/_8542/_852D, bank-$0D slots
   $8500/$8503/$8506/$8518/$8557 and SfxOpTable entry 7 have no static caller; also the 18
   L020 unknown fragments.  A Execute-trace over long gameplay could confirm or reject.
5. Counters/flags with mechanical names only: $043E, $07C1, $0782, $0623, $07A7, $05A7,
   $0545, $07ED, $05FC, $0540 (ObjEngaged).
6. Stage-clear contract (lead L021) still open.

## Remaining gaps
- None in current-source readability.  Classification gaps: 345 unknown bytes (L020).
- Toolkit: no new issues (analysis/toolkit-issues.md unchanged).
- Workspace tools changed (not toolkit): tools/cm.py (data-family notes, L020 unknown note),
  tools/cmreview.py (data units, carried_from marker, L020 summary).
