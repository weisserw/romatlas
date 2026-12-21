# Round 2 redirect handoff (attempt r2-a)

**Recommendation: commentary-only corrections** (lead L018). After that, run the editorial audit for final acceptance.

- No classification or boundary correction is proposed. No disassembly round 3 is needed.
- Status: complete for this redirect. This is not an interruption.

## Scope and checkpoint
- **Input checkpoint:** pass-002.
  - maps/pass-002.json, sha256 025508177a36d63cee5483771624cd47a9f8fac7697600ebb4fa300317f55234.
  - 100.00% classified: 131,088 / 131,088 bytes in 1,426 regions.
  - Exact unknown complement: empty (`analysis/redirect/r2-a/unknown-ledger.json`).
- **Not changed:** ROM, maps, analysis/state.json, commentary source, progress.md, toolkit.
- **Changed:**
  - analysis/leads.json
  - analysis/scenarios.json (scenarios R2R-* added; history notes on S1, R1-maze-final-level, R2-maze-final-key)
  - analysis/gameplay.md (appended section)
- **Research directory:** `analysis/redirect/r2-a/` (tools/, evidence/, scratch/). r1-a is untouched.
- **Proposed vs accepted bytes:** 0 proposed. Accepted classification is unchanged at 131,088.

## Methods
1. **Whole-map static consistency** (`tools/consist.py`, `tools/fallthru.py`; outputs in `evidence/*-pass-002.txt`):
   - Every Code stream was decoded from its region starts.
   - Checked that instructions tile, that no instruction straddles a Data region, and that every region start is an instruction start.
   - Checked that every relative branch, and every JSR/JMP whose target bank is resolvable, lands on a Code instruction start.
   - Checked whether any code stream can fall through into Data.
2. **Coverage cross-check** (`tools/covstatic.py`, output `evidence/covstatic.json`): 14 retained coverage files (r1-a, disasm-r2 and r2-a) checked against pass-002.
3. **Reference audit of "unreferenced / no reader" regions** (`tools/unref_audit.py`, `tools/immpairs.py`, `tools/xref.py`). Searched the pair banks plus the fixed bank for:
   - absolute and indexed operands;
   - JSR/JMP;
   - split immediate pointer pairs.
4. **Static writer and reader inventories:**
   - stageIndex, nmiFlags, unreadParamA/B and dmcNote;
   - all 64 StartMusicChannel call sites (fixed $D112 and the stage-local starters);
   - SFX type starters.
5. **Bounded runtime experiments** (`tools/exp_*.py`; budgets and edits are in analysis/scenarios.json R2R-*):
   - NEWS FLASH: three 2,000-frame power-on runs plus one traced run.
   - Space chargers: 700 frames with per-frame RAM polling.
   - Maze final level: about 700 frames, traced.
   - Push boss: about 900 frames, traced strike phase.

   Inputs used the `{"buttons":[...]}` form. Artificial edits are listed per scenario.

## Findings

### Structure: no contradiction found
- **Consistency checks.** 0 misalignments, 0 straddles and 0 region starts off an instruction start. Every branch and JSR/JMP target is a Code instruction start. 0 code→data fall-throughs: every code stream that is followed by Data ends in RTS, RTI or JMP.
- **One data read lands in code:** `lda $8C27,y` / `lda $8C28,y` at 35882/35888, in bank 4 Car_SetRivalHeadingSprite. Its target, 35895.., is Car_SetRivalHeadingVel. That routine is a JSR target at $8BE6, so the bytes are code. The read is the quirk already documented in bank04.asm; this is not a misclassification.
- **Coverage.** 14 runs and 21,000+ executed-opcode records: 0 executed opcodes outside Code instruction starts. 86 Static code regions (5,459 bytes) contain executed opcodes. That is provenance only, recorded as L019 (deferred).
- **Medium-confidence regions** (119 regions, 1,327 bytes at 0.6): no counter-evidence from any check above. They stay as classified; see the rejection review.

### Semantics and runtime (all feed L018)
1. **stageIndex 6 has a writer.** Cave_PlayerEndingWait (bank 10, phys 85640 `lda #6` / 85642 `sta $19`) stores CAVE_STAGE_CLEARED. It was also observed in r1-a (`analysis/redirect/r1-a/evidence/log_ending4.json`: stage 6 after A). The notes and uncertainties that say "no writer of stageIndex 6" are stale.
2. **Start ends the NEWS FLASH crawl** (`evidence/exp_news.json`):
   - With no input, modeStep 8 starts at frame 914.
   - With Start held, step 8 starts at 461 and step 9 follows at 468, after one character. Ride select comes at 518.
   - Pulsed Start also works.
   - The round-1 "Start does not skip" note is contradicted; it was probably a TK-005 input-form artifact.
   - Traced run: Menu_TypeNewsFlash 1056..1214 executed, 0 contradictions.
