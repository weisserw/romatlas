# Final acceptance: commentary editorial audit

**Phase:** final acceptance (commentary editorial audit) after the terminal round-4 redirect.  The coordinator accepted
that redirect's rejection review.
**Input checkpoint:** pass-004.  maps/current.json = maps/pass-004.json = analysis/state.json, sha256
23fd78f602bf0e3fbf7232ece3c3ac0b6e2c641ba0d5847362cf923e75da2be5, 983 regions.  Unchanged.  The commentary baseline
manifest matches.
**Output:** no new map checkpoint was needed (no map change).  The commentary source, review and audit were updated.
input/game.nes is unchanged (sha256 3ff1eab4...b9f2).

ROM classification: 100.00% (524304 / 524304 bytes classified; 0 bytes unknown).

This was recomputed from analysis/state.json: 983 regions, no gaps, no overlaps, no Unknown kind.

## What was done

1. **L011 editorial items** (analysis/handoffs/round-4-redirect.md §Editorial items; analysis/leads.json L011, now
   `verified`).  They were applied through the generator: analysis/commentary-generator/notes_final.py, loaded last
   by notes.py; notes.py also applies its FIX_TEXT list.  Then `gen.py` and `review.py` were rerun.
   - The Debrief_PlanesDownedPic, Debrief_TargetValue and Debrief_EventLine headers now carry the crash-panel
     explanation.  On the crash debrief, "TARGET VALUE 0" is drawn by Debrief_EventLine (step 17): event code $0F ->
     index $10 -> 0, in the $01D7 panel, with the caption from DebriefLineBuf.
   - New table names:
     - EventValueBase (17:$A090)
     - EventValueTable (17:$BF16)
     - EventIconPtrs (17:$A0A0)
     - WsoPanelEventBits (18:$8263)
     The operands in banks 17 and 18 now use these symbols, and the two tables at $BF16 and $8263 have format notes.
   - The PauseScreen header carries the logged mapping:
     - cursor 0/1/2 = DEFENSES/NAVIGATION/MISSILES
     - WeaponSelect $FF/0/1 = SIDEWINDER/AMRAAM/MAVERICK
     - DecoySelect $FF/1 = FLARES/CHAFF
     - NavDestination 1/0/$FF = TARGET/BASE/BAIL OUT
   - MissileStockL/C/R are named Sidewinder/AMRAAM/Maverick, and DecoyStockA/B chaff/flares.  The related DropDecoy,
     UpdateGunsight and panel-refill comments were aligned.
2. **Known editorial issues.**
   - commentary/uncertainties.md: three items are now marked RESOLVED (decoy captions, WSO row mapping, crash-debrief
     panel).
   - The naming sweep found:
     - no stale renamed names (only intentional history notes)
     - no placeholder labels
     - no numeric RAM operands
   - Fixed:
     - 17 raw RAM addresses in prose now use their symbols.
     - SetVisitedTargetBit wrongly said "HUD refresh"; $83 is MapRedrawRequest, so it now says radar-map redraw.
     - "pause/options" wording now matches the WSO screen.
     - The preamble claim about `Sub_XXXX` labels was stale and has been corrected.
3. **Final editorial audit.** It is written up in commentary/editorial-audit.md.  review.json editorial_audit is
   `reviewed`, with notes and findings.
   - The first `audit` run failed: "code region lacks reviewed units: region-4".  514 Code scaffold entries were
     routine continuations without unit records.
   - review.py now splits each spanning routine unit across scaffold entries.  ResetFlightVars crosses the bank-30/31
     boundary and was handled explicitly.
   - Result: 983 entries and 963 units, all reviewed.
4. **Map validation:** `romatlas map validate maps/current.json --rom input/game.nes` returned `{"ok":true}` using the
   configured binary /root/romatlas/target/release/romatlas.  No checkpoint was created because there was no map
   change.

## Verification results

