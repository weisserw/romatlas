# Handoff: round 2 commentary

Scope: all classified source on checkpoint round-02, physical 0-262159: 588 regions, 279 code units. No range remains.
The previous commentary is preserved whole in analysis/round-1/commentary/, its notes in analysis/round-1/notes/, and the
renderer as it was in analysis/round-1/. commentary/ was prepared afresh; names, comments and review were carried over by
address, not by region id. Maps, analysis state, toolkit and ROM were not changed.

## Corrections applied: 15 of 15 (redirect round 1, section 2)
Checked against the code or the bytes, except where noted.
- EnemyDefeated, PlayerShootFall and PlayerThrowFall, AdvanceOnStart, PickupGrenade and UpdateGrenade.
- UnusedStepTable, UnusedAttackLo, and the bank 6 tail, now StaleScriptRangeTail.
- The bank 3 draft map, now StaleGardensFragment, StaleGardensSize and StaleGardensMap.
- StaleTextPtrs with the new split (nine and nine pointers, StaleEmptyText, StaleStageTexts), StaleDigitTiles.
- SpritesSetE/F, StaleProgramResidueA/B, enemy types 4, 14 and 15, effects 0 and 9, SoundDisable and SfxRandomByte.
The redirect worker's findings were relied on for the search results (no selector, no writer), the match of the draft map with
the gardens stage, and the older-build match of pattern banks 29-30. Guesses about purpose remain marked as guesses.

## Found and corrected in this pass
- StepFade moves the palette every second frame, not every third.
- Note value $4C in effect tracks keeps the previous pitch; it is not a rest. No current track uses it.
- LoadPalettes writes only Riggs's colours, into the enemy half, as a stand-in.
- Instrument bytes 6 and 11 are last index plus one. Brawlers aim 24 or 26 pixels from the player, bosses 16 or 18.
- DrawMetasprite's Temp6 and Temp8 are counts less one. Two misplaced trailing notes were moved or removed.

## Inline comments
- Notes inside routines: 134 before, 511 now, over 7457 instructions. The longest stretch without one fell from 157
  instructions to 29 (tools/commentgap.py N lists the gaps). The count measures density, not quality.
- Covered: the sound driver, CheckHits, DrawMetasprite, enemy and boss movement and attacks, thrown objects, player
  states, column building, both NMI handlers, controller reading and reset.
- New constants: fifteen instrument record fields (sixteen names), attack pose and fuse times, throw starts, reach and
  damage limits.

## Verification
commentary.py verify: byte_identical true. Naming check: no issue. reading-after.asm refreshed. ROM hash unchanged.
editorial_audit is pending for the coordinator.

## For redirect
- One new lead, zero expected bytes: DrawMetasprite adds the row offset and table base in two ADCs, so a page crossing is
  lost. It can only show when a sprite's lowest rows are clipped at the bottom of the screen. From the size and pointer
  tables, 14 of the 239 pictures have a page crossing inside them; three are in player animations. Not observed in play.
  Bounded check: an actor low in a pit with such a picture, compare the tiles drawn with MetaspriteTiles.
- No structural reclassification is requested.

## Remaining gaps
The inferences in commentary/uncertainties.md and the final audit. To edit, change tools/notes/ and run tools/check.sh;
direct edits to game.asm are lost at the next render. PIDs 2039013 and 2041926 and scratch/ were left alone.
