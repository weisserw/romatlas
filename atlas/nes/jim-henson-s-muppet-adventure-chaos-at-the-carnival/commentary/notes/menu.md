# Menu / CHR-loader banks (0-3) commentary notes — worker "menu", wave 2

Status (round 2, pass-002): bank00-03 fully named and commented; check.py 0 issues;
build.py --own byte-identical.

## Resolved in round 2
- "DR. GRUMP" on the four-key ride select is block $1B (1x10 tile map at $948F, ride-select
  font of CHR record 7) placed by layout $8663 at row 24 col 12; the ride names are block
  $1A ($9439, 7x12). The string-pool copies at $83D8..$8410 (and "PRESENTS" $824F) are
  unused leftovers.
- Colour sets start at $8F36 (backdrop $30 per record; consumer pointer = +1).
- Sprite-layout header bytes 1-2 = self+3, never read.

## Redirect / classification questions (physical file offsets)
- Round-1 questions (step tables, text lists/strings, placement lists, block maps,
  sprite layouts, unreferenced helpers, stray RTS) resolved by pass-002 (MENU-01..48).
- Medium-confidence items, no further action unless policy changes: 282..285 unread
  tail of Menu_RideGameModes; 2512 stray RTS ($89C0, alternative: 1 data byte);
  3379..3391 Menu_SetupAltSprite0 (its bank-4 copy is also unreferenced);
  3550..3566 Menu_NextGroupTable (index domain unknown); 3626..3648
  Menu_UnusedHudLayout (reached only via unreferenced code).
- Bank 2/3 tile blocks: chunk boundaries match Chr_BlockPointers blocks exactly
  (24 entries; entries 2-9 and 11 share $865D). 32235..32752 is $FF fill.
- Each bank's 13 bytes after the $FFE0 stub hold 9 non-$FF bytes that differ per bank
  (bank 1: 17 20 10 00 04 20 00 A4 9D; bank 3: 75 00 00 01 01 42 00 20 0D); no reader.

## Unresolved meanings
- Resolved (redirect r2-a, L018): stageIndex 6 (MENU_STAGE_ENDING), which selects the
  ending path in Menu_InitAfterRide, is written by the cave ending
  (Cave_PlayerEndingWait, CAVE_STAGE_CLEARED; also seen at runtime in r1-a).
- Resolved (r2-a, runtime): a held or pulsed Start ends the NEWS FLASH crawl after the
  current character (modeStep 8 -> 9). The round-1 "Start does not skip" note was an
  input-form artifact (TK-005).
- nmiFlags bits $10 (cleared by Menu_LaunchSelectedRide) and $20 (set by
  Menu_DrawFullScreen) have no reader in any addressing mode (r2-a).
- Meaning of Menu_NextGroupTable values and of the two OAM entries $8D1F/$8D2F (they
  match the car's sprite-0 split markers); purpose of the 3 zero bytes $8952-$8954.
- Blocks 4, 5, $0A, $0B, $0D, $0F, $10 and maps $9145/$91C4 appear in no bank-0
  placement list (possibly leftovers).
- Menu_ObjHitSizes is indexed by type instead of 2*type (overlapping pairs); harmless
  since nothing in bank 0 tests overlap.
- Second intro picture (screen $10) content not identified; named only by order.
- CHR record 1 copies the 244-tile block $9592 to $1F00, which would run past $1FFF
  into the nametables; it is used only by the unreferenced Menu_LoadIntroChrPair, so
  probably a leftover.

## Shared-name suggestions
- hardware.inc: add PPUCTRL_BG_TABLE = $10 (bank 0 defines MENU_PPUCTRL_BG_HIGH locally).
- ram.inc: $34 is a general frame countdown in bank 0 (named menuTimer locally); if
  other banks use it the same way, a shared name (e.g. stepTimer) fits.
- textBuffer ($0500): confirmed role in bank 0 = 1-character string buffer for the
  NEWS FLASH typewriter (DrawPendingText source); "(tentative role)" can be dropped.
- stageVar aliases defined in bank00.asm: menuRandom (stageVar2), menuNewsLineOffset (4),
  menuNewsStrPtr (6/7), menuNewsCharIndex (9), menuPrevButtons (10),
  menuResetCountdown (11), menuCursorStep (12), menuCursorMax (13), menuCursorPrevRow (14).