- `python3 /root/romatlas/scripts/commentary.py verify <ws>`: ok, byte_identical = true.  The game.asm sha256 is
  c9ac1efabd88200ed818829d08f8bf716a8e7b1acec105fd7eb55769dbec2de8.  Artifact: commentary/verification.json.
- `... read <ws>`: ok.  Artifact: commentary/reading-after.asm.
- `... audit <ws>`: ok, byte_identical = true, reviewed_regions 983, reviewed_units 963, editorial_audit true.
  Artifact: commentary/audit.json.
- Pre-edit copies are in scratch/final-acceptance/: game.asm, review.json, leads.json, uncertainties.md and review.py.

## Per-kind counts (analysis/state.json)

| Kind | Bytes | Regions | Provenance |
|---|---|---|---|
| Code | 36483 | 849 | Observed 25716, Static 10767 |
| Data | 225677 | 102 | Observed 320, Static 225357 |
| Image (CHR ROM) | 262144 | 32 | Static |
| Unknown | 0 | 0 | - |

## Execution coverage

- Code observed in traces: 25716 bytes (70.5 % of code).
- Code static-only: 10767 bytes.  10516 are at confidence 0.9: validated control flow out of observed or validated
  code, mostly unfetched branch tails.  251 are at 0.75.
- Data observed as read: 320 bytes.  The rest of the data is static, by consumer, format or uniform-run evidence.
- Coverage is a provenance metric separate from classification.

## Residual risks (from the round-4 rejection review)

- **10767 static-only code bytes:** their code role is supported, but reachability is unconfirmed.
- **Four callerless or entry-unconfirmed routines** (251 B): 17:$B462 FadePaletteStep_B510, 17:$BE6B
  Debrief_ShowNumber, 30:$CB25 SndCmd_Unlisted_CB25 and the 3:$A292 entry.  Their classification stands.
- **Unverified data formats:**
  - the generic regions of banks 0/2/4/6/8-15/19-29
  - the bank-16 tables
  - bank 3 $A3DD-$B0C0
  - the sound streams (L003-L005, open as semantic refinements only)
- **DmcSampleB:** its extent is not confirmed at run time.

## Remaining uncertainties (commentary/uncertainties.md)

- **Event code $0F:** which event logs it is unconfirmed (one artificial sample).
- **Sortie end:** the downstream effect of SortieEnd $81 vs 1 is not traced.
- **TARGET VALUE at skills 1-3:** read statically as 4/6/8, not checked on screen.
- **WSO screen:** sound $2C on bail-out, and the missile caption for the standard layout's single stock.  The r4-a
  mapping comes from an artificial-ancestry skill-3 snapshot.
- **Flight objects and rendering:**
  - OBJ_FLAGS bit 7 has two meanings
  - DrawMissileActor's image choice
  - clouds vs flak
  - the landing-score terms and the post-landing script
  - AltPalettes lighting
  - "afterburner"
  - the TargetArrowOff reason
  - the fuel-supply reading
  - HorizonViewTable byte 5
- **Callerless routines:** reachability is unknown.
- **Partly understood ROM tables** keep numeric operands: bank-15 text/sprite pointers, bank-16 $9034/$9067/$9077/
  $9087/$919B-$919F, bank-31 $E9xx and bank-3 descriptors.

## Toolkit issues (analysis/toolkit-issues.md)

None were added in this pass, and the toolkit was not modified or rebuilt.  The existing issues are unchanged:
- **TK-001:** NES `emulator.input` ignores the documented `button`/`pressed` parameters.
- **TK-002:** static discovery stops at every JSR or indexed store on MMC3.
- **TK-003:** instruction tracing costs about 10x.
- **TK-004:** the framebuffer is empty after a snapshot import, and the protocol doc states a Game Boy size.

## Status

The acceptance criteria are met:
- every byte has evidence-backed classification (0 unknown)
- the map is valid
- the final commentary audit passed
- the rebuild is byte-identical

This does not claim full hardware or game compatibility.  The open semantic questions above stay explicitly
documented.
