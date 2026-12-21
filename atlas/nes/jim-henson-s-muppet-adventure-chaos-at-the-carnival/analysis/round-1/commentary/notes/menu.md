# Menu / CHR-loader banks (0-3) commentary notes — worker "menu", wave 2

Status: bank00-03 fully named and commented; check.py 0 issues; build.py --own OK.

## Redirect / classification questions (physical file offsets)
- 39..65 ($8017, Menu_ReturnStepTable) and 104..142 ($8058, Menu_TitleStepTable) are
  Unknown but are the jumpPtr step tables of the two entries (13 and 21 words, all
  targets are classified handlers). Classify as data (word tables).
- 390..432, 483..529 (PrintTextList record lists), 607..1056 (strings), 1214..1484
  (NEWS FLASH strings + line list at $8592 = 1430..1484) are text/pointer data (L003).
  Unreferenced strings inside 607..1056: "PRESENTS" ($824F) and the five ride names
  "RIVER RIDE".."DR. GRUMP" ($83D8..$840F); no pointer found (byte search of bank 0).
- 1651..1706, 1856..2360: background placement lists ([row, col, block]..$FF) and
  text block maps ([rows, cols] + tiles; key / game-over / ending messages), plus the
  type-0 object handler list at $8922 (2354..2360). All referenced via
  Menu_PlacementLists (3566) and Menu_BlockDefs ($8E30).
- 3613..3974: $8E0D intro-2 placement list, $8E1A list used only by dead helper,
  $8E30..$8F27 block definition table (62 x 4), $8F28 block 6, $8F37.. colour sets.
- 4125..5506 alternating Unknown/Data chunks are one region: background block maps
  $900D..$949A (bounds computed from Menu_BlockDefs headers; unreferenced 1x1 block
  at $9145 and 6x4 block at $91C4), then sprite layouts $949B/$94BE/$94D9/$950C/$953F
  ([count, ignored, ignored] + count x [tile, attr, dx, dy]). The 2-byte Unknown
  chunks 5405 and 5456 are the ignored header bytes of layouts $950C/$953F.
- 3158..3438 ($8C46..$8D5D): unreferenced code-like helpers (no JSR/JMP/word/immediate
  reference in bank 0): score/rides arithmetic, MMC1 mirroring writes, inline CHR
  load, sprite-0 wait, spawnGroup step via table 3550..3566. Probably copied stage
  library code; could be classified as unreachable code if the policy allows.
- 2667..2691 ($8A5B): unreferenced despawn helper (ParkObjectOffscreen,
  DrawObjectSprites, clear objType/objState).
- Static-only unreferenced routines: Menu_QueueScrollColumn ($8D99),
  Menu_QueueScrollRow ($8DAE), Menu_LoadIntroChrPair ($8F98).
- 2512 ($89C0) and 16417 ($8011, bank 2) are stray RTS bytes.
- Bank 2/3 tile blocks: chunk boundaries match Chr_BlockPointers blocks exactly
  (24 entries; entries 2-9 and 11 share $865D). 32235..32752 is $FF fill.
- Each bank's 13 bytes after the $FFE0 stub hold 9 non-$FF bytes that differ per bank
  (bank 1: 17 20 10 00 04 20 00 A4 9D; bank 3: 75 00 00 01 01 42 00 20 0D); no reader.

## Unresolved meanings
- stageIndex 6 selects the ending path (Menu_InitAfterRide) but no stage stores 6
  directly (bank 10 only stores 7 = game over). Check how the cave win sets it
  (e.g. bounded trace of writes to $19 in scenario S7 after the boss).
- Menu_TypeNewsFlash checks joy1Held & Start once per character and ends the crawl;
  gameplay.md says Start did not skip the crawl at runtime. Check with a held Start
  during the crawl (joy1Held is updated in NMI, so the code path looks live).
- nmiFlags bits $10 (cleared by Menu_LaunchSelectedRide) and $20 (set by
  Menu_DrawFullScreen) have no reader in the fixed bank.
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