3. **Space charger hover timer confirmed at runtime** (`evidence/exp_space_poll_s30k0.json`, artificial snapshot plus $02E0=0):
   - Chargers in slots 5 and 6 enter state 2 with objTimer=0 while $0258=$78.
   - Each stays exactly 256 frames: f370→626 and f379→635.
   - Space_GoalStateInit has the same pattern: type 16 also uses palette 5, so X=23 and $0258. Goal init itself was not observed, because the snapshot was past it.
4. **DPCM records 0, 4 and 6 are never selected** (static):
   - All 64 StartMusicChannel call sites (fixed $D112 and the stage-local starters) load X and Y as immediates.
   - The DMC channel is only ever given fixed streams 0, 8 and 23, all via $D112. Stage-local starters give DMC stream 0.
   - The DMC note bytes in streams 8 and 23 are {1, 2, 3, 5}.
   - So record 6, the one overlapping $D000 code, is never played.
5. **Music ids 7, 9 and 13-19 have no starter.** No call site uses a computed Y. $D112 is otherwise reached only through the unreferenced JMP stub at phys 118845. These ids are static-only.
6. **SFX starters** (immediate stores to sfxType+1/+3; all starts use slot 1, except type 20 on slot 3):

   | Type | Stages |
   |---|---|
   | 1 | car, cave, maze, river, space |
   | 2 | car, river, space |
   | 3 | car, maze, menu |
   | 4 | car, cave, maze, river, space |
   | 5 | cave, maze, river, space |
   | 6 | maze |
   | 7 | car, cave, maze, river |
   | 8 | cave, maze |
   | 10, 11 | space |
   | 12 | river |
   | 13, 14, 15 | car |
   | 16, 17, 18 | cave |
   | 19, 21 | maze |
   | 20 (slot 3) | car, space |

   **Type 9 is never started** (its handlers are shared with type 21). Slots 0 and 2 never receive a type.
7. **CAVE-83 reach list is wrong twice.** Both layouts are referenced:
   - $AAF6: Cave_FlyerDescend immediates at phys 84724/84729.
   - $AAE3: burst sprite immediates at phys 87572/87577.

   11 records remain unreferenced. No other "unreferenced / no reader" region gained a real reference in the audit; all other hits are self-reads or reads from the region's own unreferenced code.
8. **Push boss** (static, plus an artificial forced strike, `evidence/exp_pushboss.json`):
   - A strike makes it slide; past world X $C0 it falls (state 9) and is gone (state 11). Observed within 10 frames of the forced strike; handler code 86744..87009 executed.
   - cavePushDelay starts at 0, so the 8-unit nudge first happens on the 256th strike. After that the delay is set to 1, so every later strike nudges.
   - The slide, not the nudge, is what pushes the boss off.
9. **Maze final level and key** (`evidence/exp_maze_final.json`, artificial):
   - The level link is Maze_CtrlWaitClear (spawnGroup++ when mazeLevelClear is set, then a redraw). Maze_LinkToNextLevel is not the link.
   - Writing spawnGroup=$1D and mazeLevelClear=1 reaches level $1E.
   - The three items sit at (28,56), (8,24) and (108,24).
   - The third item runs Maze_FinishStage: keys go 0→8, modeStep 5, then the key screen. The final-item template path 53599..53608 executed.
