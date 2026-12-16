# Round 1 - commentary handoff

Status: COMPLETE for current-source readability (not editorial acceptance, not whole-ROM
semantic certainty). Classification unchanged: 100% classified (Code 15837, Data 16164,
Padding 783, CHR 8192); commentary does not change the map.

## Scope and checkpoint
- Prepared with `scripts/commentary.py prepare` from maps/current.json = maps/pass-001.json
  (sha256 cb1f7eef73c98449e2a5b0851115d9ca6bac8cd537e3241aa6806bc43c3e53dc), 360 regions,
  first commentary round (nothing to preserve). Frozen: commentary/before/, reading-before.asm.
- Covered: every classified byte range $8000-$FFFF plus header/CHR notes - all 360 review
  scaffold entries reviewed, 561 units. No remaining ranges.

## Verification
- `commentary.py verify`: ok=true, byte_identical=true, source game.asm sha256
  78ca85b468807acc4311e46ee1dcbba4f1e944a0ab7aa4b66f782a03adafad70.
- Reading copy refreshed: commentary/reading-after.asm (`commentary.py read`).
- editorial_audit left pending (final acceptance only); audit not run.

## How the source is maintained (important for later rounds)
commentary/source/game.asm is produced by commentary/tools/annotate.py from the frozen
before/game.asm + commentary/tools/spec/*.txt (R routine, B branch, C/N comments, V RAM,
F record layouts, D data labels, Y text-buffer alias). Edit the spec, then run
`python3 commentary/tools/annotate.py && python3 commentary/tools/review_update.py` and verify.
On a changed map, the spec carries by CPU address (NROM, fixed banks); annotate.py asserts
that every spec address is still an instruction start / data address.

## Readability assessment (examples)
- Nmi ($82B7) -> GameFrameLogic ($83BB): the whole frame pipeline reads as named calls
  (PlayerUpdate, SpawnEdgeEnemies, ObjectsThink, ObjectsMove, ..., boss and bonus sets).
- PlayerUpdate ($89F0): gravity via JumpCurve, flight toggle on B, tile probes
  (GetTileAtScreen; metatiles >= $59 solid), right-scroll with page carry into PartIndex and
  the part-5 gate (MidGateOpen).
- Objects use `Objects+OBJ_Y,x`-style field symbols; items `Items+ITEM_FLAGS`, boss shots
  `BossShots+BSHOT_*`, OAM `OamBuffer+n*OAM_SIZE+OAM_X`.
- Data: L-003 block split into MetatileTiles, StagePageLists, ScreenPagePointers,
  PlayerSpriteLayout, MetaspritePointers, ObjectPlacements, EdgeSpawnPointers, PowerItemPaths,
  LastPage* tables, PlatformLayouts; L-004 block into ItemPageLists, ItemLayoutPointers,
  ItemTiles, SpecialItemPositions, AltItemPositions.
- Mid-instruction entries labelled: DisableRendering ($8614), DisableNmi ($861F),
  EnemyBoxSlot1 ($AA02).

## Unresolved meanings (details: commentary/uncertainties.md)
SceneStep script $AFE3-$B0C6 has no caller (possible ending); $00 ScrollStatus intent;
SkyPaletteAux reader; LivesEnabled ($06FF) never cleared; ObjectAux5F8 role; enemy identities
per object type; boss mechanics not runtime-confirmed; data sub-table tail extents.

## Questions for redirect (evidence-policy: structural/reachability, no reclassification needed)
1. L-001/L-006: is SceneScriptFrame ($AFE3) an ending? Check for an RTS-trick or table
   reference to $AFE2/$AFE3 and run a bounded scenario with StagesCleared / LoopStageOffset
   patched high (e.g. $5C large) through a stage-11 clear; watch execution at $AFE3.
2. Bonus B entry by falling (PlayerFall, $89D5-$89E0): confirm with a bounded fall-into-pit
   scenario that EventFlags $02 starts bonus B in a normal stage.
3. Boss fight ($D4A5 BossLogic, stages 2/5/8/11 last page): a bounded run to the last page of
   stage index 2 would confirm the throw-item/stun reading and promote static boss code.
4. L-005 audit still open (constant-flag branch boundaries); commentary found no conflict at
   the data/code joins it touched (e.g. $8F96, $A7C3, $AC3A, $B0A1).
5. $06FF LivesEnabled: any writer other than reset? (search showed none in classified code.)

## Deferred work
- Final editorial cleanup/audit (archive acceptance) - not in this phase.
- Per-byte decoding of ScreenPageData, music stream contents and metasprite tile lists.
- Runtime confirmation of tentative names listed above.

## Toolkit
TK-002 added (missing feature: NES commentary baseline lacks target/RAM labels; data labels
outside `.org` are file offsets). TK-001 unchanged. Toolkit not modified.
