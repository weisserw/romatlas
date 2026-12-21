# Round 1 redirect handoff (attempt r1-a)

**Recommendation: ready batch -> run disassembly round 2.**

- Status: complete for this redirect.
- The batch is a combined, evidence-backed proposal set. It covers 43,503 of the 43,508 unknown bytes.
- It also includes 3 Code->Data and 11 Data->Code corrections. These come from the space stream table and the cave page-cross shadow reads.
- 5 single-byte residuals remain. They are covered by the rule in L014.

## Scope and checkpoint
- Input checkpoint: **pass-001b** (maps/pass-001b.json), at 66.81% classified with 43,508 unknown bytes.
- Nothing was changed in the ROM, maps, state.json, commentary or the toolkit. This phase changed research and lead records only.
- Research directory: `analysis/redirect/r1-a/`, containing:
  - `tools/`
  - `evidence/`: promoted snapshots, captures, coverage and logs
  - `proposals-*.json`
  - `evidence-*.md`
  - `BRIEF-static-workers.txt`
  - `unknown-ledger-raw.json`: the exact unknown complement of pass-001b, 349 ranges
- Scratch is `analysis/redirect/r1-a/scratch/` (~0.4 MB). Disk has 23 GB free.

## Methods
1. **Unknown ledger.** `tools/unk.py` gave 349 ranges and 43,508 bytes. Every range now has a disposition through `proposals-all.json` or a residual.
2. **Music engine (L001 -> L007).** The format comes from the UpdateMusic* readers: 3-byte events; note >= $80 is control; $FE loops, $FF stops.
   - `tools/music.py` parses every stream pointer table: fixed $D3F9, car $9305, river $8F15, cave $9BD3 and space $956B.
   - Every stream chains contiguously and ends exactly at an established object.
   - Every note is < 88, the NotePeriodTable size. Every duration is >= 1.
   - Cave streams 4-6 are byte-identical copies of fixed streams 1-3.
3. **SFX engine (L002 premise rejected -> L008).** RunSfxSlot $EF5A with SfxScriptTable $F03C is the sound-effect script engine, not object dispatch. `tools/sfx.py` bounds it as follows:
   - 22 handler lists, each ended by SfxEnd $EFC2; the noise list ends at NoiseSfxDone.
   - 19 blocks of 8-byte envelope records, at the exact srcPtr immediates. Record counts come from the step bounds `cmp #3/#12/#6`; SfxBegin resets the step.
   - The step-handler stubs, plus 3 branch-target code continuations: $F0FC, $F18A and $F36C.
4. **Fixed-bank miscellany (L009), built with `tools/gen_fixed.py` and `tools/tile.py`:**
   - **$D02D-$D080:** 28 JMP stubs continuing the classified $D000 table. Their targets are routine entries, and a byte search found no JSR/JMP to them.
   - **Helper routines:** the stub-reached helpers $E8F2/$E8FA, $E934 and $ED00 tile exactly.
   - **Tables:**
     - GameModeTable tail;
     - NametableRowAddrs (values verified);
     - AttrPaletteBits row;
     - DigitTiles;
     - the zero template;
     - KeyBitMasks.
   - **Data and fill:** the "nmitestmessage" string and the $FF00 filler.
   - **Unreferenced helpers:** $E719/$E720. The $E720 byte hits are MMC1 `sty $E720` writes, not calls.
   - **Commentary fix:** the second VRAM helper's entry is $E95B, not $E957.
5. **Stage banks.** Four static sub-workers shared one brief (`BRIEF-static-workers.txt`) and verified the commentary notes plus every other unknown range: menu (0/1), car+river (4/5, 12/13), cave (10/11) and maze+space (6/7, 8/9). I then cross-checked their output independently:
   - Every proposed Code item tiles exactly with legal opcodes (`tools/tile.py`).
   - All 110 handler word lists point only at established or proposed code.
   - No two items overlap. `tools/combine.py` reports all conflicts, and each is intentional and listed below.
   - Item-level evidence is in `evidence-{menu,carriver,cave,mazespace}.md`.
6. **Runtime (bounded, artificial; `tools/exp_*.py`).** These runs exercised progression and gave coverage for disputed code, listed under "Scenarios visited".
   - Runtime coverage only shows execution in artificial scenarios. It does not establish natural reachability.
   - No executed opcode landed in any proposed Data item.

## Findings (ready leads; details in analysis/leads.json)

