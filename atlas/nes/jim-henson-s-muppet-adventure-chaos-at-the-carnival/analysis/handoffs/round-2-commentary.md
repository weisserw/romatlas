# Round 2 commentary handoff

- **Status: complete** for current-source readability on pass-002. This is not final editorial acceptance; the audit was not run and `editorial_audit` stays pending.
- **Checkpoint:** pass-002 (maps/pass-002.json = maps/current.json, 100.00% classified, 0 unknown). A fresh commentary baseline was prepared on it (commentary/baseline.json, phase1-state.json, before/; 1426 scaffold entries).
- **Round-1 preservation:** the entire round-1 commentary (pass-001b) is at analysis/round-1/commentary/. It was copied and diffed identical before commentary/ was re-prepared. No earlier copy existed, so nothing was overwritten.
- **Verification:**
  - `commentary.py verify`: byte_identical=true, ok=true (commentary/verification.json).
  - `commentary.py read`: reading-after.asm refreshed.
  - tools/check.py: TOTAL 0. It checks for placeholders, address-like names (same regex as the audit), routines without a header and data chunks without a note.
  - input/game.nes is unchanged (sha256 70da1ab5...968c).
- **Classification and readability are separate gates.** Classification is 100% (pass-002) and was not changed here.

## Scope and method
1. **Carry by physical range** (commentary/tools/carry.py):
   - 790 regions are identical in (start, end, kind) to round 1. They kept their reviewed text.
   - 347 changed spans (43,602 bytes) were regenerated from the pass-002 listing. Round-1 labels were re-inserted at their physical offsets, and round-1 comments were carried as marked drafts.
   - Round-1 equates that pass-002 now defines as labels were dropped. Two of them pointed one byte past the new map label, because their consumers skip a pad or backdrop byte. Their immediates are now `#<(Menu_ColourSets+1)` and `#<(Cave_PaletteSets+1)`.
2. **Mechanical help for new code:**
   - Operand symbolization (tools/symbolize2.py): 916 operands.
   - Decoding of the 164 redirect word lists (tools/wordlists.py).
   - The build was byte-identical after each step.
3. **Six area workers**, each with byte-identical private builds:
   - menu: banks 0-3
   - car/river: 4/5/12/13
   - maze: 6/7
   - space: 8/9
   - cave: 10/11
   - fixed: 14/15, plus ram.inc

   Each worker rewrote every carried span. In those spans, every new routine now has a descriptive name, a purpose header and a mechanism detail where nontrivial. Branches use `@` locals named by condition or effect. Every data region has a format, role and consumer note, with tentative prose where needed. Each worker also scanned its whole files for stale "unclassified / probably code / lead" text and applied the redirect corrections. I integrated the work, moved `menuTimer` into ram.inc (the fixed bank uses it), checked samples and re-verified.
4. **review.json:**
   - The scaffold is intact, and all 1426 entries are reviewed.
   - There are 1722 units, all reviewed. Of these, 246 are continuation units for code regions with no label.
   - `review_round` marks which records carry round-1 credit unchanged (1, 791 entries) and which were invalidated and redone (2, 635 entries).
5. **Redirect corrections applied:**
   - car goal handler 37065..37124, the only writer of CAR_STEP_GOAL;
   - stale 9-word car list;
   - $9DEA 12-record placement copy;
   - cave: 30 spawn pointers; $A5EC-$A60B is code whose reads are page-cross dummy reads (L015); HUD list from 91676;
   - VRAM helper entry $E95B;
   - SFX script engine, replacing the L002 "object dispatch" premise;
   - $956B is the space stream table;
   - Space_ScreenSpawnPtrs has 34 entries;
   - menu colour sets start at $8F36;
   - sprite-layout header bytes 1-2 are never read;
   - only words 0-3 of Maze_ItemTemplates are reachable.

## Examples
- **Space (bank08.asm), the largest new code:**
  - All 27 type handler lists are labelled (Space_ShipHandlers, Space_GoalHandlers, ...).
  - About 1,170 bytes of list-reached handlers are named, e.g. Space_GoalStateInit, Space_GoalCountBurst, Space_GoalStateWaitTouch.
  - Stage-local aliases: spaceChargerKills ($02E0), spaceGoalBursts, spaceFlashOff.
  - Stage goal mechanics are documented: 10 hovering chargers unlock the type-16 goal, 20 bursts, then the key is touched, giving keysCollected bit 2 and modeStep 5.
