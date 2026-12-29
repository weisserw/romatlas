# Round 3 disassembly handoff

Status: complete. Input: pass-002. Checkpoint: pass-003, byte_identical true.
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

Only labels, evidence text, six confidence values and two comments changed. All 4,257 regions keep id, bounds, kind, provenance and bank view of pass-002. commentary/ was not touched and no gameplay was run.

## For the commentary worker
Three leads in analysis/leads.json are ready:
- r2-comment-corrections: eleven comments, not started.
- r2-object-names: the map labels are done, the commentary is not. Take the names from the table below.
- r3-side-patrol-cycle (new): the DiverCycle records are the walking cycles of the side patrol guard (type $26). Type $2B never reads them.

The 70 names in the round 2 commentary handoff are now in the map, so only the 115 below differ from the commentary.

These also carry old terms and are not map labels:
- Inner labels: 35 in banks 1, 5, 6 and 7, such as CrateBlockPlayer, SetDiverSpeed, GunnerRecover_restart, FixedGunRecoil_reload and RestartDiverCycle.
- symbols.inc: OBJ_CRATE, OBJ_DIVER, OBJ_DIVER_2, OBJ_DIVER_3, OBJ_ELECTRIC_SWIMMER, OBJ_GUNNER, OBJ_FIXED_GUN, OBJ_ROLLER, OBJ_DARK_ROOM_GUARD, OBJ_LAUNCHER_PANEL, OBJ_BREAKABLE_PANEL_B, OBJ_BREAKABLE_PANEL_C, SND_GUNNER_MOVE, SND_GUNNER_FIRE, SND_ROLLER, rollerSide.
- Comments that say crate, diver, roller, gunner, guard (type $05) or panel, and the remarks in the room object lists.

Keep HoverGunner (type $30, the jet-pack soldier) and Swimmer (type $2C). `python3 analysis/disassembly-r2/structural_state.py OUTPUT.json` still works on the new state.

## Object names
| Type | Name | Reason |
|---|---|---|
| $0E | Rubble | the pictures show broken masonry |
| $1F | FiringStatue | a figure on a pedestal; the code fires at a fixed rhythm |
| $1E | WalkingRobot | two legs, no person visible |
| $09, $0F | LauncherSacks, BreakableSacks | stacks of sacks; $09 leaves a launcher behind |
| $14 | BreakablePanel | not identified, so the old word stays without its suffix |
| shared code of $09, $0F, $14 | BreakableTarget, Breakable... | fits sacks and panel |
| $07 | SlidingBlock | shape and movement only; its role in the story is open |
| $05 | DarkRoomMachine | square body with four corner legs |
| $2B, $33, $34 | DomeCraft | $2B is a dome at the water surface. $33 and $34 share the code, start with another picture, are in no room list and were not seen; the evidence says so |
| $2D | ElectricDomeCraft | same look, electrifies the water during an alarm |
| $2C | Swimmer (kept) | creature or mine is not settled; the name states only what it does |

BreakSacks (1:B85C) also serves the wall launcher when its parameter is not 0. SoundSlidingBlock (sound $3A) is also the step of the cyborg.

## Evidence text
- Lead r2-code-evidence-text holds for all six regions. The caller-less heads have 3, 17, 1, 1, 5 and 4 bytes, and no fetched instruction lies in one. The text now separates head and rest; the confidence is 0.95 for the rest and 0.8, in the text, for the head. The other 12 fragments are unreferenced as a whole and stay as they were.
- 1,713 regions named tables by their round 1 names. They now give the present label with the same address.
- Corrected because later findings contradict them: WatchRoutePoints, ObjectWeaponMask, MetatileRoots, AttributeRoots, SkyDotStart, StateCableCarSetup, Str_ParkPaletteAddress. EmptyObjectList has the result of redirect r2 added, and ten object state tables say what was seen.

## Files in analysis/disassembly-r3
- state-pass-002.json: backup of the input state.
- apply.py: checks without argument, writes with `apply`. It reads the backup.
- label-changes.json: all 185 old and new labels with the reason. text-changes.json: old and new evidence, comment and confidence.
- fragment_heads.py: run from the workspace root to repeat the head count.

