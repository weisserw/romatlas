# Round 4 disassembly handoff (pass-004)

## Scope
One disassembly pass that consumes ready lead L010 (analysis/handoffs/round-3-redirect.md; evidence in analysis/redirect/r3-a/).
- Input: pass-003. analysis/state.json was restored with map.load and all classifications were kept (backup: scratch/pass004/state.pass-003.backup.json).
- No emulator replay and no gameplay. The saved r3-a coverage was reviewed independently and reused; the review raised no concrete doubt that would need a re-run.
- Scripts: scratch/pass004/review.py (output review.json), apply.py (output edits.json), changed_regions.txt and perbank.json / perbank_table.md.

## Independent review of L010
- All 56 listed regions were re-decoded (official opcodes only, decode ends exactly at each region end) against the durable coverage in analysis/redirect/r3-a/cov/*_cov.json.gz.
- Run sets:
  - natural = missile_nat + debrief;
  - artificial = lowB, lowctl, pause_alt, pause_alt2;
  - prior = r1-a exp_* (artificial), traces/run1-3, scratch/pass002/*, r2-a takeoff_nat.
- Results:
  - Every status and every prior/natural/artificial/instruction count matches static_coverage_gain.json.
  - No misaligned (mid-instruction) fetches.
  - No opcode fetch in a Data or Image region in any run.
  - For every region, the effective bank in its slot matches the region's bank in every recorded run context.
- Run provenance:
  - missile_nat.py makes no memory or register writes. It starts from flight1, reached by a power-on input route. This makes it natural.
  - exp2.py lowB and lowctl write $1A/$1B = 3,0, so they are artificial.
  - pause_alt and pause_alt2 descend from the r1-a patched flight_m11 snapshot (artificial ancestry).
- One correction to the L010 text: by region count the batches are 6 FULL-natural, 34 FULL-mixed and 16 partial regions.

## Checkpoint and verification
- Checkpoint pass-004:
  - maps/pass-004.json, sha256 23fd78f602bf0e3fbf7232ece3c3ac0b6e2c641ba0d5847362cf923e75da2be5 (identical to maps/current.json).
  - generated/pass-004.
  - analysis/pass-004-verification.json: ok true, byte_identical true.
- map.validate is ok. analysis.unknown total is 0. The map still has 983 regions, and state matches export.
- Only 56 regions changed, in provenance, confidence and evidence only. No offset, length, kind or label changed.

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

| Byte kind | Before | After |
|---|---|---|
| Code/Observed | 24712 | 25716 |
| Code/Static | 11771 | 10767 |
| Data/Observed | 320 | 320 |
| Data/Static | 225357 | 225357 |
| Image | 262144 | 262144 |

The project is still **incomplete**: static-only code remains, generic data formats are unresolved, and the commentary/editorial gates are open.

## Per-bank summary (bytes, computed per byte)
| Bank | Classified | Unknown |
|---|---|---|
| header | Data/Static 16 | 0 |
| PRG00 | Data/Static 8192 | 0 |
| PRG01 | Code/Observed 5013, Code/Static 3103, Data/Static 76 | 0 |
| PRG02 | Data/Static 8192 | 0 |
| PRG03 | Code/Observed 2832, Code/Static 1497, Data/Static 3863 | 0 |
| PRG04 | Data/Static 8192 | 0 |
| PRG05 | Code/Observed 1275, Code/Static 328, Data/Static 6589 | 0 |
| PRG06 | Data/Static 8192 | 0 |
| PRG07 | Code/Observed 87, Data/Static 8105 | 0 |
| PRG08 | Data/Static 8192 | 0 |
| PRG09 | Data/Static 8192 | 0 |
| PRG10 | Data/Static 8192 | 0 |
| PRG11 | Data/Static 8192 | 0 |
| PRG12 | Data/Static 8192 | 0 |
| PRG13 | Data/Static 8192 | 0 |
| PRG14 | Data/Static 8192 | 0 |
| PRG15 | Data/Static 8192 | 0 |
| PRG16 | Code/Observed 225, Code/Static 603, Data/Static 7364 | 0 |
| PRG17 | Code/Observed 1746, Code/Static 1248, Data/Static 5198 | 0 |
| PRG18 | Code/Observed 5705, Code/Static 1998, Data/Static 489 | 0 |
| PRG19 | Data/Static 8192 | 0 |
| PRG20 | Data/Static 8192 | 0 |
| PRG21 | Data/Static 8192 | 0 |
| PRG22 | Data/Static 8192 | 0 |
| PRG23 | Data/Static 8192 | 0 |
| PRG24 | Data/Static 8192 | 0 |
| PRG25 | Data/Static 8192 | 0 |
| PRG26 | Data/Static 8192 | 0 |
| PRG27 | Data/Static 8192 | 0 |
| PRG28 | Data/Static 8192 | 0 |
| PRG29 | Data/Static 8192 | 0 |
| PRG30 | Code/Observed 3755, Code/Static 1467, Data/Observed 320, Data/Static 2650 | 0 |
| PRG31 | Code/Observed 5078, Code/Static 523, Data/Static 2591 | 0 |
| CHR00-31 | Image 262144 | 0 |

These counts are split per byte at bank boundaries. The pass-003 table attributed regions that cross bank boundaries to their start bank. That explains the different PRG08-13 and PRG26-29 figures and the one-byte PRG30/PRG31 difference. Totals are unchanged.

## Changed regions (provenance and evidence only)
- FULL-natural: 225 3:$A387 SpriteInViewWindow (2 B, 2/2), 294 3:$B8D9 UpdateGunsight (4 B, 2/2), 321 3:$BCF2 UpdateNearbyTarget (10 B, 5/5), 325 3:$BD59 LoadNearbyTarget (10 B, 5/5), 344 3:$BF59 DrawActorsByDistance (6 B, 2/2), 688 30:$C9FB SndCmd_0A_Noise (14 B, 6/6)
- FULL-mixed: 4 1:$A00E VectorToAngle (22 B, 9/9), 8 1:$A150 VectorToAngle (6 B, 3/3), 10 1:$A169 VectorToAngle (6 B, 3/3), 51 1:$A92D UpdateEnemyAI (7 B, 4/4), 117 1:$B317 PanelEvent_WeaponL (42 B, 17/17), 119 1:$B373 PanelEvent_WeaponR (42 B, 17/17), 121 1:$B3A0 PanelEvent_DecoyA (25 B, 10/10), 122 1:$B3B9 PanelEvent_DecoyB (25 B, 10/10), 134 1:$B592 FlightModel (12 B, 7/7), 136 1:$B5B9 FlightModel (9 B, 6/6), 140 1:$B6D8 FlightModel (66 B, 42/42), 174 1:$BA72 FlightModel (13 B, 7/7), 259 3:$B362 RelativeAspect (3 B, 1/1), 263 3:$B3B7 RelativeAspect (8 B, 4/4), 282 3:$B68D HorizonSlopeD (112 B, 61/61), 292 3:$B8B5 UpdateGunsight (6 B, 3/3), 299 3:$B932 UpdateTargetBox (10 B, 4/4), 312 3:$BA6C DrawOutOfRangeBox (79 B, 34/34), 405 16:$8163 FlightControls (4 B, 2/2), 407 16:$816D FlightControls (4 B, 2/2), 409 16:$8177 FlightControls (4 B, 2/2), 417 16:$8290 LaunchPlayerMissile (95 B, 39/39), 502 18:$809C PauseScreen (45 B, 19/19), 504 18:$80CD PauseScreen (45 B, 19/19), 506 18:$80FE PauseScreen (36 B, 15/15), 508 18:$8126 PauseScreen (25 B, 10/10), 510 18:$8143 PauseScreen (53 B, 22/22), 512 18:$817C PauseScreen (44 B, 18/18), 514 18:$821C PauseScreen (23 B, 10/10), 519 18:$82B7 PauseScreen (10 B, 4/4), 523 18:$83B6 PauseScreen (59 B, 24/24), 532 18:$84C4 DrawMapMarkerSprites (12 B, 6/6), 561 18:$8E2E PlayerStatusScreen (2 B, 1/1), 774 30:$DAD1 BuildRadarMapBuffer (4 B, 2/2)
- partial: 31 1:$A378 UpdateCombatObjects (492 B, 143/221), 42 1:$A617 SpawnEnemy (88 B, 37/42), 130 1:$B50A FlightModel (65 B, 28/35), 144 1:$B737 FlightModel (10 B, 4/5), 180 1:$BBAA FlightModel (86 B, 32/43), 241 3:$B214 SelectAircraftFrame (39 B, 11/21), 244 3:$B28C ComputeAspectFrame (20 B, 1/10), 250 3:$B2D4 ComputeAspectFrame (28 B, 12/14), 278 3:$B546 HorizonSlopeA (32 B, 17/18), 315 3:$BB23 ObjectInGunsight (43 B, 19/21), 317 3:$BB81 DrawMissileVariantB (98 B, 33/49), 401 16:$8044 FlightControls (61 B, 21/28), 403 16:$8088 FlightControls (203 B, 88/97), 517 18:$8269 PauseScreen (71 B, 27/28), 521 18:$832C PauseScreen (122 B, 48/54), 865 31:$E51E FlightNmi_Restart (19 B, 3/8)

How each group's evidence is worded:
- **FULL-natural** (46 bytes): the evidence names the natural missile_nat run and the contexts. Where the artificial runs also fetched the code, it says so.
- **FULL-mixed** (958 bytes): the evidence states that ARTIFICIAL (or artificial-ancestry) runs contribute and gives per-run counts.
  - Earlier r1-a artificial fetches are noted (ids 4 and 282).
  - The natural count is given where one exists (417 LaunchPlayerMissile: 32/39 natural; the 7 below-altitude-4 instructions come only from lowB).
- **Partial** (1477 bytes): these stay Static. The evidence gives union counts, sources, contexts and the first unfetched CPU addresses.

## Lead outcomes
- **L010: verified, map part applied.** The commentary part is pending and goes to the commentary phase.
- **L003/L004/L005:** still open and not touched (no new evidence).
- No other easy gains were taken. No concrete static or runtime candidate was found without new gameplay routing; see Deferred.

## For the commentary phase (from L010)
- **LaunchPlayerMissile (16:$8290):** confirmed as the player's guided missile. In a natural run it downed an aircraft (MissileStockC 30->29, $04E2 = $81, PlanesDowned 0->1).
  - Below altitude 4 a launch still costs a missile, but the sortie ends as a crash: SortieEnd = $81, crash sound $18 (the same sound FlightNmi_CrashFade uses), and the debrief shows CRASHED with TARGET VALUE 0.
  - A natural crash sets SortieEnd = 1.
- **Debrief_PlanesDownedPic:** the $A7D9 block is the aircraft-with-missile-trail picture. It was seen with PLANES DOWNED 1.
- **Debrief_SkillBonus / TARGET VALUE:** 20000 at skill 0 = SkillValueTable[0] x 10000. This reads as the points value of a kill at the current skill. Skills 1-3 are still inferred.
- **PauseScreen / NavDestination $FF:** change "abandon" to "BAIL OUT".
  - Select held about 20 frames opens WSO screen $2F, with rows MISSILES MAVERICK / DEFENSES FLARES / BAIL OUT.
  - BAIL OUT leads to screen $22, which shows search-and-rescue text and NO POINTS AWARDED.
- **DropDecoy:** "DEFENSES FLARES" supports the flares reading.
- **FlightControls:** presses shorter than the polling interval are ignored.
- **Observed/static markers:** update them for the 56 changed regions. The commentary source must be re-prepared against pass-004.

## Unresolved
- **Code/Static, 10767 bytes:**
  - partial combat code: UpdateCombatObjects, UpdateEnemyAI, FlightModel and LaunchThreat;
  - text-entry screens: PasswordEntryStep, PasswordScreen, NameEntryStep and RecordHighScore;
  - callerless 17:$B462, 17:$BE6B and 30:$CB25, plus the 3:$A292 entry.
- DmcSampleB extent is not verified at runtime.
- Generic data formats are unresolved in banks 6, 14, 15 and 19-25, the bank-16 tables, and bank 3 $A3DD-$B0C0 (L003-L005).

## Deferred
- **Natural text-entry routes** (letter-grid cursor) for the password and name-entry code would be a provenance-only gain. They need a grid route, which suits redirect or a later pass.
- **Skill 1-3 TARGET VALUE screenshots:** semantic confirmation only.
- **Remaining partial combat branches:** these need specific state combinations, and the prospects are diminishing.
- **analysis/scenarios.json** is unchanged, because this pass ran no gameplay.

## Toolkit
No new issues were found in this pass. TK-001 to TK-004 are unchanged (analysis/toolkit-issues.md).
