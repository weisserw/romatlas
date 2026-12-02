# Commentary progress

Prepared verified baseline from checkpoint pass-001 (maps/current.json identical to
maps/pass-001.json, sha256 e5f45237...5705). All semantic review entries started pending.

## Round 1 commentary pass (2026-12-02)

Scope: ALL classified source - PRG $C000-$FFFF (code 11311 bytes, data/text/padding),
header and CHR notes. No unknown regions exist.

Method: source/game.asm was produced once from the frozen before/game.asm by the
local annotation applier in tools/ (apply.py + tools/ann/*.txt: equates, labels,
operand overrides, block/inline comments, data labels, .word tables). Operand
symbol substitution only rewrites operands; every batch was rebuilt with ca65/ld65
and compared byte-for-byte. From now on source/game.asm is the maintained source;
tools/ is a record of how it was made (build.sh paths point at a removed /tmp dir).

Result:
- 414 global routine/table/fragment labels (every jsr/jmp target named) and 425 local
  branch labels (365 named by role; 60 mechanical @loopN/@skipN by branch direction).
- 223 RAM/hardware/constant equates; no raw a:/z: numeric memory operands remain
  (scratch, video shadows, camera, joypads, RNG,
  game control, per-player arrays, timers, object pages, sound RAM); object record
  fields as OBJ_* constants used in ldy #field operands and absolute addresses
  (e.g. PlayerShip+OBJ_Y).
- Block comments for every meaningful routine and table; data region $C68D-$C982 split
  into 40 named tables/templates; PPU streams $EA0A-$EF48 split into 9 named streams;
  handler, stream-pointer and vector tables emitted as .word with symbols.
- review.json: all 215 scaffold entries reviewed with summaries/source lines; 447 units
  (352 labelled units + 95 continuation units for execution-split code fragments).
  editorial_audit left pending (final acceptance only).

Names/interpretations changed vs phase-1 notes: $3E is a divider for sound $13, not
lives (lives = $54,x); $EE/$E9/$EB/$EC/$ED are slow timers ticked every 11th frame;
OBJ_STATUS 0-4 is a world sector index ($F4 = free).

Verification: python3 /root/romatlas/scripts/commentary.py verify -> ok, byte_identical
true (commentary/verification.json). Reading copy refreshed (reading-after.asm).

Deferred: none for readability scope. See uncertainties.md for unresolved meanings.

## Round 2 commentary pass (2026-12-02) - checkpoint pass-002

Input: maps/current.json == analysis/state.json == pass-002 (sha256 f6602990...cfc7c),
changed from the round-1 baseline (pass-001), so the whole round-1 commentary
directory was moved to analysis/round-1/commentary/ (only copy, preserved intact)
and a fresh baseline was prepared with `commentary.py prepare` (256 regions).

Carry-over: the round-1 annotations (tools/ann, keyed by CPU address = physical
range) were re-applied to the new before/game.asm. The regenerated source differed
from round 1 only in region headers/.org/.reloc lines of the 15 split regions (no
label, comment or operand difference) and rebuilt byte-identical, so every carried
name/comment was re-verified against the same instruction bytes. No region kind or
code/data boundary changed, so no record was invalidated; review credit was carried
by physical containment (every pass-002 region lies inside a reviewed round-1 region)
and units/source lines regenerated (tools/review_round2.py).

Edits (tools/edit_round2.py, ann/25-round2.txt, then direct ann edits):
- All 51 remaining automatic @loopN/@skipN labels named by role (0 left), plus wrong
  round-1 names fixed (SteerObj0540 @storeVY -> @storeVX, AimAxis @negative ->
  @positive, MutantMoveUp -> MutantDriftRight, SpawnAtRandomHeight ->
  SpawnAwayFromShip, MusicUpdate @stop -> @song0Reset, etc.).
- Sound driver: every effect routine renamed and described by sound number and
  requester (SfxWarp, SfxEnemyHit, SfxMaterialize, SfxAbduct, Sfx*Shot, Sq2Reward,
  Sq2ShipHit, Sq2Laser, NoiseExplosion, NoiseBomb, NoiseHumanoidLost, NoiseTurn,
  NoiseHum); full sound-number table at PlaySound; sound RAM renamed (Pulse2Sfx*,
  NoiseSfx*). Music: song 0 = game-start tune (correction), voice routines commented.
- Enemy movement helpers explained per routine: SteerSidePair/SteerRecordTowardShip,
  SteerObj05E0Pair/SteerPairRecord, SteerObj0540, MoveFiringEnemies, MoveWanderers/
  AccelerateField, EnemyFire, AimAtShip/AimAxis, RetargetRecords, LanderPickup,
  enemy-kind overview at UpdateEnemyKinds, mutant helpers; velocity and tier tables.
- Comment corrections: SpawnSpecials (specials appear once WaveClock drops BELOW the
  tier time), ShipThrust (1/8 steps, not 1/32 and 1/16), StartMaterializeIfNoLive
  (reached fallback, not static-only), RetargetRecords (offset only when random byte
  is extreme), Scanner groups, SubtractPoints/ScoreAreaSwap/queue reachability.
- L6: header text, $C00A extent, $A1 invariant, $F90A-$F919 16 bytes, wave-end
  confirmation, no ending, Lives, Obj0540 tentative saucer, demo-vs-game wording.
- 19 Var names given roles; unused equates Var_A8/Var_AE removed; 23 record-field
  operands symbolised (#OBJ_*).

Result: 8512 lines; 414 global labels, 425 local labels (0 automatic); 221 equates.
review.json: 256 scaffold entries reviewed, 523 units; editorial_audit pending.
Verification: `commentary.py verify` ok, byte_identical true; reading copy refreshed
with `commentary.py read`.
Deferred: none in readability scope. Open meanings: see uncertainties.md.