10. **unreadParamA/B and nmiFlags bits 4/5 have no reader** in any addressing mode (absolute, zp, indexed or indirect). Every nmiFlags read tests bit 0, 1, 3, 6 or 7.
11. **Type-15 SFX plays only 6 of its 7 records** (static control flow, cmp #6 after the step increments). The commentary is unchanged and correct.

## Ready leads
- **L018 (ready, commentary):** apply corrections C1-C10 below, rebuild byte-identical, then run the editorial audit.
- **No ready disassembly lead.**

## Corrections to commentary (L018)
- **C1:** ram.inc stageIndex comment: add "6 written by the cave ending (Cave_PlayerEndingWait)". Fix notes/menu.md and uncertainties.md ("no writer of stageIndex 6").
- **C2:** notes/menu.md and uncertainties.md: NEWS FLASH honours Start (runtime-confirmed). analysis/gameplay.md is already corrected.
- **C3:** bank08.asm, notes/space.md and uncertainties.md:
  - Mark the charger hover of 256 frames ($0258=$78) as runtime-confirmed (artificial snapshot).
  - The goal init is the same pattern, statically inferred.
- **C4:** bank14.asm DpcmSampleRecords and notes/fixed.md: only notes 1, 2, 3 and 5 are played, from streams 8 and 23; records 0, 4 and 6 are never selected.
- **C5:** notes/fixed.md and the MusicStreamTable comment: ids 7, 9 and 13-19 have no starter, constant or computed.
- **C6:** bank15.asm SFX lists: add the stage-starter table above; type 9 is never started; slots 0 and 2 are never started.
- **C7:** notes/cave.md and the Cave_SpriteLayouts comment: $AAF6 and $AAE3 are referenced; 11 records remain unreferenced. The r1-a proposals file is immutable; this note is the correction record.
- **C8:** bank10.asm Cave_PushBossHit/Stunned and notes/cave.md:
  - The nudge first happens on the 256th strike and then on every strike.
  - The slide past world X $C0 is the defeat.
  - Replace "probably effectively unused".
- **C9:** bank06.asm and notes/maze.md: final-level flow observed (artificial); item cells on level 30; Maze_CtrlWaitClear is the level link.
- **C10:** uncertainties.md: the scope of the "no reader" checks for unreadParamA/B and nmiFlags bits 4/5 (all addressing modes).

## Rejected / negative results
- **First space attempt** (`emulator.run_until` on PC $9032 from snap_stage2): aborted; no charger spawns early.
  - snap_stage2 with polling, 1,500 frames: no type 9 or 16 state change.
  - space_screen30 unedited: kills=10, so chargers never initialise.
  - Kept as controls: `exp_space_poll_s2.json`, `exp_space_poll_s30.json`.
- **A natural push-boss strike was not attempted.** The strike was forced by writing $0233=8.

## Scenarios (analysis/scenarios.json)
New entries:
- **R2R-maze-final-key** (visited, artificial). Closes the deferred R2-maze-final-key and R1-maze-final-level milestones: all four ride keys and the ending have now been reached through documented shortcuts.
- **R2R-news-start** (visited, natural).
- **R2R-space-charger-hover** (artificial).
- **R2R-cave-push-boss-fall** (artificial).

Reusable snapshots:
- `evidence/maze_level30.json`
- `evidence/cave_pushboss_room.json`

No milestone is now marked unvisited. Natural (unedited) boss strikes remain unobserved.

## Deferred work (with reasons)
- **Natural boss strike / player-shot aiming (L016 remainder).** Reachability only, 0 bytes. Prospect is low: r1-a's 720 frames of input gave no hit, and no structural or commentary claim depends on it.
- **Read-watches of maze/space no-reader generic blocks** (53063.., 53208.., 53544.., 56363.., $8606, $94A4, $B972) **and of maze level record 0.** These bytes are Data either way, and the audit found no reader in any form. One level's read-watch could only show that some offsets are read; it cannot prove the rest unused. Low commentary value.
- **SfxType12/13 `INC SQ2_HI` effect.** The missing fact is open-bus/dummy-write hardware behaviour, which the emulator is not documented to model exactly. Commentary already marks it uncertain.
- **Space slot 15 staying at type 0.** Static reading found no writer. Low value, no structural impact.
- **L019 provenance refinement.** Provenance only; a disassembly round is not justified.

## Compact rejection review (no classification proposal)
**1. Medium-confidence unreferenced code fragments**, e.g. 82222+12, 83759+55, 87756+24, 88747+37, 3379+12, 103599/103615+12.
- **Decisive evidence:** exact tiling to RTS; operands on known RAM with consistent semantics; byte-identical sibling routines in other banks (the rowBuffer clear appears in 6 banks, the sprite-0 setup copy loop in 7); 0 references in the audit; never executed.
- **What this rules out:** control-flow or execution contradiction. It does not rule out "data that happens to decode".
- **Strongest competing reading:** leftover data.
- **Why it fails:** that reading does not explain the cross-bank identical routines or the RAM semantics.
- **Remaining limit:** a natural caller does not exist. No revised test discriminates further.
- **Decision:** keep Code at 0.6.

**2. L014 lone RTS bytes.**
- **Competing reading:** each is a 1-byte data byte. Either reading leaves the byte classified.
- **Evidence:** no discriminating evidence exists in either direction.
- **Decision:** keep the rule.

**3. Data read into code at $8C27** (35882).
- **Competing reading:** 35895..35911 is a table.
- **Why it is rejected:** the target is a JSR target (`jsr $8C27` at $8BE6) and tiles as code.
- **Decision:** keep Code; the read is a quirk.

**4. Car_SpawnTablePtrsHigh extent** (39143+52, 0.6).
- **Evidence:** the extent rests on the last page $99. The neighbouring bytes are Data either way.
- **Decision:** a different extent would change only the label scope, not the code/data decision. Keep.

**Overall:** no revised inference or test yields a classification change. The next useful step is commentary-only.

## Toolkit
- No new toolkit issues (analysis/toolkit-issues.md is unchanged).
- TK-003 (slow tracing) and TK-005 (input form) still apply. TK-005 explains the round-1 NEWS FLASH mistake.
- A 560-frame single `emulator.step` with tracing on hit the 30 s execution timeout. Stepping 40 frames per call works; this is consistent with the documented limits.

## Storage
- r2-a is 8.9 MB: two snapshots of about 4.3 MB each, the rest small JSON and PNG files.
- 23 GB free on disk.
- scratch/ holds only small logs plus pre-edit copies of leads.json and scenarios.json.
- All romatlas servers started by this attempt have exited.
