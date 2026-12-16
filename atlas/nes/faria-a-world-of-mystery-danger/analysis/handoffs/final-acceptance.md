# Final acceptance (editorial audit), 2026-12-09

Status: **audit passed**. Final editorial review recorded in commentary/review.json (`editorial_audit.status = reviewed`).

## Scope
- Input: checkpoint pass-003 (262160/262160 bytes classified, analysis/handoffs/round-003-disassembly.md) and the verified
  round-3 commentary (game.asm sha dc468a1d…, analysis/handoffs/round-003-commentary.md).
- Reused round-1..3 review credit. No whole-source reread. Work covered the round-3 "remaining editorial issues":
  - a sample of short-routine headers per bank,
  - legacy misfit names,
  - generic data notes,
  - truncated review.json summaries,
  - uncertainties.md consistency.
- Method unchanged: edit commentary/annotations.txt, then run tools/cmt/gen.py (source generator) and tools/cmt/review.py
  (inventory). The toolkit was not modified. Nothing was published or archived. input/game.nes is unchanged.

## Audit result
`commentary.py audit` returned:
`ok: true, byte_identical: true, reviewed_regions: 1157, reviewed_units: 1428, editorial_audit: true`
(commentary/audit.json). The reading copy commentary/reading-after.asm was refreshed.

The first audit attempt failed with "code region lacks reviewed units: region-149". 683 continuation entries had no unit,
so each now carries a split record of its containing reviewed routine (`split_of`). The count is 745 routine units plus
683 split records. This mismatch with workflow.md is reported as TK-005 in analysis/toolkit-issues.md.

## Verification hashes
- input/game.nes: e08b1f735d54a42846e17e2b4ce735430f57f9bf06d455c1f70a9d815eadf896 (unchanged).
- commentary/source/game.asm: 6e35950fcbb57d5d00dfb1879f30e947ed9115a927c348326d899f8da08462dd. It rebuilds
  byte-identical (audit and verify).
- commentary/review.json: b8bc5420…; commentary/annotations.txt: 8bdf3f75….
- maps/current.json = maps/pass-003.json = analysis/state.json: 683479f5825a262ca5a175a04d0d63fe680a73c562b63cfd5bcb41a6640ecf36.
- Re-checked with the configured binary (/root/romatlas/target/release/romatlas):
  - `map validate --rom input/game.nes maps/current.json` gave `{"ok":true}`.
  - `verify --generated generated/pass-003 input/game.nes` gave `{"byte_identical":true,"ok":true}`.

## Renames and fixes
- Renames. These are the same addresses; older records keep the old names.
  - EndingSequence -> OpeningScroll (bank 3 $BCE9, FAR_OpeningScroll).
  - IntroViewPan -> EndingWalkViewPan (bank 2 $B138).
  - MenuSetAttrYesNo -> MenuSetAttrCopyTarget (bank 1 $B85E). This also corrects a misreading: MenuSetAttr group 2 is the
    copy-target slot list, and group 3 (YES/NO) is handled inside MenuSetAttr.
  - The $95 byte in SelectSlotPrompt and MenuSetAttrCopyTarget is now the local alias CopyCandidateCount (TowerIndex reused).
- Data notes. Nine generic data blocks that phase 1 called "no direct absolute references found" turned out to have
  consumers that build the pointer with immediate operands. They now have role notes and names, and the consumer headers
  use those names:
  - CompanionFrames (bank 3 $B07E)
  - PushBlockTiles (4:$8E06)
  - WeaponSpriteRecords (4:$930D)
  - ProjectileFrames (4:$A5E8)
  - StoryScreenTiles (6:$8E9F). DrawStoryText draws a 30x32 nibble-tile picture, not text, and its header was corrected.
  - MessageRecords (6:$90D1)
  - SubPaletteColours plus palette sets (7:$DAE9/$DD89)
  - SongHeaderTable plus music scripts (7:$E6B5; 17 songs)
  - SfxScriptPtrs plus effect scripts (7:$DF8B; 33 effects)
  
  The structural classification is unchanged.
- Short-routine sample, with all banks checked:
  - "See X" headers were replaced with specific ones (BuildTerrainWindowDown/Left/Right, AttrPairQuadrant1-3/Top/Bottom/
    Left/Right).
  - Raw zero-page addresses in 33 headers were replaced by RAM names (AreaId, LocationId, TilePhase, PalFadeStep,
    FeatureCode/DoorKind, RandomCounter, WinY:WinX and others). Script: analysis/final-acceptance/headers.py.
- review.json:
  - Unit summaries are now whole-sentence summaries of up to about 300 characters, never cut mid-word. " ..." marks a
    continuation in the source.
  - Data entries summarise their own source note instead of a generic sentence.
  - 57 units changed relative to round 3 and are marked `revised: final-acceptance`.
  - The scaffold is intact. The round-3 review is preserved at analysis/final-acceptance/review-round-003.json.
- commentary/uncertainties.md now covers the renames, the data consumers, the write-only variables (no unknown ranges
  remain) and the remaining unresolved generic blocks.

## Residual semantic uncertainties
These are documented and are not classification gaps. See commentary/uncertainties.md.
- Generic data with no consumer found:
  - bank 1 $8000-$86E3
  - bank 5 $93C6-$93D9 and $98CA-$98DE
  - bank 7 $FAE6-$FB03 and $FFD7-$FFF9
  - the unresolved remainders of larger referenced blocks
  
  The immediate-pair search is loose, so a missing hit does not prove there is no consumer.
- Unverified details: internal field layouts of the newly identified blocks, how many palette sets and messages are
  actually used, and the picture StoryScreenTiles shows.
- Not established:
  - which boss uses BossAiThreeParts, and the names of item $60 and item 5
  - story event $F7 (InitAfterReset)
  - the mapping from conversation pages to events
  - the dual readings of GameFlags1 bits 1 and 4
  - ForcedBattleMode after bosses
- Reachability of the 16 unreferenced fragments and the 5 dead RTS bytes is not claimed.
- Window banks for fixed-bank code are assumed (annotation W).

## Deferred gameplay milestones
- Bosses $F1, $F3, $F4 and $F5 were not reached at runtime. This is blocked by TK-004: NES `emulator.memory.write` cannot
  edit cartridge WRAM $6000-$7FFF, where this game keeps HP, equipment and progress flags.
- The ending and bosses $F0, $F2 and $F6 were reached in redirect r002-a (artificial scenario).
- Optional checks once TK-004 is lifted:
  - a $F1 or three-part-boss fight with and without item $60
  - a $F6 fight noting SelectedItem
  - a trace of event $F7 on NEW GAME

## Artifacts
- Source: commentary/source/game.asm (generated from commentary/annotations.txt by tools/cmt/gen.py).
- Reading copy: commentary/reading-after.asm.
- Inventory and audit results: commentary/review.json, commentary/audit.json, commentary/verification.json.
- commentary/uncertainties.md, commentary/progress.md, analysis/toolkit-issues.md (TK-005).
- analysis/final-acceptance/ (headers.py, review-round-003.json).
- Prior handoffs: analysis/handoffs/round-003-commentary.md, analysis/handoffs/round-003-disassembly.md.
