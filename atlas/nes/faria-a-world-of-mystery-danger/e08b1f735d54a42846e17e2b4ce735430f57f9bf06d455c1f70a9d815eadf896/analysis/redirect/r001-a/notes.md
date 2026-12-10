# Redirect attempt r001-a (round 1) - results

Input checkpoint: pass-001 (maps/pass-001.json, analysis/state.json), commentary game.asm sha 3f613e14...
Attempt started by an interrupted worker (scripts at.sh, dis.py, emu.py, kill.py, owrows.py, verify_code.py,
walk_battle.py, xref.py; no records). Resumed by a second worker in the same directory; nothing replayed except
the static scripts (cheap) to recover the frontier.

## Scripts (all read-only on ROM/map)
- xref.py: linear decode of Code regions, references into unknown ranges.
- gapcheck.py: per unknown range neighbours, exact-decode test, control-flow target kinds.
- verify_code.py: bank-aware recursive descent from proposed entries (shows overlap with current kinds).
- owrows.py: decodes the 128 overworld RLE rows (DecodeOverworldStrip format) -> contiguity/extent proof.
- proposals.py -> proposals.json: every proposal with exact physical range [start,end), kind, context, rationale,
  confidence; checks coverage of the unknown complement (1522/1522 covered; 5 bytes only by weak group P6).
- deadrts.py: calibration of the lone-RTS idiom in classified code (0 instances; does not support P6).
- covhits.py / covsum.py: trace-coverage queries; cov_cave0.json = observed opcode offsets of the cave visit.
- kill.py/kill2.py/kill3.py: battle kill attempts; cavewalk.py: bounded segment input; typename.py: name entry.

## Static findings
1. Bank 4 $ACE9-$AFB0 and $BE62-$BF1C are code (bank 4). Bank-context proof: AwardEnemyExperience ($FC2A,
   fixed) has exactly one reference in PRG (JSR at bank-4 $B848, phys 0x13858, inside EnemyHitCheck), is not
   a far-call target, contains no bank switch before JSR $ACE9 / JSR $BE62. Descent is exact; the routines
   consume bank-4 tables ($ACCD boss palettes, $AFB1 sprite tiles, $AFD9 palette cycle, $B279 explosion
   script, $BF1D/$BF3A/$BF57 level tables) and call bank-4 $950D/$8A46. 126 bytes currently typed Data inside
   these routines ($AD39+16, $AE99+83, $AFA3+14, $BE7C+10, $BF1A+3) must become code.
   Semantics: $ACE9 boss defeat (explosion animation, GameFlags1 bit per boss $F0-$F4, $695D bit7 for $F5,
   $695E bit0 for $F7, special handling $F4/$F6); $BE62 level-up loop (cap level $1D, ExpNextLevel += 25% + $1F,
   last level sets 99999).
2. Bank 0 $8000-$9D12 = 128 RLE overworld rows, each exactly 128 cells, contiguous, ending at $9D13.
3. Bank 0 $9FBE-$BFEF = text structures with exact computed boundaries (see proposals.json P3).
4. $CE8C gap = EncounterRecords tail + EnemyFormations head; formations end exactly at NMI $CF35 (max offset
   160+7). $E3B7 gap = NoteLengthTableB block 2. $B645 (bank 2) and $AA1A (bank 5) are indexed tables.
5. 16 code-bounded fragments (P5, 207 bytes) decode exactly between a barrier and a code start with sibling
   idioms; unreferenced (reachability not claimed). 5 lone $60 bytes (P6) remain materially ambiguous.
6. L-003: no `LDA #$75/#$76 ; JSR $C075` anywhere in PRG; far entries 117/118 have no immediate caller. Stays data.

## Runtime findings (artificial where marked)
- Battle kill attempts (kill.py, kill2.py, kill3.py) never reached AwardEnemyExperience: the player has no
  weapon (EquipWeapon $FE -> sword swing disabled at BattleMain $8618; CheckSwordHits $9912+ never runs), and
  emulator.memory.write only accepts internal RAM $0000-$07FF (docs/nes.md), so WRAM equipment/HP cannot be
  patched. kill2's WRAM write failed with "debug writes require internal RAM backing range 0..2048".
  Missing prerequisite for a runtime confirmation: a weapon bought in a shop (normal input), then any kill.
- Cave (S4a, artificial): from snap_overworld1, release buttons, write CellX/CellY ($C1/$C2) = (50,107) while
  'left' was still held (lands on 49,107), hold up -> steps onto cave entrance 0 (49,106) facing up ->
  CheckCaveEntrance -> CaveMain (bank 1). Snapshot analysis/snapshots/snap_cave0_artificial.json (frame 7808).
  Traced 490 frames of walking: 1484 ROM opcode starts, 781 of them in Static-only code (644 bank 1, 137 bank 7),
  0 in data/unknown (cov_cave0.json).
- Tower 0 (S4b, artificial): from snap_overworld1, 20 frames no input, write $C1/$C2 = (100,71), hold up 20 ->
  landmark 0 cell (100,70) -> FieldEnterLandmark -> TowerMain; game runs the bank-4 action engine (FormationId
  $FE), player moves. Snapshot snap_tower0_artificial.json (frame 7786). 170 traced frames: 1804 opcode starts,
  118 newly observed Static bank-4 starts, 0 in data/unknown.
- Commentary correction (verified by trace): TestLandmarkFlag sets EncounterStarted=1 when the landmark's flag
  bit is CLEAR ($8330 BEQ -> $8335 INC $BE). The tower opens while its GameFlags1 bit is clear; the boss-defeat
  routine ($AEA2..) sets the bit, sealing the tower. Commentary currently states the opposite.
- Cheat names (game-supported input, not debugger edits): name e1 ea e0 e5 ea e3 (grid cells (4,0)(2,1)(3,0)
  (8,0)(2,1)(6,0)) -> CheckCheatNameA sets $695B-$695F = $FF (all towers sealed/bosses marked).
  Name e3 c3 d1 e3 c3 d1 ((6,0)(0,3)(3,4)x2) -> CheckCheatNameB: attack 100, HP 250/250, level 29, gold 34463
  ($FA..), but no weapon. Routes: emulator.start; act.py 'w600 start:4 w60 down:3 w10 a:3 w60 a:3 w90 w30
  right:3 w6'; typename.py '<tiles>'; act.py 'a:3 w300 a:3 w100 start:3 w150 a:3 w150' + ~115 x 'a:3 w40'
  -> town ~frame 7150-7780; cavewalk.py down:50 left:150 -> overworld. Snapshots snap_cheatA_overworld.json,
  snap_cheatB_overworld.json.
