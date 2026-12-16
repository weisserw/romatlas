# Round 2 — redirect handoff (attempt r02-a)

Status: **done.** Ready leads were found. They change provenance and commentary only. There is no
classification change. ROM not declared complete.

## Input and identity
- Input checkpoint: commentary-003. Its map is pass-002 (sha256 ef836d6b...).
- ROM classification: 100.00% (131088 / 131088 bytes classified; 0 bytes unknown). The unknown complement is empty.
- This redirect made no changes to the ROM, map, state.json, source or toolkit.
- Research is in analysis/redirect/r02-a/ (see README.md there). r01-a was not touched.

## Findings
1. **Reduced-confidence items** (about 200 data bytes plus the 7-byte $848B code prefix).
   - Static check: weak_refs.py scanned every absolute and absolute-indexed operand in all Code
     regions. None reaches these windows. The near misses all have bounded index domains:
     - Lvl1Wave* $8F1B-$8F27: index is capped by `cpx #4`.
     - LevelEventPtr $FF3D/$FF45: indexed by CurLevel.
     - PrgBankSelectTable $FFF0: indexed by bank 0-7.
   - Word, lo/hi-immediate and return-address-push scans found only coincidental byte matches.
   - Runtime check: none of the r02-a runs fetched an instruction from any data byte (0 non-code fetches).
   - Result: nothing contradicts the current classification and nothing new supports it.
     Classification stays unchanged. Nothing is proposed.
2. **Sound command $64.** Every channel of songs 1-7 (23 channels) ends with `$64 lo hi`, which loops
   back to the channel start (cmd64_walk.out).
   - A natural run fetched all 11 instructions of SndCmd64_GotoPattern ($8472-$8488) when the level-0
     song looped at about frame 1810. The run was the options snapshot, then START, then level 0 with
     no input and no edits (cmd64_natural.json).
   - $848B-$8491 (SndSetTimerAdvance) was never fetched and has no reference. Its status is unchanged.
3. **$0547.** In a natural traced window (LevelSetup plus about 370 frames of level 0) it was written once
   ($FF) and never read. The static operand scan finds no reader (ram_operands.py). Its role is still
   unknown.
4. **TileHitCounters.** Natural level-0 play decremented counters $0581-$0583 (counter 3 reached 0)
   while Dirk walked the drawbridge planks.
   - The Hit_Class28 entries for level 0 are VRAM $234E/$234F.
   - The zero-count branch $C77C was not fetched in the window.
   - **Comment error:** the code adds 6 to the table index when CurLevel == 0
     (`ldx CurLevel / bne / adc #6`). The source says "index +6 outside level 0", which is backwards.
5. **Bank-6 assumption.** I attributed reads by streaming Instruction and Read events together
   (bank6_attrib.json, artificial L1/L5 windows).
   - These fixed-bank reads hit physical bank 6: `lda $989F,x` ($D3E3), `lda $9997,x` ($D3E9),
     `lda $BE9C,x` ($F91E) and `lda $BEC5,x` ($F923).
   - `lda $990F,x` ($F6B5) hit bank 5, which matches its O-line.
   - Not observed in these windows: PalettePtrTable $8798 (read only during fades), $BE93 and
     $81E2/$81EA (read only at level load). Those links remain a static assumption.
6. **L-025 RAM contract (gameplay shortcut).**
   - DirkCollide returns early, and KillDirk does nothing, while DirkDying ($070C) is nonzero and
     DirkActive ($039D) is nonzero. So writing $070C=1 every block makes Dirk invulnerable. The camera
     still follows Dirk and auto-scroll as usual.
   - Level 5: warp to checkpoint 2, enable god mode, hold right. The camera reached $03FE.
     - Lvl5Event_03FE ran: phase $63, then the dragon boss spawned.
     - NmiBank4Hook ($F15A/$A551) and NmiHookTileWriter ran.
   - Daggers did no damage in god mode, even with the boss HP patched to 1 for 900 frames.
   - Clearing the boss actor's active flag ($03A2+$0D) let the game's own code set BossDefeated and
     LevelGoalFlag. Walking to the right edge then went through LevelComplete, CurLevel became $63, and
     the CONGRATULATIONS ending appeared.
   - Level 2: warp to checkpoint 3, enable god mode, set Type1KillCount=2. Lvl2_FinalPairUpdate then set
     LevelGoalFlag and the level exited to the level-6 hub.
   - Across these runs, 448 opcode offsets in 36 Static code regions were fetched. These are artificial
     scenarios.
7. **Unreferenced Static routines** (ScriptStepD, Lvl2Event_Unlisted86F8/870B, DisableNmi,
   DeactivateAllActors, SndSetTimerAdvance): none was fetched in any run, and no entry evidence was
   found. Their code classification still rests on decoding and routine shape, as accepted in round 2.

