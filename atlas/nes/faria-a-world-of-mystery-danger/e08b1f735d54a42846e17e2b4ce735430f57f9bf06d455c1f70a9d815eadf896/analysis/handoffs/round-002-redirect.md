# Round 2 redirect handoff

Status: complete (attempt analysis/redirect/r002-a). Another disassembly/commentary cycle is warranted: one ready
classification proposal (L-012, 5 bytes = the entire unknown complement) plus commentary corrections (L-013).

## Scope
Commentary round-2 questions (1) lone $60 bytes, (2) runtime kill/boss confirmation, (3) fragment reachability;
leads L-010 (P6 part) and L-011 (progression: weapon, bosses, ending). Prior attempt r001-a and its handoff untouched.

## Checkpoint
pass-002 (maps/pass-002.json == maps/current.json, analysis/state.json; 262155/262160 classified), commentary
game.asm sha d2a9f5cf. input/game.nes, map, state, source and configured binary unchanged. Research/lead records only.
Unknown complement (exact, unchanged): phys 0x0C555, 0x0DF1A, 0x18010, 0x194DA, 0x1D1CA (1 byte each, value $60).

## Findings (details analysis/redirect/r002-a/notes.md)
1. Lone $60 bytes. The round-1/round-2 rejection rested on deadrts.py's "0 calibrating instances", which searched only
   inside Code regions - circular, since an unreferenced barrier+RTS is exactly what stays unknown. Corrected
   calibration + independent constraints: barrier->$60 occurs 32x beside classified code, 28 of them reachable shared
   returns (tail_idiom.out); 21/22 small embedded Data blocks have a consumer operand, the five bytes have none
   (embedded_data_refs.out); ROM filler is $FF/$00/$FE with no $60 runs and no alignment; no RTS-trick word (T-1),
   jump table, immediate pair or far-call entry targets them (lone_rts.out). Ending trace: CPU parks at $94C7, the
   JMP-self before $94CA. -> propose Static code, reachability not claimed.
2. Runtime (artificial scenarios, natural-input combat): weapon/armour shop = conversation script $10 (selector
   ScriptId $56 at ConversationScene $8073); bought/equipped IRON S, CHAIN A, WOOD SD. Forced random battle kill:
   AwardEnemyExperience + LevelUpCheck (entry/cap exit) observed. Bosses $F0, $F2 defeated (BossDefeatSequence,
   GameFlags1 bits 0/2, top door opens, full heal); final boss $F6 defeated via RunScript $E1 branch
   (BossSpiralEntrance, then the King's conversation). 2651 Static-only opcode starts observed, 0 in data/unknown.
3. Ending found: RunScript $E0 (start-town elder) final stage -> ScriptedTownWalk -> SceneSlideshow ($9225) ->
   credits -> "The End" (infinite JMP $94C7). Flags from game-supported cheat name A; selector $56=$E0 artificial.
   EndingSequence (far $6C) is the title/opening scroll, not the ending (commentary correction).
4. Tower data contract: RecordPtr = PtrTable96[TowerIndex]; 9-byte header, $C0-byte floors (64x2 room bytes + 64
   enemy-type bytes). Boss rooms: t0 f1 r13 $F0, t1 f2 r12 $F1, t2 f2 r15 $F2, t3 f3 r6 $F4, t4 f0 r11 $F3.
5. Fragments (question 3): none of the 16 P5 fragments nor the 5 lone bytes executed in any r001/r002 trace.

## Leads
Consumed: L-010 (P6 superseded by L-012), L-011. Produced: L-012 (ready), L-013 (info/commentary). Pass recorded in
analysis/leads.json; scenarios S4d/S5/S6/S7 updated, S8 added.

## Ready proposals for disassembly (analysis/redirect/r002-a/proposals.json R2-P1 / L-012)
Code, Static, 1 byte each, reachability not claimed:
- [0x0C555,0x0C556) bank 3 $8545 (8K 6,7,14,15) after StairsStepAnim RTS
- [0x0DF1A,0x0DF1B) bank 3 $9F0A (8K 6,7,14,15) after AnimateDoorRight JMP
- [0x194DA,0x194DB) bank 6 $94CA (8K 12,13,14,15) after SceneSlideshow JMP-self
- [0x1D1CA,0x1D1CB) fixed bank 7 $D1BA after UploadPalette JMP (inside the routine, before UploadPalette_Skip3)
- [0x18010,0x18011) bank 6 $8000 (8K 12,13,14,15) - weaker (no preceding barrier; bank-start null-RTS reading);
  reviewer may decide it separately.
Verification recipe: rerun lone_rts.py / tail_idiom.py / embedded_data_refs.py (read-only, seconds), annotate,
generate + verify byte-identical. Expected: 262160/262160 if all accepted.
Commentary (L-013): SceneSlideshow = ending; EndingSequence = opening scroll; script-id table roles; tower layout;
BossDefeatSequence $F6 path observed; $F5 sword immunity observed.

## Unresolved questions
- Natural reachability of the 5 RTS bytes and 16 fragments (none observed; static classification does not need it).
- GameFlags1 bit 1/bit 4 dual meaning (needs $F1/$F4 victories). ZpContext-vs-PalettePtr write in BossDefeatSequence
  (no visible defect in $F0/$F2/$F6 victories; not measured).
- Location of the start town's real weapon-shop door and the elder's door (selectors were patched instead).

## Deferred work (reasons)
- $F1 boss: room-patch entry leaves BattleMain looping BossIntroSequence (A never reaches $8605); needs the natural
  tower-1 route with keys (WRAM inventory/flags; TK-004) - diminishing returns.
- $F4: its dialogue drops the player to floor 2 (dark room, Light item needed); $F3: tower 4 entry needs GameFlags1
  bit 5 (WRAM, not patchable); $F5: immune to the sword unless GameFlags2 bit 5 and shots (observed 1800 frames).
- None of these affects classification (no unknown bytes depend on them).

## Rejection review (compact; for the coordinator - not terminal)
- Claim "lone $60 = unreachable RTS code": decisive prior evidence was a reference search (rules out direct
  references only) plus a circular calibration (corrected above). Independent constraints now combined: consumer
  absence vs 21/22 calibration, filler values, idiom frequency, absence of indirect/RTS-trick tables. Strongest
  competing reading: 1-byte data/filler - has no reader, wrong filler value, no alignment. Result: supported proposal
  (L-012); 0x18010 flagged weaker for separate review. If the reviewer rejects 0x18010, the specific remaining reason
  is the lack of a barrier-tail context; no further runtime test can discriminate a never-executed byte.

## Toolkit findings
None new. TK-004 (WRAM not debugger-writable) remained the main obstacle; worked around with internal-RAM selectors
($56 ScriptId, $85 encounter chance, $B7/$B8 floor/room, $C1/$C2 cell) and one PC edit with an understood contract.
