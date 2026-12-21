# River (banks 12/13) commentary notes — worker "river", wave 2

Status: bank12.asm and bank13.asm are fully named and commented; build.py --own gives OK
byte-identical; check.py reports 0 issues. Physical offsets below are file offsets.

## Structure / classification questions for redirect
- Object handler lists are classified Unknown but are clearly 2-byte pointer lists read
  by River_RunObjectState ($845E) through River_ObjectHandlerLists ($86C2, 10 types):
  type 0 99380..99386, type 1 inside 100140..100189 ($8741-$874C), type 2 100978..100984,
  type 3 101058..101074, type 4 101216..101232, type 5 101368..101378 ($8BE8),
  type 6 101415..101427, type 7 101541..101555, type 8 101740..101756 ($8D5C),
  type 9 101894..101910. They contain targets of code currently marked Static only.
- Orphan handler list 101929..101945 ($8E19) is not referenced by the type table
  (looks like an unused object type). Suggest: classify as data, unreferenced.
- Unreferenced code fragments inside Unknown blocks (could be classified code, no caller):
  98638..98650 ($813E restore palette), 99353..99365 ($8409 objXPos |= $80),
  101703..101740 ($8D37 Y-axis steer twin), 103394..103422 ($93D2 debug: spawnGroup
  shown in scoreDigits+6/+5; $93E3 rowBuffer clear), 103599..103631 ($949F/$94AF two
  sprite-0 setups with entries Y=$2E/$B8), 103775..103786 ($954F clear attrShadow).
- Single $60 (RTS) bytes after JMPs at 100003, 100029, 100040, 101241, 101609, 101638,
  101865: unreachable, probably assembler leftovers.
- Motion templates at $8444 (99412..99438) and $84B2 (99522..99540) are read via
  auxPtr immediates; I added zero-length labels River_EmptySlotTemplate /
  River_ZeroTemplate at the chunk starts (no byte change).
- Bank 13 labels added at chunk starts: River_HudPanelPlacement ($A3CF, 107487),
  River_SpriteLayouts ($A542, 107858). Block definitions ($A3DC, blockDefPtr) and colour
  sets ($A455, paletteSetPtr) start mid-chunk, so those immediates stay numeric with
  comments. A label split of 107487..107512 at 107500 and of 107612..107696 at 107621
  would allow #<Label there.
- 109720..110905 ($AC88): count byte $4A + 74 CHR tiles, same format as
  River_BgTileBlock, but no reader found in banks 12/13 (only a $AC88 byte pattern in
  bank 6, probably coincidental). Probably unused tiles.
- 112010..114672 is $FF fill; 114685..114698 filler noise.
- Music: River_LocalStreamPtrs ($8F15) word 0 = $0000 unused; streams $8F1D (sq1),
  $909E (tri), $91E0 (sq2) span 102183..103341. Could be classified as music streams
  (same format as lead L001).
- River_NextGroupTable ($955A, 103786..103922): every row holds 4 equal entries, so the
  left/right branch choice (riverBranch = 2/3) never changes the route. Row 32 -> 6 and
  row 33 -> 1 look odd (maybe unreachable rows). Check: run until spawnGroup reaches 32.
- River_SpawnTablePtrs: 33 words $95E2-$9623, the 33rd ($9622) points to $9654 (all
  $FF records), and records at $9624 precede the first pointed record ($9684); bounded
  check of which groups exist (spawnGroup max) would settle table lengths.
- Spawn records in this bank are [type, y/4, x/4] (Y first), unlike the fixed
  SpawnObjectFromTable [type, x/4, y/4].

## Unresolved meanings
- nmiFlags bit 4 (cleared on stage exit, $8266) and bit 5 (set by River_DrawAllColumns)
  have no shared NMI_* names; their NMI consumers should be checked by the fixed worker.
- missSeqStep: river writes 0 when the player dies and $FF when the respawn starts; no
  river reader. The shared tentative name is acceptable.
- riverInitFlag (stageVar10) is written 1 at init and never read in banks 12/13.
- Object type roles are tentative from code: 3 "swirl" (pulls the player sideways,
  palette-rotated), 4 patroller (knock-back + damage), 5 power refill, 6 extra ride,
  7 chaser (sets power 0 = instant miss), 8 leaper (hidden behind background, leaps,
  damages only during its splash), 9 key (sets keysCollected bit 0, stage clear).
  A bounded runtime look at the sprites of each type would confirm names.
- River_PlayerHitOffsetX/Y are added with ADC without CLC (carry from the previous
  routine leaks in): a quirk, documented in place.
- The miss path compares a constant (lda #0 / cmp #2 / cmp #0) before taking a ride:
  looks like a compiled-out option; always takes one ride.
- Select during play exits the ride to the menu (modeStep 2) without using selectGuard.
- River_DelayLoop length/purpose around the HUD split is tentative.

## Suggested shared-name notes (not edited; ram.inc is not mine)
- ram.inc stageVar4 note "river invincibility timer" confirmed (riverInvincibleTimer).
- River meanings of stageVar0-6/10-12 are listed as river* aliases at the top of
  bank12.asm; the coordinator may mention them in the ram.inc stage-scratch comment.
- MMC1 control $1C (one-screen lower page) could become a shared constant next to
  MMC1_CTRL_DEFAULT ($1D, one-screen upper) if other stages use the same split.
- PPUCTRL bit 4 (background pattern table $1000) has no shared constant
  (PPUCTRL_BG_TABLE suggested); PPUMASK left-column bits $02/$04 likewise.