| Lead | Content | Unknown bytes | Items |
|---|---|---|---|
| L007 | NotePeriodTable 119641..119817, MusicStreamTable 119817..119871, fixed streams 119871..124320, car 37653..38877, river 102181..103341, cave 89059..91269, space table 71035..71038 (reclassify Code->Data) | 9,097 | FIX-01..07 |
| L008 | SFX script area 126861..128058 (table, 22 lists, 19 record blocks, stubs/continuations, 17 isolated $60 data bytes) | 864 | SFX-* |
| L009 | Fixed-bank miscellany (above) | 624 | FIX-08..24, FIX-RTS-* |
| L010 | Bank 0 (all unknown): step tables, PrintTextList records, string pool, NEWS FLASH, placement lists, block defs/maps, colour sets, sprite layouts, object tables, unreferenced helpers $8C46-$8D5E and $8A5B | 3,247 | MENU-01..48 |
| L011 | Car + river: 16 car / 11 river handler lists, car goal handler 37065..37124 (observed), layouts, block maps, spawn/route/placement tables, unreferenced fragments | 9,785 | CARRIVER-* |
| L012 | Cave: 19 handler lists, list-only player/ending code (observed), motion templates, spawn records (30 pointers), the bank 11 table map, code 91644..91676 replacing page-cross "Observed data" (L015) | 5,181 | CAVE-* |
| L013 | Maze + space: level records ($A6D2+78n, 37), wall lists, layouts, block maps, spawn tables, 27-type space handler lists and 1,173 bytes of list-reached handler code (151 opcodes observed) | 14,705 | MAZE-*, SPACE-* |
| L014 | Rule for 55 isolated $60 bytes. In a code stream after a terminator they become Code (unreachable RTS, medium); between data objects they become Data. This includes cave residuals 84400, 84426, 84437, 86326 and 88593. | 55 (5 residual) | - |
| L015 | **Verified.** The cave $A600-$A60B "Observed data" reads are page-cross dummy reads: all 980 reads are followed on the next cycle by a read at +$100 (`evidence/pagecross_reads.json`). | (corrects 11 bytes) | CAVE-75/76 |

Totals by kind are 39,997 Data and 3,506 Code bytes. By confidence, 42,191 bytes are high and 1,312 medium. Medium covers:
- isolated RTS bytes;
- stale or unreferenced fragments;
- unread tails;
- the car high spawn-pointer extent.

Each item can be accepted or deferred on its own.

**Intended conflicts with pass-001b** (all are flagged in `item.conflicts`):
- **FIX-07:** split Code region 70976..71038 at 71035; the 3 bytes become Data.
- **CAVE-75/76:** replace Data/Observed regions 91664..91668, 91669..91674 and byte 91675 with Code 91644..91676. The HUD list then starts at 91676.
- **Same-kind merges, no kind change:**
  - The river items RIV55-63 span existing Data/Observed chunks.
  - MAZE-72's terminator and SPACE-100's last window touch existing $FF-fill regions, with Data on both sides.

**Recipe for disassembly round 2.**
1. Load analysis/state.json.
2. For each item in `analysis/redirect/r1-a/proposals-all.json`:
   - split the regions listed in its conflicts;
   - map.annotate the item with its kind, its suggested label where given, Static provenance and its evidence string. Keep Observed provenance only where observed, and mark the runtime_r1a notes as artificial-scenario execution.
3. map.validate, save, export and checkpoint.
4. Ranges keep the physical [start,end) bounds and prg_banks stored on each item.
5. The generator scripts are `tools/gen_fixed.py` and `scratch/<area>/gen.py`. They rebuild the per-area JSON and re-check overlaps.

## Corrections to commentary and notes (for the next commentary pass)
- **L002 premise:** this is the SFX engine, not object dispatch.
- **Car:**
  - The car goal handler is 37065..37124, not ..37119.
  - The stale 9-word list is at 37124..37142, and its entries land on instruction starts.
  - The car $9DEA placement copy is a complete 12-record list.
- **Cave:**
  - The room spawn pointer table has 30 entries, not 31.
  - $A600-$A60B is code, and its reads are dummy reads.
- **Fixed bank:** the VRAM helper entry is $E95B.
- **Space:**
  - $956B is a stream table, not `adc FillerTail`.
  - Space_ScreenSpawnPtrs has 34 entries.
  - $8F3C-$92FD mixes code and tables.
- **Menu and maze:**
  - Menu colour sets start at $8F36, since the consumer skips the backdrop byte.
  - Sprite-layout header bytes 1-2 are never read: they hold self+3 or another layout's entry address.
  - Only Maze_ItemTemplates words 0-3 are reachable.
- **Menu strings:** the "DR. GRUMP" text visibly appears on the four-key select screen, but no pointer to the string at $8406 was found. The screen probably draws it from a text block map, which is still to be checked.

