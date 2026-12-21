# Round 1 commentary handoff

- Status: **complete** for current-source readability (not final editorial acceptance; audit not run).
- Checkpoint: pass-001b (maps/pass-001b.json), baseline unchanged; commentary/baseline.json was not re-prepared.
- Verification: `commentary.py verify` gives byte_identical=true, ok=true (commentary/verification.json, 2026-12-20 ~23:21 UTC). input/game.nes is unchanged (sha256 70da1ab5...968c). commentary/reading-after.asm is refreshed.
- Classification is unchanged at 66.81%. Readability and classification are separate gates.

## Scope covered
- All 16 bank files in commentary/source/, plus ram.inc, hardware.inc and game.asm:
  - Descriptive routine, branch, RAM and constant symbols.
  - A purpose header on every routine, plus a mechanism detail on the nontrivial ones.
  - A note on every Data/Unknown chunk.
- commentary/tools/check.py reports TOTAL 0. That means no Lbb_/Dbb_/ram_ placeholders, no address-like names (same regex as the audit's naming check), no routine without a header and no chunk without a note.
- Interrupted work was assessed and kept, as it builds byte-identical and spot-checks passed:
  - banks 0-3, 6, 8, 9 and 12-15 were already complete;
  - banks 4/5 and 10/11 had names only;
  - bank 7 had no annotation.
- This invocation finished banks 4, 5, 7, 10 and 11.
- review.json:
  - The scaffold is intact: 1144 entries, all reviewed, with summary and source.
  - It also holds 1059 routine and data units, all reviewed.
  - editorial_audit is still pending.
- Details are in commentary/progress.md.

## Examples
- Bank 7 layout (commentary/source/bank07.asm):
  - Maze_SpriteTiles' 100-tile copy runs through the level tables.
  - Maze_LevelRecords holds 78-byte records: 32 are referenced and 5 are unreferenced, at $B092-$B217.
  - $B218 is the maze-frame placement list.
  - New label Maze_FirstLevelWalls; bank 6 now loads it as `#<Maze_FirstLevelWalls` instead of numeric immediates.
- Car: Car_TypeStateLists lists every type's handler list. Pointers into unlabelled data inside chunks stay numeric, with the target address in a comment.
- Cave:
  - New constants CAVE_PB_* name the push-boss states.
  - Cave_LoadCaveBgChr was renamed Cave_LoadSpriteChrBlocks, because it fills pattern table 0, which holds the sprites.
- Shared fix: spawn records are [type, y/4, x/4], Y first, as read by SpawnObjectFromTable and ResetObjectPosition. ram.inc and the bank 0, 6 and 15 comments said X first.

## Unresolved meanings (tentative in source)
These are listed per stage under "Unresolved meanings" in commentary/notes/{fixed,menu,river,car,cave}.md, with a summary in commentary/uncertainties.md. The main ones:
- **Object type roles in every stage:** inferred from handler code only.
- **No reader found:**
  - unreadParamA/B ($90/$91);
  - nmiFlags bits 4/5;
  - carStageFlag5, riverInitFlag and mazeInitFlag;
  - caveBossHitMark.
- **No known writer:** nothing found that writes stageIndex 6 (the ending).
- **Behaviour to check:** whether the NEWS FLASH crawl honours Start; the push boss's 256-hit nudge (cavePushDelay starts at 0).
- **Likely unused content:**
  - the car rival car (type 2), which no spawn table uses;
  - exit-table rows 31/32 in the cave;
  - river route rows 32/33.

## Structural questions for redirect
The notes give these with physical ranges and suggested checks:
- **commentary/notes/fixed.md:**
  - 118845..118929, the $D02D jump-stub tail;
  - lead L002 mislabels the SFX script engine and lists (127052..128042);
  - music stream bounds for L001;
  - unread tables at 125357..125421 and 124985..124989;
  - the $ED45 zero template.
- **commentary/notes/menu.md:**
  - jumpPtr step tables at 39..65 and 104..142;
  - text and placement data (L003);
  - unreferenced helpers at 3158..3438 and 2667..2691.
- **commentary/notes/river.md:**
  - handler lists by type;
  - orphan list 101929..101945;
  - unreferenced code fragments;
  - music streams 102183..103341;
  - unused tiles 109720..110905.
- **commentary/notes/car.md:**
  - code inside an Unknown chunk at 37065..37119 (goal handler, the only writer of CAR_STEP_GOAL);
  - the 16 state-handler lists;
  - about 20 unreferenced code fragments;
  - 12 stray RTS bytes;
  - bank 5 sprite-layout and block-map bounds.
- **commentary/notes/cave.md:**
  - handler lists for types 2-15 and 18;
  - motion templates;
  - unreferenced code in both banks;
  - music streams $9BE2-$A474 crossing into bank 11;
  - "Data; Observed" chunks over code at 91664..91698 (suggested: a bounded trace of the reader);
  - the bank 11 table map.
- **New in bank 7** (physical offsets):
  - 58236..58384 holds sprite layouts in the observed format, so it could be classified as layouts.
  - 60162..62011 and 62075..64093 continue the level records and wall placement lists, including 5 unreferenced records and 5 unreferenced lists.

## Remaining gaps
None for current-source readability. These stay separate and outstanding:
- whole-ROM classification (43508 unknown bytes);
- the final editorial audit / archive acceptance.
