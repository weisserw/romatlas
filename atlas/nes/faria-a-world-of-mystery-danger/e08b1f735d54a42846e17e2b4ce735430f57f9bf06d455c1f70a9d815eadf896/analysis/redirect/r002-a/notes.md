# Redirect attempt r002-a (round 2) - notes

Input checkpoint: pass-002 (maps/pass-002.json == maps/current.json, analysis/state.json, 262155/262160 classified),
commentary game.asm sha d2a9f5cf. ROM, map, state, source and configured binary unchanged (research records only).
Runtime: configured binary via `run.py serve` behind tools/daemon.py; two independent daemons
(RA_SOCK=/tmp/ra_r002.sock and /tmp/ra_r002b.sock). All RAM edits are internal RAM ($0000-$07FF) or PC; every
scenario below that used one is ARTIFICIAL. Kills/fights use natural controller input (hunt.py) unless stated.

## Scripts (this directory)
- drv.py: rpc helpers (mem/poke/until_pc/until_mem/wram).
- lone_rts.py (+ .out): reference/RTS-trick/immediate-pair/operand-window/filler/bank-start checks for the 5 lone $60.
- tail_idiom.py (+ .out): barrier -> $60 idiom calibration over classified code.
- embedded_data_refs.py (+ .out): consumer-operand calibration for small Data blocks between Code.
- routine_tails.py (+ .out): routine-tail statistics in game.asm.
- hunt.py: natural-input enemy chase (+ A when close); waits for the formation to spawn.
- boss_room.py: tower landmark teleport + TowerFloor/RoomArg patch at the first LoadRoomRecord.
- fight.py: traced fight -> cov_<name>.json; pin_boss.py: artificial boss position pin (F1 diagnosis only).
- covhits.py / covnames.py: coverage queries (range hits / covered routine names).
- cov_boss0.json, cov_bossF2.json, cov_ending.json (+ others written by fight.py): observed ROM opcode offsets.
- shots/: selected frames (shop list, equip screen, battle, boss F0 room/after, ending text, slideshow, credits, The End).

## 1. Five lone $60 bytes (commentary question 1; L-010 P6 reopened with new evidence)
Prior decision (r001-a P6 / round-2 disassembly): left unknown; decisive evidence = no direct reference; reason =
"single byte has no internal structure; deadrts.py found 0 calibrating instances". That calibration was circular
(it only searched inside Code regions, where an unreferenced barrier+RTS would never have been classified).
New, independent constraints (all static, pass-002 map):
1. RTS-trick / pointer search: no word T or T-1 for $8545/$9F0A/$8000/$94CA/$D1BA in a plausible table; hits are
   mid-instruction coincidences (`A9 44 85 8A` at $C334), music data, tower room data. No immediate lo/hi pair
   loads of T/T-1 except generic $8000 bases (PPU/data). Far-call table (split lo/hi/bank, 122 entries): lowest
   bank-6 target $8001; no entry for any of the five. Only computed jumps: FarCall `jmp (FarCallTarget)` and the
   sound jump table at $E3C9 (targets checked). -> no RTS-trick/jump-table consumer exists.
2. Data-consumer calibration: 21/22 small (<=8 byte) Data blocks embedded between Code have an absolute/indexed
   operand pointing into them; the five $60 bytes have none in a 255-byte base window.
3. Filler calibration: uniform runs in Data are $FF (1456 bytes), $00 (929), $FE (339) ...; no $60 runs; next code
   starts are not aligned.
4. Idiom calibration (tail_idiom.out): barrier followed directly by a $60 occurs 32 times next to classified code;
   28 are branch targets (shared return after a tail JMP/RTS, e.g. CheckSpecialCell_Return1, NameEntry_Return1,
   IncMapPtrB_Return1, BossAiPatternB_Return1) and 4 are exactly the unknown bytes (JMP x2, JMP-self x1, RTS x1).
5. Runtime: the ending trace parks the CPU forever in SceneSlideshow_Loop12 (`jmp $94C7`) - the $94CA byte follows
   this terminal loop (observed "The End" state at frame 18563).
Conclusion: four bytes (0x0C555, 0x0DF1A, 0x194DA, 0x1D1CA) are best explained as unreachable source-level RTS
instructions (Static code, reachability not claimed). Bank 6 $8000 (0x18010) lacks the barrier idiom; supported
only by (2), (3), the far-table bound and RTS forming a complete null routine before the first far entry - weaker,
packaged separately in the proposal (proposals.json R2-P1, field "weaker").

