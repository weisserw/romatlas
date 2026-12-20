# Round 5 redirect handoff (attempt r005-a)

- Input: checkpoint pass-005 (map sha256 11a6be15...4faf; 262158/262160 classified; unknown 15:$F65E phys 128622 and
  15:$FFDC phys 131052) + accepted round-5 commentary. ROM/map/source/binary unchanged; research records only.
  Evidence: analysis/redirect/r005-a/checks.py, checks.txt, findings.txt (read-only). No runtime run (none discriminating).

## Findings (answers to the round-5 commentary questions; all readability-only, 0 bytes)
- (b) Type0AObjectScript 8:$9FEB-$9FF1 `3B 22 07 00 11 10 05` decodes tight under the handler contracts (12:$AB90, 12:$A229,
  12:$A50B take one operand + ScriptAdvanceTwo; 12:$A51C none): play sound $22, animation 0, wait ObjAnimTimer >= $10, delete.
  It's spawned by 11:$AFEB SpawnPlayerEffect (state/type $0A at the player position) on the power-up touch kill and on form loss.
  The handler contracts already settle this, so no trace is needed.
- (c) Projectile type 1 is the returning weapon. ThrowReturningWeapon 13:$B143 sets ObjTypeParam+2 = 1, and ThrowAxe sets
  type 0. The ObjScriptStep = 1 that WeaponHitsObject writes disables further hits in CheckObjectCollisions (that check needs step 0), so on a
  survived hit the weapon flies on without damaging anything more.
- (a) Bank 4 screen-map pointer 3 ($91EA): the 12 bytes there have values <= $10, which fits a 12-screen map using screen set 0.
  Pointer 4 ($91C5) is a single $00. Bank 5 lone bytes $9669 = $04 and $9680 = $0B have the shape of one-screen maps. No area
  record selects any of them. Reading: leftover maps in the normal format. Unused is not claimed. A read-watch cannot prove
  non-use, so none was run.

## Ready leads
- None for disassembly. Commentary-only lead **L-018** (low): put the (a)/(b)/(c) wording into the notes at 8:$9FEB,
  11:$ACFB WeaponHitsObject (@ProjectileTypeOneHit), 4:$91AD and 5:$9639. This is for the coordinator's final editorial audit,
  not a full cycle.

## Deferred / rejected avenues
- L-001 orphans: there is still no producer. Per r003-a ramexec.txt, no word or immediate pair and no RAM vector exists.
  All scenarios S1-S13, including the ending, are visited, so there's no new mode to trace.
- L-004 (bank 6-9 formats): already Data. It's semantic only and has no code/data question. End proofs for each table would
  need consumer-by-consumer work with zero structural gain.
- Q3/Q4 (stage-skip type identities, area names): cosmetic. Left optional for the editorial audit, as in round 4.
- Gameplay: all 13 milestones are visited, including the ending and credits. Nothing in later levels is still unvisited.

## Rejection review (residual 2 bytes; reuses analysis/handoffs/round-003-redirect.md and round-004-redirect.md)
- Claim: 15:$F65E and 15:$FFDC are each a lone `$60`, either RTS code or a data byte.
- Decisive primary artifacts:
  - input/game.nes contexts `a9 04 85 71 60|60|18 6d ...` and `4c 70 e2 60|60|ff ff ff "ADVENTUREISLAND3"`;
  - r001-a A1-A4 (no word or immediate-pair refs; only the RTS dummy read);
  - r002-a idxscan.txt (no indexed window or idiom twin);
  - r003-a ramexec.txt (no RAM or SMC code, split tables or RTS-trick tables);
  - new this round: r005-a checks.txt §3 (no relative-branch byte pair in bank 15 targets either byte).
- What these rule out: any consumer-backed data role, any static, computed or branch entry, and fill or alignment roles
  (the fill value is $FF).
- Independent constraints considered together: layout (emitted before the fill), checksum (holds for any value), the
  cross-bank null-RTS template (already satisfied by $FFDB), and the $F6D3 twin with a single RTS. These do not discriminate
  `rts` from `.db $60`.
- Inferred prerequisites: none beyond the ones above. None of the rejections needs a caller or trace that the policy
  doesn't require. The rejection rests on there being no structure at all, and evidence-policy.md says a lone unreferenced
  return opcode is insufficient.
- Consistency: this matches the accepted standard. Generic data needs visibly non-code content, which these bytes don't have.
  Code needs some entry or contract, and there is none.
- Remaining reason: no ROM producer can reference these bytes, so no static or runtime test can discriminate. Both bytes stay
  unknown.

## Recommendation
- **Terminal incomplete** at 262158/262160 (100.00% rounded; 2 unknown bytes as above).
- There are no structural or classification leads. For the final acceptance step (editorial audit), apply L-018 plus the
  optional Q3/Q4 wording.
- Disk: 24 GiB free (59% used); traces/scratch 61 MB; r005-a is about 10 KB.
