# Handoff: round 3 disassembly

ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Checkpoint generated/pass-003 is byte-identical ([report](pass-003-verification.json)). Lead L14 is applied. Compared with pass-002, 55 of 2642 regions changed:
10 labels (nine of them also in their evidence) and the evidence alone of 45. No boundary, kind or provenance changed.
Full list by physical range: [pass-003-changes.json](pass-003-changes.json).

## Names to use in the commentary

Objects. The map label and the constant use the same words.

| Id | Old constant | New constant | Old map labels | New map labels |
|---|---|---|---|---|
| 1F | OBJ_CROW_FAST | OBJ_CROW_LOW_WAVE | B2_ObjDef_1F_CrowFast, B7_Script_1F_CrowFast | B2_ObjDef_1F_CrowLowWave, B7_Script_1F_CrowLowWave |
| 21 | OBJ_NAUTILUS_SLOW | OBJ_NAUTILUS_BOBBING | B2_ObjDef_21_NautilusSlow, B7_Script_21_NautilusSlow | B2_ObjDef_21_NautilusBobbing, B7_Script_21_NautilusBobbing |
| 24 | OBJ_CLOUD_DRIFTING | OBJ_CLOUD_BOBBING | B2_ObjDef_24_CloudDrifting, B7_Script_24_CloudDrifting | B2_ObjDef_24_CloudBobbing, B7_Script_24_CloudBobbing |
| 2C | OBJ_BAT_SLOW | OBJ_BAT_HOVERING | B2_ObjDef_2C_BatSlow, B7_Script_2C_BatSlow | B2_ObjDef_2C_BatHovering, B7_Script_2C_BatHovering |
| 20 | OBJ_CROW | unchanged | B2_ObjDef_20_Crow, B7_Script_20_Crow | unchanged, only the description was wrong |
| 50 | OBJ_FAIRY | unchanged | B2_ObjDef_50_Fairy, B7_Script_50_Fairy | unchanged, only the description was wrong |

Bubble path. The second column is the name in commentary/source.

| Address | Old source name | New source name | Old map label | New map label |
|---|---|---|---|---|
| C:AE15 | CatchCircle | CatchZigzag | BC_CircleDeltas | BC_CatchZigzag |
| D:AC69 | StepTrappedCircle | StepTrappedZigzag | BD_StepTrappedCircle | BD_StepTrappedZigzag |
| D:ACAA | TrappedCircle | TrappedZigzag | none, inside BD_TrappedFrames (D:ACA8) | none |
| C:ADA9 local label | @circle | @zigzag | none | none |

Optional: the source name UnreadSwimDeltas (D:B0C2) suggests a swimming curve, which D15 refutes. UnreadDeltas would match the map label BD_UnreadDeltas.

## Evidence checked in the ROM

scripts/review2.py (check_motion) asserts the script bytes, path heights and tables below each time the map is built.
The fairy's 16 and 32 pixel offset comes from the code of FollowPlayer and the r2-review run.

| Item | ROM | Meaning |
|---|---|---|
| 1F | FollowPath 1, MoveForward 1, FollowPath 1, MoveForward 0; 160 passes, then 80 without movement | wave 44 pixels high, one pixel every other frame |
| 20 | the same with path 2; 224 passes, then 112 | wave 76 pixels high, same speed |
| 21, 2C | FollowPath 3, MoveForward 0 | 34 pixels up and down, x does not change |
| 24 | FollowPath 2, MoveForward 0 | 76 pixels up and down, x does not change |
| 50 | 16 turns of 8, then opcode 38 (FairyCompanion) | one turn, then a fixed place beside the player |
| C:AE15, D:ACAA | (1,-1)(-1,0)(1,1)(-1,0)(1,1)(-1,0)(1,-1)(-1,0), identical | zigzag; bubble 4 x 8 pixels in 64 frames, trapped player 8 x 16 in 128 |
| D:B0D1-B110 | equal to C:BE07-BE46 | copy of MotionPath0 without its length byte (D15) |

Other evidence changes: jump apex table, entries 9 to 1 are read (D16); object 55 now has high confidence, since its land form is in
redirect/r2-review/captures/elasmosaurus_land.png (D14); spawn lists and the shared defeat scripts repeat the new names.
D07-D13, D17 and D18 contradict no evidence text in the map. They concern the commentary only.

## Notes

- analysis/redirect/r1-semantics/objects.json still has the old names, as a historical record. The corrections are OBJ_FIX in scripts/review2.py.
  Commentary tools that read objects.json need the table above.
- Commentary still has to apply L12 (D01-D18) and these names. The commentary was not changed here.
- Seen after the checkpoint and left unchanged: 6B LavaBallSlow (OBJ_LAVA_BALL_SLOW) moves exactly as fast as 4E LavaBall. Only its hidden pause is longer,
  90 instead of 10 wait steps per cycle. "Slow" is loose here, but the source description ("longer pause") is right. A rename (LavaBallLongPause) is optional.
- No new runtime work. Open questions are the same as in [handoff-r2-redirect.md](handoff-r2-redirect.md). No toolkit issues found ([toolkit-issues.md](toolkit-issues.md)).