## 2. Weapon, kills, LevelUpCheck (L-011, S4d)
- Weapon shop door still unknown, but the shop SELECTOR was resolved: conversation scripts are indexed by ScriptId
  ($56) -> ConvScriptId ($20) -> ScriptPtrLo/Hi ($B3DE/$B3F6, bank 5). Script $10 = weapon/armour shop (record
  0x1755D: KNIFE 30, DIRK 150, IRON S 400, WOOD B 120, TUNIC 10, PELT A 80, CHAIN A 480, WOOD SD 120, 30 ARROWS 30).
  Scripts $00-$02 item shops (type 1), $03-$0A magic (type 3), $0B-$0F pharmacy/sell (type 2), $10-$16 weapon
  shops (type 0, one per town), $17 type 4.
- Recipe (artificial selector): import snap_cheatB_overworld; act 'hold:right w40 rel:right w120' and
  'hold:right w40 rel:right hold:right w33 rel:right hold:up w70 rel:up'; hold up; run_until PC=$8073 with 8K bank
  10 at $8000 (ConversationScene entry, frame 8324, ScriptId=$19 inn); write $56=$10; release; A -> BUY list.
  Bought IRON S, CHAIN A, WOOD SD with normal input; START -> menu EQUIP (grid: down,right,A); slot A, down, A per
  slot (presses need >=8 frames hold + 30 frames gap). Result EquipWeapon/Slot1/2/Shield = $00/$FE/$02/$04.
  Snapshot analysis/snapshots/snap_equipped_town_artificial.json; overworld: snap_ow_equipped_artificial.json.
- Random encounters never occur at level 29 (RollEncounter: chance = base - 8*(level-bias), floored 0). Forced one:
  hold up, run_until PC=$C4E7 (CMP Tmp85), write $85=$FF -> battle (frame 11142). hunt.py killed both enemies
  (natural input). Trace: AwardEnemyExperience x2, LevelUpCheck $BE62 entry + level-cap exit (0x13E72..0x13E89,
  0x13F2A..0x13F2C, 14 opcode starts, 2 hits each); battle returned to the overworld.
  Observed in an artificial scenario; LevelUpCheck's level-up loop body was not exercised (level 29 = cap). Durable record: the same
  entry/exit offsets appear in cov_bossF2.json (boss kill also passes AwardEnemyExperience -> LevelUpCheck).

## 3. Bosses (S5) - tower data contract
Tower data (bank 6): RecordPtr from PtrTable96Lo/Hi[TowerIndex] = $B308,$B511,$B80F,$BBCB,$BADA; header 9 bytes
(byte 0 kept in TowerHeaderByte), then $C0-byte floor blocks: 64 rooms x 2 bytes + 64 enemy-type bytes (+$80).
Boss rooms by enemy-type byte: tower0 floor1 room13 $F0; tower1 floor2 room12 $F1; tower2 floor2 room15 $F2;
tower3 floor3 room6 $F4; tower4 floor0 room11 $F3 (others listed by boss_room scan are beyond header floor count or
non-boss $FA/$FB). Landmark approach cells (write $C1/$C2, hold up): tower0 (100,71), tower1 (6,96), tower2 (121,3),
tower3 (61,61); tower4 (123,74) needs GameFlags1 bit 5 (WRAM, not patchable).
Recipe: boss_room.py <cx> <cy> <floor> <room> (stops at LoadRoomRecord $92F6 bank 3, patches $B7/$B8).
- $F0 (tower 0): DEFEATED with natural input (548 frames). BossDefeatSequence observed (247 opcode starts in
  0x12CF9-0x12FC0), GameFlags1 bit 0 set, top door opened (OpenDoorTop), full heal. cov_boss0.json:
  3426 opcode starts, 1204 in Static-only code, 0 in data/unknown. Snapshot snap_boss0_room_artificial.json.
- $F2 (tower 2): DEFEATED (572 frames), GameFlags1 bit 2 set; BossDefeatSequence 263 opcode starts; cov_bossF2.json
  3940 opcode starts, 1413 Static-only, 0 data/unknown.
- $F1 (tower 1): not defeated. 1500 frames: BattleMain's input/swing code ($8605) never runs; covnames shows
  BossIntroSequence (bank 7 $FB04) + PlayerUpdate_Alt loop running continuously (player drawn as a ball, A has no
  effect, ObjHP stays 210). Probably the room-patch entry skipped a precondition of this boss's intro (unresolved).
- $F4 (tower 3 floor 3 room 6): entering shows "Welcome to the Final Tower! I have ..." then the player is moved to
  floor 2 room 6 (dark room, FormationId $FE) - the boss cannot be fought from this artificial entry.
- $F5 / $F6: section 5.

