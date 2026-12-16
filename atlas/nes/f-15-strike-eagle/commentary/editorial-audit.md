# Final editorial audit (commentary)

**Input:** map pass-004 (maps/current.json = maps/pass-004.json = analysis/state.json, sha256 23fd78f6...2be5,
983 regions), unchanged since the round-4 commentary baseline (commentary/manifest.json).  ROM classification
100.00% (524304 / 524304 bytes, 0 unknown).  No map change was made in this pass.

## Scope

Final acceptance, as goal.md and commentary/prompt.md describe it.  Valid round-1 to round-4 review credit was reused:
983/983 scaffold entries and 445 units were already reviewed at the round-4 handoff.  There was no whole-source reread.
Reviewed material was revisited only where later evidence or a concrete inconsistency applied:
- L011 (round-4 redirect, attempt r4-a): the crash-debrief TARGET VALUE source and the WSO-screen value mapping.
- Naming-consistency sweeps over the whole current source (checks below).

All edits went through the generator: analysis/commentary-generator/notes_final.py, loaded last by notes.py, then
`gen.py` and `review.py`.  notes_final.py has a FIX_TEXT regex list for prose fixes.  The pre-edit source and review
are in scratch/final-acceptance/.

## Checks performed

1. **Stale renamed names.** The old names from every TEXT_RENAME (rounds 2-4) were grepped in source/game.asm.  The only
   hits are intentional history notes: "the earlier name ... had no support" and "(map label FixedTextA)".  No stale
   operand or label remains.
2. **Placeholder labels.** No `Sub_XXXX`, `Opt0xxx`, `ram_` or TODO/FIXME label is left.  All 406 routine entries are
   named and gen.py reports "unnamed 0".
3. **Raw RAM operands.** No instruction has a numeric operand below $0800.
4. **Raw RAM addresses in prose.** Comments quoting $0100-$07FF addresses that already have names were scanned.
   Seventeen were rewritten to use the symbol.  Addresses kept on purpose are distance constants, OAM buffer
   bases and address ranges given beside the symbol.
5. **"pause" vs WSO naming.** Comments that called the WSO screen the "pause/options screen" were aligned.  The
   routine names Front_PauseNmi, PauseScreen, PauseScreen_Init and PauseCursor are map labels and were kept.
6. **uncertainties.md.** Items answered by r4-a were checked and marked RESOLVED.  Still-open items stay with their
   uncertainty stated.
7. **Review inventory.**  The first audit run failed with "code region lacks reviewed units: region-4".  514 Code
   scaffold entries held only the continuation of a routine that starts in an earlier entry.  review.py now splits
   each spanning routine unit across those scaffold entries.  Each piece is a reviewed unit named after its routine,
   with the entry's source line.  ResetFlightVars crosses from bank 30 into bank 31, so its pieces take the name of
   the preceding routine.  The inventory is now 983 entries and 963 units, all reviewed.
8. **Mechanical acceptance.** `commentary.py verify`, `read` and `audit` were run.  Results are under Verification.

## Findings fixed

L011:
- Debrief_PlanesDownedPic, Debrief_TargetValue and Debrief_EventLine headers now explain the crash debrief.  With no
  kills the planes-downed section is skipped (substep 4 -> 12).  "TARGET VALUE 0" is drawn by Debrief_EventLine
  (step 17): event code $0F -> index $10 -> EventValueTable[$10] = 0, at the shared $01D7 panel.  The caption comes
  from the TargetValueText left in DebriefLineBuf.  The note says which event logs code $0F is unconfirmed.
- New table names:
  - EventValueBase (17:$A090, 16 bytes)
  - EventValueTable (17:$BF16, 17 bytes, with a format note at the data block)
  - EventIconPtrs (17:$A0A0, 32 bytes; also used by Debrief_NextEvent in bank 18)
  - WsoPanelEventBits (18:$8263, 6 bytes, with a format note)
  The operands in Debrief_EventLine, Debrief_NextEvent and PauseScreen now use these names.
- PauseScreen header: the logged mapping is now given as a table.
  - PauseCursor 0/1/2 = DEFENSES/NAVIGATION/MISSILES; Right decrements and Left increments, with wrap.
  - WeaponSelect $FF/0/+1 = SIDEWINDER/AMRAAM/MAVERICK.
  - DecoySelect $FF/+1 = FLARES/CHAFF.
  - NavDestination 1/0/$FF = TARGET/BASE/BAIL OUT.
  The PauseScreen substep 9 and resume comments were updated to match.
- RAM symbol comments:
  - MissileStockL/C/R = Sidewinder/AMRAAM/Maverick.  The standard-layout stock is left unnamed: its caption was never seen.
  - DecoyStockA/B = chaff/flares.
  - WeaponSelect, DecoySelect, PauseCursor and NavDestination now carry the captions.
