# Round 3 redirect handoff (attempt r3-a)

**Status:** complete. This handoff is not terminal and not interrupted. One lead is ready: **L010**.

**Input checkpoint:** pass-003.
- maps/pass-003.json = maps/current.json, sha256 b9c0394c...ec45, 983 regions, re-hashed this pass.
- Round-3 commentary source commentary/source/game.asm, sha256 4d4bbb98...785b.

**Classification:** 100.00% (524304/524304 bytes, 0 unknown).
- Code: Observed 24712, Static 11771.
- Data: Observed 320, Static 225357.
- Image: 262144.

**What this pass changed:** research and lead records only.
- analysis/leads.json (L010 added; L003-L005 attempts appended; pass record added).
- analysis/scenarios.json (pause updated; four milestones appended).
- analysis/redirect/r3-a/.

The ROM, map, state, source and configured binary were not touched. No server is left running.

## Unknown complement ledger (refreshed)

The ledger is empty: maps/current.json has no gaps (983 regions tile 0..524304). The residual risk is about the soundness and provenance of bytes that are already classified, not unclassified bytes.

## Avenue chosen and why

I counted static-only bytes per routine from the commentary markers (tools/static_by_routine.txt; 10850 bytes inside marked routines).

- **The missile path had never been fetched.** FlightControls' B-button path (16:$8044) and LaunchPlayerMissile (16:$8290) were fully static-only. The scenario "flight + air combat (gun, missile)" had been marked visited from an untraced 4-frame B press.
- **This made it a concrete, untried method.** Commentary question 1 (LaunchPlayerMissile) and the debrief questions 2 and 3 all depend on a missile kill. So this was a coverage-targeted natural combat run, not a repeat of r1-a/r2-a.
- **The pause screen had only been attempted.** It was recorded with Start, which is actually the decoy button. Its alternate-layout rows (PauseScreen, 462 static bytes) became the second target.

## Experiments

All runs use trace aggregates (Instruction, capacity 0). Every run was replayed and gave identical coverage. A traced frame costs about 0.4 s.

1. **missile_nat — NATURAL.** No RAM patches. Starts from scratch/snaps/flight1.json (power-on route1).
   - Inputs: B 4f/6f while a lock is held (TrackedObjPtr+1 ≠ 0), A in 20-frame bursts; 450 frames.
   - Result: the 5th B press launched a missile. MissileStockC went 30→29 and $04E2 became $81 (missile actor active).
   - The missile downed an aircraft: PlanesDowned $017F went 0→1.
   - Short presses are dropped because of FlightControls polling.
2. **debrief — NATURAL continuation.** From the end state of run 1, I held Up until the plane crashed (SortieEnd = 1 at frame 1140), then traced 900 frames.
   - The debrief ($29) shows **PLANES DOWNED 1** and **TARGET VALUE 20000** (shots/debrief_02040.png).
   - All four corner panels show an aircraft with a missile trail. This is the $A7D9 block drawn by Debrief_PlanesDownedPic.
3. **lowB — ARTIFICIAL.** flight1 plus $1A/$1B = 3,0, then B presses.
   - The missile is still spent (30→29), but SortieEnd becomes $81 and crash sound $18 plays.
   - The debrief shows **CRASHED** with crash-site pictures and TARGET VALUE 0 (shots/lowB_00650.png).
   - **lowctl** is the control run: same patch, no B, 120 frames. The sortie did not end.
4. **pause_alt and pause_alt2 — artificial ancestry.**
   - Start: r1-a snaps/flight_m11.json (password-buffer patch → skill 3 / rank 11; MissionId 11 patch). No patches in these runs.
   - pause_alt2 inputs:
     - Select+Right/Left/Up/Down/A/B, then Right and Left, each held 30 frames.
     - Then Select held 20f and released, which opens **WSO SCREEN NAVIGATION** (screen $2F). The rows are MISSILES MAVERICK, DEFENSES FLARES and BAIL OUT.
     - Then menu moves, which changed WeaponSelect, and set NavDestination = $FF (BAIL OUT).
     - Then A, which leads to screen $22: "GENERAL PLAYER 1 BAILS OUT AND IS PICKED UP BY AIR FORCE SEARCH AND RESCUE / NO POINTS AWARDED".
   - pause_alt (v1) used 4-frame Select presses and did not open the menu. It still fetched alternate-layout flight code (269 offsets not in the other runs).
   - Logging error: pause_alt2 sampled $40-$4F, not WeaponSelect/DecoySelect/Throttle, so the RAM effects of the Select combinations are unlogged. Only coverage is claimed for them.

## Results for classification provenance (L010)