## Ready leads (analysis/leads.json)
- **L-025, artificial provenance.**
  - Change: upgrade the Static opcode offsets in analysis/redirect/r02-a/new_coverage_r02a.json
    (offsets → R02A-S3 and R02A-S4) to Observed, labelled as artificial.
  - Split regions at instruction boundaries, as in round 2, and verify that every offset is an
    instruction start.
  - Impact: about 440 offsets, mostly bank-4 level-5 handlers $A038-$A59F, NmiBank4Hook,
    NmiHookTileWriter, LevelComplete and fixed-bank helpers.
  - Classification change: 0 bytes.
- **L-026, natural provenance.**
  - Change: set $8472-$848A (SndCmd64_GotoPattern) to Observed, from the natural scenario R02A-S2.
  - Commentary: replace "whether any song uses $64 has not been checked" with the loop-goto finding.
  - Replay: scripts/cmd64_natural.py 600 (about 4 minutes).
- **L-027, commentary only.**
  - Fix the Hit_Class28_Table "+6" note.
  - TileHitCounters: describe them as per-tile counters, observed on the level-0 drawbridge planks.
    At 0 the tile blocks: HitStopFlag and DirkHitFlagsB bit 1.
  - $0547: change the wording to "no reader statically or in a natural trace".
  - 05_bankctx.txt: cite the observed bank-6 reads for $989F/$9997/$BE9C/$BEC5, and keep $8798, $BE93
    and $81E2/$81EA marked as assumed.

## Decision
**One narrow disassembly → commentary cycle is warranted.**
- L-025 and L-026 are supported map provenance edits, and only the disassembly phase may make map
  edits and checkpoint them.
- L-027 corrects a factual error in the commentary.
- Classification is already complete, so the cycle should be small:
  - Disassembly: apply the provenance changes, validate, make checkpoint pass-003, then hand off.
  - Commentary: regenerate from pass-003, apply L-026 and L-027.
  - Then go to the final editorial audit and acceptance.
- No further redirect research is planned unless the cycle produces new questions.

Commentary-improvement items for the final audit, in addition to the above:
- About 690 address-only labels remain.
- Immediates for bank-6 rows ($84D4, $85DC, $8544) are still numeric.
- Internal record boundaries inside the documented data ranges are not labelled.

## Rejection review (compact; evidence-policy.md)
- **Reclassify any reduced-confidence data window as code, or narrow its bounds.**
  - Decisive evidence: weak_refs.out (no operand reaches the windows), 0 non-code fetches in r02-a,
    and the byte content ($FF terminators, $C0 runs, row masks, byte-identical stale copies).
  - What this rules out: any code entry from the decoded code in any bank, and any execution in the
    scenarios exercised.
  - Strongest competing reading: an unknown owner piece or state that reads these bytes as data. That
    is consistent with the current generic-data role.
  - Outcome: no proposal. The remaining gap is semantic (which owner) and does not affect
    classification.
- **$848B-$8491 as code.**
  - Decisive evidence: no reference of any kind; never fetched; it decodes cleanly into
    AdvanceSeqPtr using the driver's own operands.
  - What this rules out: a known entry. It does not rule out code.
  - Competing reading: data. But 7 bytes that decode exactly into the following routine's boundary
    have no data interpretation.
  - Outcome: keep Static code at confidence 0.6. No test is left beyond finding an entry.
- **Defeat the level-5 boss with daggers.**
  - Decisive evidence: HP=1 plus B attacks for 900 frames in god mode did no damage
    (l5_boss_defeat_hp1.out).
  - Likely cause: weapon hits are probably suppressed while DirkDying is set. This is an untested
    inference.
  - Outcome: defeat was forced through the active flag instead. A natural defeat is provenance-only.
    Stopped.
- **Level-3 boss.** Not attempted. The same god-mode contract applies from the L3 checkpoint $0A00. It
  is deferred as provenance-only with diminishing value, not because a prerequisite is missing.
- **Natural entry of the unreferenced Static routines.** Raw word scans, lo/hi immediate scans and
  push-return scans found nothing. Their structural claim does not depend on reachability. Stopped
  because no evidence source remains.

## Scenarios
I added the following to analysis/scenarios.json:
- Two natural scenarios:
  - R02A-S1: level-0 watch of $0547 and TileHitCounters.
  - R02A-S2: music loop.
- Two artificial scenarios:
  - R02A-S3: level-5 boss, then level-5 completion, then the ending.
  - R02A-S4: level-2 completion to the hub.
- Checklist entries:
  - Level-5 boss: visited.
  - Level-2 completion: visited.
  - Level-3 boss: deferred.
- Reusable snapshot: analysis/redirect/r02-a/snapshots/snap_l5_bossroom_god.json.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged). With 1 CPU, tracing runs at
about 3 fps. This is a performance note only.