- Related comments updated for consistency:
  - DropDecoy: chaff/flares branches.  The radar-guided reading of the bit-5 group is marked as inference.
  - UpdateGunsight: WeaponSelect +1 = MAVERICK, the ground weapon.
  - The panel-event dispatcher's refill note: Sidewinder/AMRAAM/Maverick 8/8/8, chaff 8, flares 16.

Concrete inconsistencies:
- **SetVisitedTargetBit:** the header said it "requests a HUD refresh ($83 = 2)".  $83 is MapRedrawRequest, so the
  header now says radar-map redraw.  The raw $8A/$06C0 operands in its text now read MapTileIndex/MapDestroyedBits.
- **Raw RAM addresses in prose now use the symbol** in:
  - UpdateCombatObjects (ActorFlags, HitAxisBits, ThreatCountA/B)
  - the ground-fire block (ObjSlotFlags & $AF = $27)
  - CheckNewDecoration (PlayerDecorations)
  - ScreenPaletteHook (ScrPalHookMode)
  - InitPasswordEntry (GridCursor/EntryPos)
  - PostSortieInit, the mission-log unpack (EventList/EventCellZ/EventCellX)
  - RecordHighScore (HiScoreRank/HiScoreThreshold/HiScoreName)
  - DrawRadarMap (ObjSlotX/ObjSlotZ)
  - UpdateTargetArrow (TargetArrowOff)
  - target destruction (NearTargetKind)
  - InitCombatState (Aggression, PilotRank)
  - HUD digit clear (HudDigits)
  - scenery init (ObjectTable)
  - DebriefDrawBlock (DebriefBlkSrc)
  - Debrief_NextEvent header (EventCellX/EventCellZ, named tables)
- **Preamble:** it said address-based `Sub_XXXX` and numeric RAM labels mark unknown roles, but none remain.  It now
  says every routine entry and work-RAM operand is named and that partly understood ROM tables keep numeric operands.

## Remaining acknowledged uncertainties (details in commentary/uncertainties.md)

- **Event code $0F:** which in-game event logs it (one artificial sample).  Also: the SortieEnd $81 vs 1 downstream
  difference, and TARGET VALUE at skills 1-3 (read statically as 4/6/8).
- **WSO screen:** sound $2C on the bail-out fade, and the missile caption of the standard-layout single stock (skills
  0-1).  The r4-a mapping comes from an artificial-ancestry skill-3 snapshot.
- **Flight and renderer details:**
  - OBJ_FLAGS bit 7 has two meanings
  - DrawMissileActor's image choice
  - clouds vs flak
  - the landing-score terms and the post-landing script
  - AltPalettes lighting
  - "afterburner"
  - the TargetArrowOff reason
  - the fuel-supply reading
  - HorizonViewTable byte 5
- **Callerless code** whose reachability is unknown: FadePaletteStep_B510, Debrief_ShowNumber and
  SndCmd_Unlisted_CB25.  DmcSampleB's runtime extent is also unconfirmed.
- **Data formats only partly decoded:**
  - banks 5, 7 and 16 tables
  - generic banks 6, 14, 15 and 19-25 (L003-L005)
  - ROM tables kept as numeric operands where their roles are only partly known: bank-15 text/sprite pointers,
    bank-16 $9034/$9067/$9077/$9087/$919B-$919F, bank-31 $E9xx and bank-3 descriptors
- Static-only code (10767 bytes) is a classification-provenance matter, not a readability gap.

## Readability for porting

source/game.asm is a byte-identical, buildable ca65 listing:
- Every routine is named and has a header covering purpose, inputs/outputs, state changes and bank context.
- Distinct steps have block comments.
- All branch, call and RAM operands are symbolic.
- Data blocks carry a role or boundary note, and named tables carry format notes.
- Uncertain interpretations are stated as such, next to the code they concern.

The listing is fit as the porting agent's source input.  The open questions above concern game meaning or data
formats.  They do not leave any routine's mechanics unexplained.  The audit tool checks inventory and byte identity
only.  The prose quality judgement here is this editorial review's.

## Verification

- `commentary.py verify`: ok, byte_identical = true; game.asm sha256
  c9ac1efabd88200ed818829d08f8bf716a8e7b1acec105fd7eb55769dbec2de8 (commentary/verification.json).
- `commentary.py read`: ok, commentary/reading-after.asm refreshed.
- `commentary.py audit`: ok, byte_identical = true, reviewed_regions 983, reviewed_units 963,
  editorial_audit true (commentary/audit.json).