## 4. Ending (S6) - FOUND
Trigger: RunScript ($89E6 bank 6) story script $E0 (starting-town elder) final stage RunScript_Skip7: messages
$12-$14 -> far ScriptedTownWalk -> far SceneSlideshow ($9225) which ends in `jmp $94C7` forever ("The End").
Conditions: GameFlags1 bits 6,0,7,4 + GameFlags2 bit 3 + GameFlags3 bit 4 - all satisfied by the game-supported
cheat name A ($695B-$695F = $FF; $695E = $FB observed).
Recipe: import snap_cheatA_overworld; act 'hold:right w40 rel:right w120' + inn route; hold up; run_until PC=$89E6
(8K bank 12 at $8000; ScriptId=$19); write $56=$E0 (artificial selector; the elder's door was not located);
then press A every ~110 frames: ending dialogue (frames ~7800-9800), scripted town walk with the fairy
(~9800-11300), slideshow from frame 11763, credits ("SCENARIO MASARU TAKEUCHI" ...), "The End" book page with
the CPU parked at $94C7 by frame 18563. Snapshots snap_ending_slideshow_artificial.json (slideshow start) and
snap_ending_theend_artificial.json. cov_ending.json: frames 11763-12563 traced, 1127 opcode starts (267 Static-only,
0 data/unknown), ScrollRowAddr ($194DB) observed.
EndingSequence (far $6C, bank 3 $BCE9) is NOT the ending; it is called only by FileSelectMain (title/opening scroll)
- commentary should say so; SceneSlideshow is the ending/credits (commentary says "not reached in play" - now reached
in an artificial-selector scenario).

## 5. Final boss $F6 and cave guardian $F5
- $F6 (final boss): RunScript script $E1 branch needs GameFlags2 bit 4 set and GameFlags3 bit 4 clear (no cheat
  name gives that). Artificial entry with an understood contract: import snap_equipped_town_artificial; hold up
  (inn door); run_until PC=$89E6 (RunScript entry, 8K bank 12; stack $F3); write $56=$E1; registers.set pc=$8B01
  (the `ldx #$18` that starts the $F6 branch after its flag tests - same routine, same stack depth); A presses
  through messages $18-$1A (green-haired sorceress: "...They have been defeated by mere mortals!") -> battle
  FormationId $F6 in the throne room (snapshot snap_bossF6_artificial.json, frame ~11972). hunt.py (natural input)
  brought the boss from HP 245 to 55, after which BossDefeatSequence ran (247 opcode starts; F6-only offsets
  0x12ED6-0x12F22 = the $F6 frame-pointer/BossSpiralEntrance branch), BossSpiralEntrance executed (6 opcode starts at
  0x1ACCC+), FormationId became $02 and the story continued in bank 5 with the King's conversation ("Oh, you are
  safe! I never thought ..."). cov_bossF6.json: 5029 opcode starts, 1234 Static-only, 0 data/unknown.
- $F5 (cave guardian): cave entrance 0 from snap_ow_equipped_artificial ((49,107) + hold up), then CellX/CellY :=
  ($27,$0F) and hold left -> CheckFixedBattleCell ($91BB bank 1) -> battle $F5 (natural fixed-battle entry, artificial
  position). 1800 frames of hunt.py: boss HP stays 240 while the player loses HP - consistent with EnemyHitCheck:
  $F5 is hurt only by shots (HitBonusPtr $0B) once GameFlags2 bit 5 is set. Not defeatable with this save (WRAM flag).

## 6. Coverage summary and the 16 fragments (commentary question 3)
Union of r002-a traces: 6694 ROM opcode starts, 2651 of them inside Static-only code regions (2649 not seen in the
round-1 cave trace), 0 in data or unknown bytes (static_observed_union.json). None of the 16 unreferenced fragments
(P5) and none of the five lone $60 bytes was executed in any trace (r001 cave + r002 battle/boss/ending traces).
This is consistent with them being unreachable; it does not prove it.

## 7. Not done / deferred
- $F1 boss: room-patch entry leaves BattleMain in BossIntroSequence; needs natural approach through tower 1 floors
  (keys/locked doors; WRAM state) - deferred, diminishing returns.
- $F3 (tower 4): needs GameFlags1 bit 5 (WRAM) to enter; not attempted.
- $F4: the boss dialogue moves the player down a floor into a dark room; needs a light item and natural approach.
- GameFlags1 bit 1/bit 4 dual readings (HP regeneration / ward vs bosses $F1/$F4): needs $F1/$F4 victories.
- BossDefeatSequence writing $7122 into ZpContext instead of PalettePtr: no visible palette defect was noticed in the
  $F0/$F2/$F6 victory frames (not specifically measured).
