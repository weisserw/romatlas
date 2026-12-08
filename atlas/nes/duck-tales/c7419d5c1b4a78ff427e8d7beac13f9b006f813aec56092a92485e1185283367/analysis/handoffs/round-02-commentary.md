# Handoff: round 2 commentary

Status: **COMPLETE** for all currently classified source (checkpoint round-02-disassembly; ROM
classification 131,086 / 131,088 bytes, only bank 3 $8512-$8513 unknown). Whole-ROM
classification is a separate requirement and is still 2 bytes short. Final editorial audit not
run (reserved for archive acceptance).

## Scope covered
- Map changed since round 1 (206d783e... vs 6cdba8a6...). The entire round-1 commentary was
  preserved at analysis/round-01/commentary/ (verified identical copy) before
  `commentary.py prepare` made a fresh byte-identical baseline. All 528 round-1 regions survive
  unchanged in the new map, so round-1 names/comments (commentary/notes/*.txt) carried by
  physical address and were re-applied with commentary/tools/gen.py to the new before/game.asm.
- New material (129 regions) commented: all new bank-7 code (section-scroll step routines
  $CA4A-$CC84, respawn path $DC68-$DD22/$DD4E, tails $D6CE/$E1EC/$E8DF/$FD96, uncalled routines
  $C183/$C18D/$C24F/$C2C8/$E521/$F321/$FF8D/$FF95), bank 4 $BE73, bank 6 $8893; data notes and
  labels for every new data region (CHR pages banks 0-4, LevelGfxBank tables banks 1-3, sound
  tables/headers/streams, screen records, messages, sprite/animation/text tables, spawn
  pointer/lists/templates, small handler tables, bank-7 tables, fills).
- Old material re-checked; concrete defects fixed (see Readability).
- Artifacts: commentary/source/game.asm (buildable), reading-after.asm (refreshed), review.json
  (529/529 reviewed, 894 units; editorial_audit pending), progress.md, uncertainties.md, notes/
  (new: r2_b7.txt, r2_data.txt, r2_labels.txt; b012.txt rewritten), tools/ (gen.py, review.py,
  show.py).

## Readability assessment
- 421 global code labels (all with header comments except promoted branch targets), 1,250 local
  labels, 291 data labels, 0 auto names (no Sub_/Data_/Lxxxx left). Generic locals: only 48
  `@return` on RTS; all 44 former @skip/@loop renamed.
- Every data region has a role/format note (or a labelled table whose format is at the consumer);
  fills and unreferenced blocks say so explicitly.
- Round-1 defects corrected: sound priority nibbles were swapped (music = low nibble, effects =
  high) and commands $FE/$FF swapped ($FE = StopEffects, $FF = StopMusic); PlayerDying /
  HandlePlayerDeath renamed RespawnRequest / HandleRespawn because codes $80-$86 are door warps
  (ObjType2F) to camera presets; stale "unclassified" remarks removed; ColumnPpuLow/High renamed
  MetatileRowPpuLo/Hi; VramListB narrowed and section-scroll staging buffers named.

## Checkpoint / verification
- Fresh `commentary.py verify`: ok, byte_identical=true (source sha256 3605eb1e...);
  commentary/verification.json and analysis/round-02-commentary-verification.json.
  `commentary.py read` refreshed commentary/reading-after.asm.

## Examples
- VerticalSectionScroll + SectionScrollSteps: 8-frame schedule per direction (row build, staged
  second half, neighbour half-rows into nametable $2000, CHR streaming).
- HandleRespawn: death ($87+) vs door warp ($80-$86, $85 = scroll lock + music 6) handling.
- SoundData note: music/effect header layouts and stream byte format.
- SpawnPtrTable/SpawnLists/SpawnTemplates and ChrSet/ChrStream record formats.

## Unresolved meanings
See commentary/uncertainties.md: object identities, code $85 (probably boss room), purpose of
neighbour half-rows in the section scroll, map 6 using bank 0 as LevelGfxBank, FramePtr entries
pointing to RAM $04C0, bank-4 $B840 spare record, $FFEC-$FFF9, sound stream boundaries.

## Structural questions for redirect
1. ObjSpeedTable ($F330) has one word, but bank-6 $ACEA calls SetObjSpeedXFromTable with A=1,
   reading $F332-$F333 (first bytes of the next routine, classified code). Check at run time
   whether entry 1 is used (bounded: break on $F312 with A=1) - overlap of data use and code.
2. Uncalled static code (no caller): $C183/$C18D, $C24F, $C2C8, $F321, $FF8D/$FF95 (0.8) and
   $E521 (0.6). A broader pointer/indirect-jump search could confirm or demote them.
3. Bank 3 $8512-$8513 remains unknown (needs a new evidence source).
4. LandGfxBankTable entry 6 = bank 0 (CHR pages at $B300-$BFFF): check whether map 6 ever calls
   GetMetatilePtr/BuildMetatileColumn (would read CHR bytes as metatiles).

## Remaining gaps
None in the current classified source. (Bank 3 $8512-$8513 stays unknown with an explanatory note.)

## Toolkit
No toolkit issues found (prepare/verify/read worked as documented). TK-001/TK-002 unchanged.
