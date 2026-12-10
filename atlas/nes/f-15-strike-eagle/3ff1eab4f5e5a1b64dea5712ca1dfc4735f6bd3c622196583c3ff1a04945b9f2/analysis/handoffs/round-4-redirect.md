# Round 4 redirect handoff (attempt r4-a)

**Status:** complete. **Terminal for structural work** (incomplete only in the editorial sense: final acceptance
remains). No ready classification or provenance lead. One editorial lead, L011, is recorded for final acceptance.

**Input checkpoint:** pass-004.
- maps/pass-004.json = maps/current.json, sha256 23fd78f6...2be5, 983 regions. Re-hashed this pass; the regions tile 0..524304 contiguously.
- Commentary source commentary/source/game.asm, sha256 18d186d6...31c5.
- ROM sha256 3ff1eab4... unchanged. state.json, map, source and binary were not touched. The run used a scratch copy of the store, which has been deleted.

**Classification:** 100.00% (524304/524304, 0 unknown). Proposed versus accepted byte changes: **0 / 0**.
- Code: Observed 25716, Static 10767. Of the Static bytes, 10516 are at confidence 0.9 and 251 at 0.75.
- Data: Observed 320, Static 225357.
- Image: 262144.

**Changed this pass:**
- analysis/leads.json: L011 added; L003, L004 and L005 attempts appended; pass record added. Pre-edit copy: r4-a/leads.before.json.
- analysis/scenarios.json: the WSO milestone gained the r4-a result. Pre-edit copy: r4-a/scenarios.before.json.
- analysis/redirect/r4-a/: findings.json, wso_rows.py, wso_rows_log.json and shots/.

## Commentary questions answered (go to L011, final acceptance)

**Q1. Crash debrief "TARGET VALUE 0".** Answered without a new run, from the ROM tables and the saved r3-a coverage.
- Debrief step table 17:$A104 (substep → step):
  - 4 = Debrief_PlanesDownedPic
  - 8 = Debrief_PlanesDownedLine
  - 9 = Debrief_TargetValue
  - 17 = $BE78 Debrief_EventLine
- With no kills, step 4 adds 8 to ScreenSubstep (4 → 12), so steps 5-11 never run.
- In r3-a lowB (artificial), Debrief_TargetValue was not fetched. Debrief_EventLine was fetched once, on the event-code $0F path:
  - index $10 → $BF16[$10] = 0;
  - it draws an 8x4 block at $01D7, the same right-hand panel as Debrief_TargetValue.
- The caption rows are the TargetValueText that DebriefScreen substep 0 left in DebriefLineBuf. EventLine rewrites only bytes 24-31.
- $BF16 holds per-event values ×10000: 1,2,3,4 / 3,6,9,12 / 5,10,15,20 / 10,20,30,40 / 0.
  - The index is $A090[code] (0 or 4) + SkillLevel, plus 8 for the primary target and 4 for the secondary or extra target.
  - Candidate symbols: EventValueTable and EventValueBase.
- What event code $0F means is unconfirmed: there is only one sample, and it is artificial.

**Q2. WSO screen mapping.** From a bounded run, r4-a/wso_rows.py.
- Setup: flight_m11, which has artificial ancestry (skill 3). The run itself made no writes. 610 frames, untraced.
- PauseCursor:
  - 0 = DEFENSES (right panel);
  - 1 = NAVIGATION (centre; the cursor starts here);
  - 2 = MISSILES (left panel).
  - Right decrements the cursor and Left increments it, both with wraparound.
- WeaponSelect: $FF = SIDEWINDER, 0 = AMRAAM, +1 = MAVERICK. So MissileStockL/C/R hold Sidewinder, AMRAAM and Maverick in the alternate layout.
- DecoySelect: $FF = FLARES (DecoyStockB), +1 = CHAFF (DecoyStockA). The value 0 is not offered at skill 3.
- NavDestination: 1 = TARGET, 0 = BASE, $FF = BAIL OUT. On BAIL OUT the NAVIGATION title is blanked.
- Correction needed: the PauseScreen header says the pairing is "probable rather than traced". It is now logged.

**Q3. TARGET VALUE at skills 1-3: not run.** It would need a kill at a patched skill level. The static table read (4/6/8) is unambiguous, and an on-screen check would add no structural information.

## Unknown complement ledger

Refreshed from maps/current.json: **empty** (0 bytes, no gaps). All residual risk concerns bytes that are already classified.

## Avenue triage (why nothing is ready)

| Avenue | Status / reason not actionable |
|---|---|
| 10767 static-only code bytes | Mostly unfetched branch tails inside observed routines: FlightModel 948, UpdateEnemyAI 739, UpdateCombatObjects 577, FlightControls 526, AwardsScreen 378, PasswordScreen 369, and others. Their code role follows from control flow out of observed or validated code, so policy does not require execution. More runs would change provenance only. r3-a showed the remaining branches need specific stall, ceiling, enemy-weapon or collision combinations, which would amount to an arbitrary state sweep. |
| Text-entry screens (natural letter-grid route) | Provenance only. Password and name entry have already been visited and decoded (r1-a). No code-versus-data question is involved. |
| Callerless 17:$B462, 17:$BE6B, 30:$CB25, entry 3:$A292 (251 B, conf 0.75) | See the rejection review below. No new evidence, and no different method is justified. |
| L003 (generic data formats), L005 (sound streams) | Semantic refinements of bytes that are already data. They have no classification impact and no conflicting code evidence. |
| L004 (bank 14 / PCM tails) | Still only one $4011 writer ($C965) and no new selector. Answering it would refine semantics only. |
| DmcSampleB runtime extent | Command $0C has no natural trigger. The extent is fixed by the immediates. |
| Natural two-player game | Two-player play was visited artificially. A natural run would add SwapPads-path provenance only, and the menus that would reach it are already observed. |
| Gameplay milestones | Every scenarios.json milestone is visited: the ending/credits, bonus missions 6-11, all 7 theaters, carrier and runway landings, and game over. None is left to attempt. |

