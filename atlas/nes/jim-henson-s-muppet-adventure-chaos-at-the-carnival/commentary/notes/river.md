# River (banks 12/13) commentary notes

Status (round 2, map pass-002): bank12.asm and bank13.asm fully named and commented;
build.py --own OK byte-identical; check.py 0. Physical offsets below are file offsets.

Resolved by pass-002 / redirect r1-a (round-1 questions removed): the 10 handler lists
(now River_*Handlers), the orphan list $8E19 (River_UnusedTypeHandlers, unreferenced),
unreferenced code fragments (River_RestorePaletteBackup, River_MoveObjectBeyondSide,
River_SteerTowardPlayerY, River_DebugShowGroup, River_ClearRowBuffer,
River_SetupSprite0High/Low, River_ClearAttrShadow), stray RTS bytes, motion templates,
music streams (River_Music*Stream), spawn/placement tables, block defs
(River_BlockDefs), colour sets (River_ColourSets, paletteSetPtr = base+1), block maps,
sprite layouts (River_SpriteLayouts, River_ObjectLayouts).

## Open structural questions (redirect)
- River_NextGroupTable ($955A, 103786..103922): every row holds 4 equal entries, so the
  riverBranch choice never changes the route. Row 32 -> 6 and row 33 -> 1 look odd.
  Bounded check: run/edit until spawnGroup reaches 32 and watch the next group.
- Spawn record bytes $9624-$9653 and $96CC-$96D1 and 12 placement lists (0, 5, 11, 15,
  19, 21, 25, 27, 30, 34, 38, 39 of River_PlacementLists) have no pointer.
- 109720..110905 ($AC88): count $4A + 74 CHR tiles, same format as River_BgTileBlock,
  no reader in banks 12/13; probably unused tiles.
- Generic, unread: $8712-$871B (10 bytes), $8730-$8740 (17 bytes), $8B14 (19 bytes,
  layout-shaped), $A748 (3 bytes), 2 $FF bytes at $A49E. 112010..114672 is $FF fill.

## Unresolved meanings (tentative)
- nmiFlags bit 4 (cleared on stage exit, $8266) and bit 5 (set by River_DrawAllColumns)
  have no shared NMI_* names. Redirect r2-a: no reader of either bit in any addressing
  mode (see hardware.inc after NMI_FRAME_DONE).
- missSeqStep: river writes 0 when the player dies and $FF when the respawn starts; no
  river reader.
- riverInitFlag (stageVar10) is written 1 at init and never read in banks 12/13.
- Object type roles are tentative from code: 3 swirl, 4 patroller, 5 power refill,
  6 extra ride, 7 chaser, 8 leaper, 9 key (key confirmed by scenario R1-river-key).
- River_PlayerHitOffsetX/Y are added with ADC without CLC (carry leaks in): a quirk.
- The miss path compares a constant (lda #0 / cmp #2 / cmp #0): looks compiled out.
- Select during play exits the ride to the menu (modeStep 2) without using selectGuard.
- River_DelayLoop length/purpose around the HUD split is tentative.
- Spawn records here are [type, y/4, x/4] (Y first), unlike the fixed SpawnObjectFromTable.

## Suggested shared-name notes (not edited; ram.inc is not mine)
- River meanings of stageVar0-6/10-12 are river* aliases at the top of bank12.asm.
- PPUCTRL bit 4 (background pattern table $1000) has no shared constant
  (PPUCTRL_BG_TABLE suggested); PPUMASK left-column bits $02/$04 likewise.
