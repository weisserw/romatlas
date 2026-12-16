# Round 1 commentary handoff

**Status: COMPLETE** (current-source readability; this is not whole-ROM classification or final
editorial acceptance - editorial_audit stays pending).

Input checkpoint: pass-001 (maps/pass-001.json, generated/pass-001). Prepared with
`python3 /root/romatlas/scripts/commentary.py prepare .` (frozen commentary/before/, baseline.json,
phase1-state.json). Classification unchanged: 65546/65552 bytes, 6 unknown.

## Scope covered
All classified source, every range of the iNES file:
- Header $0000-$000F (file offsets).
- PRG code $8000-$BE1F (bank 0/1, incl. 9 Static-only fragments, now labelled Unused*/explained)
  and $ECC3-$FFB2 (bank 3: front-end NMI tails, high score, sound driver, SFX, bonus objects).
- All PRG data regions $93FF-$FFBA, padding $FFBB-$FFF9, vectors $FFFA-$FFFF: labels for 130 tables,
  region notes for the large room/music blocks ($BE76-$C5DC, $C713-$C9DD, $CA65-$D68E, $D8D5-$DDEA,
  $DE83-$EC1F, $F8C9-$FB68).
- Unknown $92E0-$92E2, $9E88, $FC1E-$FC1F: boundary/uncertainty notes (L001).
- CHR banks 0-3: image only.
No remaining gaps.

## Readability assessment
- 391 global labels (routines, entry points, data tables) with header comments explaining purpose,
  inputs/outputs, algorithms and formats; 693 branch labels (580 descriptive, 113 generic
  @skip/@loop/@next on trivial branches); 300 RAM/array symbols and button/magic constants used in
  operands; 22 raw RAM operands remain where no role was established (listed in uncertainties.md).
- review.json: 499 scaffold entries status=reviewed with 594 units (routines/tables, physical ranges,
  source locations). editorial_audit pending.
- Source is generated from before/game.asm by analysis/scripts/round-01-commentary/asmtool.py +
  spec*.py (review.py fills review.json). Hand edits to source/ must not be overwritten by re-running it.

## Verification
`python3 /root/romatlas/scripts/commentary.py verify .` -> byte_identical true, rom_sha256
5e80795c...af1a, source game.asm sha256 e1345339d8efa61a060490fceb28cd3053b99e37aa516293020e5696d197d807.
Reading copy refreshed: commentary/reading-after.asm.
Artifacts: commentary/source/game.asm, commentary/review.json, commentary/progress.md,
commentary/uncertainties.md, commentary/reading-after.asm.

## Examples
- DrawRoomStep ($92E3): room placement list format (row/column nibble byte + block id; blocks =
  width, height, tiles), 5 placements per frame, level-end bonus in rooms 16/40 ('VERY GOOD').
- InitRoom ($9E89): room object header layout (EnemyList records, pickup, RoomEnemyType, hazards,
  debris origin, gun positions).
- Collision is done by reading the nametable back in NMI: SampleShipNeighbourTiles, Nmi_BouncerWallProbe,
  Nmi_ShotBgProbe; player shots are background tiles ($D4) drawn by DrawPlayerShots.
- Weapons: FireBomb/FireGenocide/FireShield/FireBouncers/FireSeeker (names decoded from WeaponNameTiles;
  index 5 reads TESTMODE, reachable only on the front end).
- NmiFrontEndTail ($ED0A): CNROM CHR bank switching mid-frame via timed loops (title logo, rotating
  info panel, ending).
- SoundUpdate ($F42F): note/command stream format and the $60-$69 command set.
- BonusState ($0539) dispatch tables at $FD8E/$FEF4: triggers and collect effects.

## Unresolved / questions for redirect
- L001 (existing): 6 unknown $60 bytes.
- L002/L003 (existing): record boundaries in room/object/music data; music stream extents.
- L005 (new): $F2A7-$F2B2 classified Data decodes as two coherent 'ldx #$13/$14; jsr PrintString; rts'
  routines (sound-menu leftovers) - candidate for Static code.
- L006 (new): unexplained $FFB7-$FFBA (B3 B5 80 06) and unmatched $D418-$D46C room-data prefix.
- L007 (new): $0730 QuitToTitleRequest never set (MainLoop_QuitCheck inert?); RoomExitDir has 74 entries
  but rooms 75-77 index past it.
- Tentative meanings listed in commentary/uncertainties.md (cargo value, rear gun, time limit,
  AttractScreen 2, several write-only RAM bytes).

## Toolkit
No new toolkit issues this phase.