## Scenarios visited (analysis/scenarios.json R1-*; all artificial state edits, recorded with exact addresses and values)
- **Car goal -> key -> select (R1-car-goal-key):**
  - Edits: $0211/$02DA=$96, $1A=$0D, heading $02B1 &7=2, hold A.
  - Result: the goal handler executed (keys -> $0F), the "YOU FOUND THE KEY" screen appeared, and ride select returned with all keys.
- **Four-key select -> cave via the menu (R1-four-key-select-cave):** the fifth entry, "DR. GRUMP", appears and starts the cave.
- **Cave room 26, Grumpasaurus/push boss (R1-cave-push-boss-room):** edit $0211=25, clearing slots 2-7 on each room change. The boss spawned; it was not fought to completion because Kermit fell in the platform gaps.
- **Cave boss arena with Dr. Grump (R1-cave-arena-final-boss):** edit $0211=28, then walk right through room 29.
- **Boss defeat, ending and credits (R1-boss-defeat-ending):**
  - Edits: $02EB=1, then $0253=1, the hit flag. No natural shot landed in 720 frames.
  - Sequence: boss retreat, Kermit's ending walk, Miss Piggy descends, A press, "OH THANK YOU! ... TOOK YOU LONG ENOUGH!", then the development-team credits.
  - Snapshots: `evidence/arena_clean.json`, `boss_defeated.json`, `ending.json`.
- **Space last screen with the station boss (R1-space-last-screen-boss):** edits $0211=29, $02E0=10. The boss spawned; the stage clear was not reached in 600 frames.
- **River key (R1-river-key), which resolves the L006 dead end:** edit $0211=30. The key was collected and play returned to the menu.
- **Maze final level (R1-maze-final-level), attempted:** the $0211=$1E and $02E5=2 edits did not reload the level. Random walking found no item.
- **Read-trace check for L015 (cave):** confirmed the page-cross dummy reads.

## Rejected / negative results
- **L002 "object handler lists"** for $F03C: rejected. Handlers write APU registers, so this is the SFX engine.
- **Commentary claims corrected:** see the corrections above. Each sub-worker's `rejected` list holds the decisive evidence.
- **Random space play at screen 1** (`cov_space.json`): no new code. Space progress needs the screen edit.
- **Documented `emulator.input` button/pressed form:** has no effect (TK-005). All runs used `buttons`.

## Unresolved questions
- **Push boss:** whether its 256-hit nudge (`cavePushDelay` starts at 0) is effectively dead. It needs a fight with a hit counter watch.
- **Space and maze completion:** the space clear (type 16 last state) and the maze final key have not been observed.
- **Unreferenced items:**
  - **Status:** many items are unreferenced; they are static-only, not dead.
  - **Examples:**
    - menu credit strings;
    - cave $A8D9 list;
    - maze records 32-36;
    - river orphan list $8E19;
    - car rival code.
  - **Open question:** their natural reachability.
- **Pause and HUD:**
  - whether NEWS FLASH honours Start;
  - nmiFlags bits 4/5 consumers.

These are semantic questions, not classification blockers.

## Deferred work with reasons
- **Space clear and maze key:** deferred.
  - **Prospect:** low for classification. All space/maze unknown bytes are already proposed, and the space list code was observed.
  - **Missing fact for the maze:** the cell coordinates of the final-level items. The next recipe is to write the player position onto an item cell, or to enter level $1E through the level-link transition.
- **Pushing the push boss to defeat:** deferred because of reduced prospect. Its handlers are already classified or proposed, and a natural fight needs player positioning on platforms.
- **Natural (non-artificial) boss hit:** deferred. The player-shot aiming contract (Cave_PlayerShotReady/Flight) is not understood, and the artificial hit sufficed to reach the ending path.
- **ROM-wide audit for other page-cross shadow "Observed data":** done in bounded form. Of the 4 short Data/Observed regions sandwiched between code, only the cave pair are shadows; the other two are real tables (bank 2 $8011 RTS/table, $EC25 AttrUploadAddrLo).

## Toolkit (analysis/toolkit-issues.md)
- **New:** TK-005, a confirmed bug. NES `emulator.input` ignores the documented `button`/`pressed` form and releases all buttons.
- **Updated:** TK-004 gains a confirmed page-cross dummy-read consequence.
- **Still relevant:** TK-003, the slow trace. Traced runs ran about 20x slower, and the machine has 1 CPU.

## Lead bookkeeping
- Consumed:
  - L001 -> L007
  - L002 (premise rejected) -> L008
  - L003 -> L010
  - L004 -> L011/L012/L013
  - L005 consumed: progression visited
  - L006 resolved
- Produced: L007-L015. All are ready except L015, which is verified.
- The pass record is in analysis/leads.json `passes`.
