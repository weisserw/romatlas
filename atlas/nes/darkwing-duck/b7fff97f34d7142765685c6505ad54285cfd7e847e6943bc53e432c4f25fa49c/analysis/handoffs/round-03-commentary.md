# Round 3 - commentary handoff

Status: COMPLETE for current-source readability on the pass-003 map (editorial audit still
pending by design; reserved for final acceptance).

## Scope
- Map changed (pass-002 -> pass-003), so the whole round-2 commentary was preserved under
  analysis/round-2/commentary/ and commentary/ was re-prepared (`commentary.py prepare`,
  baseline byte-identical).  The generator (commentary/tools) and the hand database notes.py
  were carried forward; every key still resolves, so all prior names, comments and review
  credit re-applied.  Edit flow unchanged: edit commentary/tools/notes.py, then
  `cd commentary/tools && python3 asmtool.py review`.
- Changed regions (bank 8 spawn data): hand notes for the spawn-list tail $8A0A-$8AB2,
  SpawnTemplates $8AB3-$8C56 (+0 ObjFlags, +1 ObjType, +2 ObjAnim, +3 ObjHitbox; 105 records;
  value ranges), SpawnHealth $8C57-$8DFA (byte 0 ObjHealth, bytes 1-3 zero/unread, shared
  index), $8DFB-$8EFF (probable fill, no reader).  Consumer SpawnFromList rewritten (inputs,
  used-bit test, record copy) with symbolic immediates; SpawnUsedBitMasks named; the six
  phase-1 "generic" pieces inside $81EB-$8AB2 now name the stage/field lists they hold.
- Stale notes corrected from the round-2 redirect: door types $70-$7D lead to timed rooms
  (type-$5E controller, 30 s TIME countdown, warp to the return section), not boss rooms;
  boss rooms = even sections $02-$0E (stage 0 -> $02, final -> $0E).  Renames: BossFlag ->
  TimedRoomFlag, SpawnBossHudObject -> SpawnTimedRoomController, BossPickAttackSlot15 ->
  PickGrabberPosition, CheckBossEdges -> CheckRoomEdges; new TimerHud ($05E8),
  TimerHudTemplate ($C91C), GrabberPositionPicks ($946E).  Ending: permanent 'THE END' screen
  after GameHalt=$FF (no credits/return).  $F3-$F7: never requested by the game.  $F68F: 0.6
  with the carry argument.  BossDefeated trigger (BossDamage >= $10) was already documented.

## Readability assessment (all source)
- All classified code and data remain at the round-2 standard (routine purpose comments,
  role-named branches, block comments, consumer-based table names); this round's changes and
  their dependencies were re-read.  Weakest spots unchanged and documented: 74 raw ROM operands
  (mostly SpawnChild offset tables used through Temp/PHA, reset stub, sound driver $8000/$8001
  writes), mechanical <Field>Tbl names, tentative game meanings in commentary/uncertainties.md.

## Remaining gaps
- None for current-source readability.  Classification: 0 unknown bytes (pass-003).
- Open meanings only (uncertainties.md): Q2 SndReadByte $8000/$8001 writes; ending actor
  identities; TimerHudTemplate header bytes; normal route from a stage into its boss section.

## Verification
- `python3 commentary/tools/asmtool.py review`: 922/922 entries, 582/582 units reviewed.
- `commentary.py verify`: byte_identical=true (fresh, commentary/verification.json).
- `commentary.py read`: commentary/reading-after.asm refreshed.
- Toolkit, input ROM and maps untouched; no new toolkit issues.

## Recommendation
Proceed to final acceptance (editorial audit).  No blockers.