Full list: analysis/redirect/r3-a/static_coverage_gain.json. It gives per-region instruction counts (prior/natural/artificial) and the effective prg_banks per run, built by tools/union.py and tools/addctx.py.

- **FULL-natural (46 bytes):** every instruction fetched in the natural run.
  - 225 3:$A387, 294 3:$B8D9, 321 3:$BCF2, 325 3:$BD59, 344 3:$BF59.
  - 688 30:$C9FB SndCmd_0A_Noise, the missile-launch sound.
- **FULL with artificial contribution (958 bytes):**
  - 417 LaunchPlayerMissile: 32/39 natural; the 7 below-altitude instructions come only from lowB.
  - PanelEvent_WeaponL/WeaponR/DecoyA/DecoyB: 1:$B317/$B373/$B3A0/$B3B9.
  - PauseScreen pieces 18:$809C-$83B6: 9 regions.
  - FlightModel pieces in bank 1 and the alt-layout FlightControls stubs 16:$8163/$816D/$8177.
  - DrawOutOfRangeBox 3:$BA6C, HorizonSlopeD 3:$B68D, and others.
- **Partial (1477 bytes):** record counts only and keep these Static. Examples:
  - 31 UpdateCombatObjects 143/221.
  - 403 FlightControls alt block 88/97.
  - 521 PauseScreen 48/54.
- **Code/data check:** no opcode fetch landed in a Data or Image region in any run.

## Commentary answers (L010)

- **Q1.** LaunchPlayerMissile is confirmed as the player's guided missile. Below altitude 4 the launch is treated as a crash: it plays the same crash sound $18 used by FlightNmi_CrashFade, sets SortieEnd = $81, and the debrief reads "CRASHED". A natural crash sets SortieEnd = 1.
- **Q2.** The debrief planes-downed section was seen on screen, and the $A7D9 block is the aircraft-with-missile picture. PlanesDowned counts missile kills; gun kills were already recorded.
- **Q3.** TARGET VALUE 20000 at skill 0 matches SkillValueTable[0] = 2 × 10000 and the 20000 points per MiG kill seen in flight. This supports reading it as the value of a kill at the current skill. Skills 1-3 were not checked.
- **Pause menu.** The NavDestination $FF wording should change from "abandon" to "BAIL OUT", including the search-and-rescue / no-points screen $22. "DEFENSES FLARES" supports the flares reading of the decoy kinds.

## Deferred avenues (actual reasons)

- **Remaining partial combat code** (UpdateCombatObjects, UpdateEnemyAI 746, FlightModel ~1000, LaunchThreat 348).
  - Partial counts do not change provenance under the current rule: a region becomes Observed only when every instruction is fetched.
  - The unfetched branches need particular combinations (stall/ceiling, enemy missile types, ground collision). Reaching them would be an arbitrary state sweep at about 0.4 s per traced frame, so the prospects are diminishing.
- **Text-entry screens** (PasswordEntryStep 309, PasswordScreen 369, NameEntryStep 183, RecordHighScore 270 static bytes).
  - A natural typing route through the letter grid could exercise them. Their code role is not in doubt, and r1-a already decoded passwords.
  - Possible small provenance gain. A later redirect could do it with a grid-cursor route; nothing here blocks it.
- **Skill 1-3 TARGET VALUE screenshots.** Semantic confirmation only; the table is already read statically.
- **L003, L004, L005.** These are data-format refinements with no classification impact, and no new conflicting evidence (see the leads.json attempts).
- **Callerless 17:$B462, 17:$BE6B, 30:$CB25.** Unchanged since r2-a: vestigial, with consumer-anchored code evidence. Every static reference form has already been searched.
- **DmcSampleB.** Command $0C still has no natural trigger. Its extent is fixed by immediates.

## Residual risk (for the eventual terminal review)

- **Static-only code:** 11771 bytes now, and 10767 after L010.
- **Callerless routines:** the three above, plus the 3:$A292 entry.
- **Unverified data formats:** banks 6, 14, 15, 19-25, the bank-16 tables, and bank 3 $A3DD-$B0C0.
- **Runtime extent:** DmcSampleB.

## Rejection review

Not required: this handoff is not terminal (L010 is ready).

## Files

- Scripts: analysis/redirect/r3-a/{missile_nat.py, exp2.py, pause_alt.py, pause_alt2.py}.
- Logs: *_log.json.
- Coverage and contexts: cov/*.json.gz.
- Tools: tools/.
- Screenshots: shots/.
- Snapshot for the debrief replay: scratch/r3-redirect/missile_nat_end.json. It can be regenerated by missile_nat.py.
- Pre-edit copies: leads.before.json and scenarios.before.json.

## Toolkit

No new issues; TK-001 to TK-004 are unchanged.