## Open
- Listed at the end of analysis/investigation.md. None concerns a kind or boundary.
- generated/scratch was not cleaned: the delete command was refused by the permission system. It holds four disposable files of this pass, about 2 MB: heads.py, cmp.py, s.json, leads.new.

## Labels that differ from the commentary
Physical ranges exclude the end.

| CPU | Physical | Old label | New label |
|---|---|---|---|
| 0:8F00 | 3856..3864 | SoundGunnerMove_FxNoise | SoundWalkingRobotStep_FxNoise |
| 0:8F08 | 3864..3877 | SoundGunnerFire_FxPulse | SoundWalkingRobotFire_FxPulse |
| 0:8F15 | 3877..3886 | SoundGunnerFire_FxNoise | SoundWalkingRobotFire_FxNoise |
| 0:956F | 5503..5513 | SoundRoller_FxPulse | SoundSlidingBlock_FxPulse |
| 0:9579 | 5513..5520 | SoundRoller_FxNoise | SoundSlidingBlock_FxNoise |
| 1:973A | 22346..22354 | RollerStates | SlidingBlockStates |
| 1:9742 | 22354..22420 | RollerInit | SlidingBlockInit |
| 1:9795 | 22437..22443 | RollerStartX | SlidingBlockStartX |
| 1:979B | 22443..22449 | RollerStartY | SlidingBlockStartY |
| 1:97A1 | 22449..22463 | SetRollerPosition | SetSlidingBlockPosition |
| 1:97AF | 22463..22481 | RollerStart | SlidingBlockStart |
| 1:97C1 | 22481..22487 | RollerHeadings | SlidingBlockHeadings |
| 1:97C7 | 22487..22493 | RollerRunTimes | SlidingBlockRunTimes |
| 1:97CD | 22493..22513 | RollerMove | SlidingBlockMove |
| 1:9C85 | 23701..23717 | ElectricSwimmerStates | ElectricDomeCraftStates |
| 1:9C95 | 23717..23735 | ElectricSwimmerHit | ElectricDomeCraftHit |
| 1:9CA7 | 23735..23749 | DiverStates | DomeCraftStates |
| 1:9CB5 | 23749..23788 | DiverInit | DomeCraftInit |
| 1:9CDC | 23788..23794 | StartDiverAttack | StartDomeCraftAttack |
| 1:9CE2 | 23794..23809 | DiverNewLeg | DomeCraftNewLeg |
| 1:9CF1 | 23809..23817 | DiverHeadings | DomeCraftHeadings |
| 1:9CF9 | 23817..23823 | DiverPatrol | DomeCraftPatrol |
| 1:9CFF | 23823..23851 | DiverSwim | DomeCraftCruise |
| 1:9D1B | 23851..23863 | DiverRaiseAlarm | DomeCraftRaiseAlarm |
| 1:9D27 | 23863..23878 | DiverStartAttack | DomeCraftStartAttack |
| 1:9D36 | 23878..23917 | DiverAttack | DomeCraftAttack |
| 1:9D5D | 23917..23925 | ElectricSwimmerStart | ElectricDomeCraftStart |
| 1:9D65 | 23925..23949 | ElectricSwimmerCharge | ElectricDomeCraftCharge |
| 1:9D9B | 23979..23981 | DiverProbeX | DomeCraftProbeX |
| 1:9DA7 | 23991..23999 | DiverLegLengths | DomeCraftLegLengths |
| 1:9DD7 | 24039..24041 | DiverSpeedHigh | DomeCraftSpeedHigh |
| 1:9DD9 | 24041..24043 | DiverSpeedLow | DomeCraftSpeedLow |
| 1:A23F | 25167..25181 | GunnerStates | WalkingRobotStates |
| 1:A24D | 25181..25206 | GunnerInit | WalkingRobotInit |
| 1:A266 | 25206..25226 | GunnerRecover | WalkingRobotRecover |
| 1:A27A | 25226..25269 | GunnerWalk | WalkingRobotWalk |
| 1:A2A5 | 25269..25326 | GunnerFire | WalkingRobotFire |
| 1:A2DE | 25326..25334 | GunnerMuzzleX | WalkingRobotMuzzleX |
| 1:A2E6 | 25334..25342 | GunnerMuzzleY | WalkingRobotMuzzleY |
| 1:A2EE | 25342..25365 | GunnerBetweenShots | WalkingRobotBetweenShots |
| 1:A41D | 25645..25671 | AnimateGunner | AnimateWalkingRobot |
| 1:A437 | 25671..25680 | SetGunnerAnimation | SetWalkingRobotAnimation |
| 1:A440 | 25680..25690 | SetGunnerStandFrame | SetWalkingRobotStandFrame |
| 1:A44A | 25690..25700 | GetGunnerAnimation | GetWalkingRobotAnimation |
| 1:A454 | 25700..25704 | GunnerWalkFrames | WalkingRobotWalkFrames |
| 1:A458 | 25704..25716 | SetGunnerAimFrame | SetWalkingRobotAimFrame |
| 1:A464 | 25716..25728 | SetGunnerFireFrame | SetWalkingRobotFireFrame |
| 1:A470 | 25728..25732 | GunnerAimFrames | WalkingRobotAimFrames |
| 1:A474 | 25732..25748 | SetGunnerFacing | SetWalkingRobotFacing |
| 1:A8C8 | 26840..26852 | DarkRoomGuardStates | DarkRoomMachineStates |
| 1:A8D4 | 26852..26872 | DarkRoomGuardInit | DarkRoomMachineInit |
| 1:A8E8 | 26872..26879 | DarkRoomGuardInit_next_state | DarkRoomMachineInit_next_state |
| 1:A8EF | 26879..26903 | DarkRoomGuardWander | DarkRoomMachineWander |
| 1:A907 | 26903..26972 | DarkRoomGuardWander_new_direction | DarkRoomMachineWander_new_direction |
| 1:A94C | 26972..27011 | DarkRoomGuardLightsOn | DarkRoomMachineLightsOn |
| 1:A973 | 27011..27040 | DarkRoomGuardBlink | DarkRoomMachineBlink |
| 1:A990 | 27040..27058 | DarkRoomGuardStartRun | DarkRoomMachineStartRun |
| 1:A9A2 | 27058..27152 | DarkRoomGuardRun | DarkRoomMachineRun |
| 1:AA56 | 27238..27277 | DarkRoomGuardAvoid | DarkRoomMachineAvoid |
| 1:B85C | 30828..30838 | BreakPanelLarge | BreakSacks |
| 1:B888 | 30872..30878 | BreakablePanelStatesC | BreakablePanelStates |
| 1:B88E | 30878..30883 | BreakPanelC | BreakPanel |
| 1:B893 | 30883..30889 | BreakablePanelStatesB | BreakableSacksStates |
| 1:B899 | 30889..30895 | LauncherPanelStates | LauncherSacksStates |
| 1:B89F | 30895..30922 | PanelInit | BreakableTargetInit |
| 1:B8BA | 30922..30954 | BreakLauncherPanel | BreakLauncherSacks |
| 1:B8DA | 30954..30955 | PanelIdle | BreakableTargetIdle |
| 1:B9AB | 31163..31165 | UnusedPanelBytes | UnreadFalseJohnBytes |
| 4:9FFC | 73740..73947 | PushedByRoller | PushedBySlidingBlock |
| 4:A0CB | 73947..73953 | RollerPushTables | SlidingBlockPushTables |
| 4:A0D1 | 73953..73961 | RollerPushSideA | SlidingBlockPushSideA |
| 4:A0D9 | 73961..73969 | RollerPushSideB | SlidingBlockPushSideB |
| 4:A0E1 | 73969..73977 | RollerPushFixedRoute | SlidingBlockPushFixedRoute |
| 5:AEE8 | 93944..94045 | UpdateCrate | UpdateRubble |
| 5:AF4D | 94045..94055 | CratePositions | RubblePositions |
| 5:AF57 | 94055..94192 | CrateStartMoving | RubbleStartMoving |
| 5:B097 | 94375..94774 | CrateRollBack | RubbleRollBack |
| 5:B226 | 94774..94853 | DrawCrateTiles | DrawRubbleTiles |
| 5:B275 | 94853..94859 | CrateTilePointers | RubbleTilePointers |
| 5:B27B | 94859..94876 | CrateTiles_FloorA | RubbleTiles_FloorA |
| 5:B28C | 94876..94893 | CrateTiles_Crate | RubbleTiles_Heap |
| 5:B29D | 94893..94910 | CrateTiles_FloorB | RubbleTiles_FloorB |
| 5:B2AE | 94910..94968 | TouchesCrate | TouchesRubble |
| 6:914D | 102749..102759 | FixedGunStates | FiringStatueStates |
| 6:9157 | 102759..102802 | FixedGunInit | FiringStatueInit |
| 6:9182 | 102802..102807 | SetGunDelay | SetStatueDelay |
| 6:9187 | 102807..102808 | SetGunDelay_rts | SetStatueDelay_rts |
| 6:9188 | 102808..102877 | FixedGunFire | FiringStatueFire |
| 6:91CD | 102877..102893 | FixedGunRecoil | FiringStatueRecoil |
| 6:91DD | 102893..102906 | FixedGunDestroyed | FiringStatueDestroyed |
| 6:AC56 | 109670..109688 | DiverCyclePointers | SidePatrolCyclePointers |
| 6:AC68 | 109688..109691 | DiverCycle_0 | SidePatrolCycle_0 |
| 6:AC6B | 109691..109694 | DiverCycle_1 | SidePatrolCycle_1 |
| 6:AC6E | 109694..109697 | DiverCycle_2 | SidePatrolCycle_2 |
| 6:AC71 | 109697..109700 | DiverCycle_3 | SidePatrolCycle_3 |
| 6:AC74 | 109700..109703 | DiverCycle_4 | SidePatrolCycle_4 |
| 6:AC77 | 109703..109706 | DiverCycle_5 | SidePatrolCycle_5 |
| 6:AC7A | 109706..109709 | DiverCycle_6 | SidePatrolCycle_6 |
| 6:AC7D | 109709..109712 | DiverCycle_7 | SidePatrolCycle_7 |
| 6:AC80 | 109712..109715 | DiverCycle_8 | SidePatrolCycle_8 |
| 7:C9B1 | 117185..117197 | CrateStates | RubbleStates |
| 7:C9BD | 117197..117206 | CrateFar | RubbleFar |
| 7:CDBD | 118221..118253 | NextDiverStep | NextSidePatrolStep |
| 7:EA2F | 125503..125710 | DrawPanelPatch | DrawBreakablePatch |
| 7:EB35 | 125765..125777 | PanelPatchPointers | BreakablePatchPointers |
| 7:EB41 | 125777..125793 | PanelPicture_0 | BreakablePicture_0 |
| 7:EB51 | 125793..125809 | PanelPicture_4 | BreakablePicture_4 |
| 7:EB61 | 125809..125825 | PanelPicture_5 | BreakablePicture_5 |
| 7:EB71 | 125825..125841 | PanelPicture_1 | BreakablePicture_1 |
| 7:EB81 | 125841..125857 | PanelPicture_3 | BreakablePicture_3 |
| 7:EB91 | 125857..125865 | PanelCollisionPointers | BreakableCollisionPointers |
| 7:EB99 | 125865..125867 | PanelCollision_0 | BreakableCollision_0 |
| 7:EB9B | 125867..125869 | PanelCollision_1 | BreakableCollision_1 |
| 7:EB9D | 125869..125871 | PanelCollision_2 | BreakableCollision_2 |
| 7:EB9F | 125871..125873 | PanelCollision_3 | BreakableCollision_3 |