- **Fixed bank:**
  - NotePeriodTable and MusicStreamTable with a readable list of stream ids.
  - SfxType0..21Script lists, SfxTypeNRecords envelope blocks and SfxTypeNEnvelope step stubs.
  - The 28 `Jmp<Target>` stubs at $D02D-$D080.
  - DrawPendingTextBlock ($E95B), UploadVramBlock and AwardStageKey.
  - New shared RAM vramCopySrc/Addr/Len replaces misread `keysCollected+1/+3` operands.
- **Car:**
  - Car_StateGoalReached and Car_StartGoalMusic.
  - All 16 state lists (Car_EmptySlotStates ... Car_GoalStates).
  - Car_StaleStateList / Car_StaleStateInit, noted as static-only.
  - The car and river music streams are labelled by channel.
- **Cave:**
  - All 19 handler lists, e.g. Cave_PushBossHandlers and Cave_DiverHandlers.
  - List-only player states: Cave_PlayerHurt, Cave_PlayerKnockback, Cave_PlayerEndingWait, ...
  - Cave_EndingStreamCopies: byte copies of fixed streams 1-3.
- **Menu:**
  - The unreferenced helpers $8C46-$8D5D are named after their bank-4 counterparts.
  - "DR. GRUMP" is drawn as block $1B, a 1x10 tile map at $948F placed by the four-key layout. The string-pool copy at $8406 is an unused leftover.
- **Maze:**
  - Maze_UnusedLevelRecords (records 32-36) and Maze_UnusedWallLists.
  - The type state lists are labelled.
  - Maze_ShowLevelInScore is unreferenced; it looks like a debug aid.

## Unresolved meanings
These are tentative in the source, with detail in commentary/notes/*.md and commentary/uncertainties.md:
- **Object type roles in every stage** are inferred from handler code only.
- **No reader found:** unreadParamA/B, nmiFlags bits 4/5, and the 16 bytes after Space_TypeHandlerLists.
- **Other round-1 questions still open:**
  - no writer of stageIndex 6 was found;
  - whether NEWS FLASH honours Start;
  - the push boss's 256-hit nudge;
  - the maze final-level item cells.
- **New static readings that need a runtime check:**
  - Space charger/goal init stores its timer through a non-slot X (it lands in $0258, so the hover is 256 frames).
  - Space_GoalJitterPosition writes $0410.
  - SfxLoadEnvelope takes the frame count only from the block's first record.
  - Only 6 of the 7 type-15 SFX records are played.
  - SfxType12/13Retrigger INC the write-only SQ2_HI.

## Structural questions for redirect
Physical ranges and the suggested bounded checks are in the notes.
- **cave.md:** proposal CAVE-83 lists sprite layout $AAF6 as unreferenced, but Cave_FlyerDescend loads it through an immediate pair. Its reach field should be "referenced". This does not change classification.
- **fixed.md:**
  - DPCM record 6 (114728..114732) addresses data overlapping the code at $D000, so it is probably unused. Watch dmcNote for the value 6.
  - Music ids 7, 9 and 13-19 have no constant `ldy` user.
  - No map yet of which stage starts each SFX type.
- **car.md:**
  - The 26-word high spawn-pointer table depends on the last page $99.
  - Bank 5 layouts $A45A/$A5AF have no reference.
- **river.md:**
  - Route-table rows 32/33.
  - 12 unreferenced placement lists.
  - The unused tile block at $AC88.
- **maze.md:**
  - Read-watch the four generic no-reader blocks (53063..53067, 53208..53213, 53544..53554, 56363..56366).
  - Read-watch level record 0 (59106..59184) to settle which record bytes are read.
  - Maze_LinkToNextLevel reads the HUD list as a level table.
- **space.md:**
  - The three runtime checks above.
  - Whether slot 15 stays at type 0.
  - The no-reader data at $8606, $94A4 and $B972.
- **menu.md:** blocks and maps that no bank-0 placement list uses; the 3 zero bytes at $8952-$8954.
- **All areas:** the lone RTS bytes follow the L014 rule (medium confidence).

None of these block classification or readability.

## Remaining gaps
- Current-source readability: none.
- Still outstanding as separate gates: the final editorial audit and archive acceptance (`commentary.py audit` not run; `editorial_audit` pending). Lead L016 (semantics and reachability) stays open.

## Files
- Source: commentary/source/ (bank00-15.asm, ram.inc, hardware.inc, game.asm)
- Reading copy: commentary/reading-after.asm
- Records:
  - commentary/review.json
  - commentary/progress.md
  - commentary/uncertainties.md
  - commentary/notes/{fixed,menu,car,river,maze,space,cave}.md
- Tools: commentary/tools/ (carry.py, symbolize2.py, wordlists.py, fill_review*.py, BRIEF-r2.txt, carry-report.json)
- Round-1 archive: analysis/round-1/commentary/