## Rejection review (evidence-policy.md, terminal)

Decisive artifacts inspected this pass:
- maps/current.json: region kinds, confidence and contiguity.
- analysis/handoffs/round-2-redirect.md §1-2: the static soundness audit and the caller scans. It still applies, because pass-003 and pass-004 changed provenance only (round-3/4 disassembly handoffs).
- The r3-a coverage files.
- The ROM tables $A104, $A090 and $BF16.

1. **Claim: 17:$B462 is code** (77 B, phys 144498; FadePaletteStep_B510).
   - Decisive evidence: its ladder is identical to the IntroLogo/Title fade steps. Its six pointers land exactly on six 16-byte bank-25 palettes, and those are consumed by LoadBgPaletteFrom25 (ScreenState 7) with bank 25 mapped at $A000. The backdrop byte ramps monotonically.
   - What the evidence rules out: a data reading. The bytes decode cleanly, and their operands point at a validated consumer's format.
   - Strongest competitor: leftover data that happens to decode. This fails because the pointer targets coincide exactly with the palette record boundaries.
   - Remaining gap: reachability only. A whole-PRG word and immediate-pair scan found no caller. Not executing proves neither code nor data.
   - Decision: classification stands. There is no revised test short of an arbitrary state sweep.
2. **Claim: 17:$BE6B is code** (13 B; Debrief_ShowNumber).
   - Evidence: it has the same shape as Debrief_TargetValue (load JumpPtr, then jmp join2). It sits immediately before the table-listed $BE78.
   - The r4-a step-table read confirms that $BE6B is absent while $BE78 is present.
   - DebriefNumber has no store in PRG.
   - Competitor: data. Rejected, because the instruction contract (JumpPtr, then join2) is the same one used by two observed siblings.
   - Decision: classification stands. The routine is vestigial and its reachability is unknown.
3. **Claim: 30:$CB25 is code** (14 B; unlisted sound command).
   - Evidence: it starts stream $D335, which is bounded by $FF terminators. That stream is referenced only here.
   - SoundCmdJumpTable has 51 entries and excludes CB25.
   - Competitor: data in the command area. Rejected, because both the stream format and the shape of the handlers at $C800-$CD44 match.
   - Decision: classification stands.
4. **Claim: 3:$A292 is code** (147 B).
   - Evidence: 21 of its 91 instructions are fetched in the interior. This is execution evidence inside the region; only the entry is unconfirmed.
   - Decision: classification stands.
5. **Claim: the generic-data banks contain no code** (121715 B at conf 0.8, plus the other Data/Static).
   - Evidence: 3142 bank-aware control transfers, none of which lands in Data or Image. Zero opcode fetches in Data across all r1-a..r3-a runs. r4-a added none, since it was untraced menu input.
   - Scope: this rules out reached or targeted code inside those banks. It does not determine data semantics, and semantics are not needed for classification.
   - Strongest competitor: an unreferenced code island in a data bank. No such candidate has been identified: no clean decode run is anchored to any reference.
   - Decision: no revised test.
6. **Consistency with accepted standards.** Static code at conf 0.9 is reached by validated control flow, which is the prompt's own standard for static classification. Generic data needs no consumer. No unsupported prerequisite such as "must execute" or "must have a caller" was applied in either direction.

**Conclusion:** no overbroad rejection or unsupported premise was found. No useful revised inference or test survives. Further rounds would add provenance only, with diminishing value.

## Residual risk summary

- 10767 static-only code bytes. These are a provenance matter; reachability is unconfirmed but the code role is supported.
- Four callerless or entry-unconfirmed routines (251 B).
- Data formats are unverified for banks 0/2/4/6/8-15/19-29 generic regions, the bank-16 tables, bank 3 $A3DD-$B0C0 and the sound streams (L003-L005).
- The DmcSampleB extent has not been confirmed at runtime.
- Commentary: the L011 items, plus the gaps in commentary/uncertainties.md. Remaining open items: SortieEnd $81 vs 1, event code $0F, OBJ_FLAGS bit 7, and others.

## Editorial items for final acceptance (L011)

- Debrief_PlanesDownedPic, Debrief_TargetValue and Debrief_EventLine headers: add the crash-panel explanation (Q1).
- Name the $BF16 and $A090 tables.
- PauseScreen header and uncertainties: add the logged cursor, weapon, decoy and navigation mapping (Q2).
- MissileStockL/C/R and DecoyStockA/B comments: add the weapon and decoy names.

## Toolkit

No new issues; TK-001..TK-004 unchanged. No server is left running. Disk: 27 GB free; r4-a is 240 KB, and scratch/r4-redirect has been removed.
