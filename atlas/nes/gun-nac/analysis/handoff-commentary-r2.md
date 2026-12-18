# Handoff: commentary round 2

Status: complete for all 2130 regions of pass-002. Not interrupted, no ranges remain.

Verification: `commentary.py verify` reports byte_identical true; reading-after.asm was
refreshed afterwards. game.asm sha256 79c59452...ea9b. The ROM hash is unchanged.
`audit` was not run and `editorial_audit` is pending.

## Carried
- Round 1 is kept whole in analysis/round-1/commentary/ (hashes in analysis/round-1/sha256.txt).
  The new baseline was prepared from pass-002 and verified before any note was applied.
- Notes are keyed by bank and CPU address, so names, comments and review text follow the physical bytes.
- 2006 of 2130 regions have the same extent and kind as in round 1; 1830 of them kept their summary.
  The other 124 regions have a new extent. Every review entry was filled again from the new source.
- Global labels: 149 from round 1 are gone and 165 are new. This counts renames and new table labels together.

## Changed (L-007)
- Items 1-11 of handoff-redirect-r1.md section 2 are applied.
- Names that the pictures contradict were replaced after reading the code. Main results:
  volcano and crater group, rabbit and carrot group, match and matchbox group, HandsBoss with SpiralShot,
  OctopusBoss with OctopusTentacle, GiantRabbitBoss, WoodenFigureBoss, GoldBar group, CoinMachine with AimedCoin,
  ExtendingCoinStack, StationaryBuoy.
- VehicleBoss and BeckoningCatBoss replace vaguer names. Most other "vague" rows keep their name and say in a
  comment what the object is drawn as.
- The wrong-bank table in tools/apply.py is gone, because the pass-002 views made it redundant. One forced bank
  is left: 2:$866D, where the original program itself reads a table whose bank may not be mapped.
- Round 1 statements corrected: instrument 0 is a plain tone; DpcmSampleTable has six records from 0;
  the NMI exit reads the zero page, not the stack.
- KillRankBonus, FloorTurretHealth and SplittingShell are described as faults seen in runs, with values.

## Newly written
- Headings for code split by pass-002: LoadStageRecord, InitLivesScoreAndWeapons, ClearStageState, SetupStageMap,
  SetupStageObjects, MainLoopStageEngine, MainLoopObjects, StopSoundCallDriver, NmiSoundUpdate, NmiExit.
- Data: FaceFlashColors, StageClearSprites, StageStartSprites, UnusedJapaneseSpritesA and B, UnusedStatusBytes.

## Checks over the whole source
| Check | Round 1 | Now |
| --- | --- | --- |
| Address-derived names (toolkit check) | 0 | 0 |
| Bare numeric memory operands | 0 | 0 |
| Runs of 60+ instructions without a comment | 0 | 0 |
| Runs of 30-59 | 184 (6710) | 183 (6671) |
| Flag immediates named | 557 of 707 | 557 of 707 |
| Split-pointer scanner hits | 158 | 162 |

- The four new scanner hits are sprite coordinates in DrawContinueCursor (F:$E487-$E499), not a pointer.
  The other 158 are the pairs judged coincidences in round 1; they were not reread one by one.
- Runs of 30-59 were not reread in this round.
- Sample-read in the final render: the hands, giant rabbit, vehicle, wooden figure and cat bosses, rabbit launcher,
  volcano, coin machine, ship departure, stage record loader, main loop, NMI exit, score and hitbox tables, sprite
  lists at E:$DA55. No misplaced comment was found; two wordings were corrected. This was a sample, not a full reread.
- `UnusedFill06` and similar names for padding carry the bank number. They come from round 1 and were left.

## Unresolved meanings
See commentary/uncertainties.md: 23 unpictured types, tentative pictures, unused tables, routines without a caller,
four sounds without a request.

## Questions for redirect
1. F:$F022 `adc $00,x` after `tsx`: is the zero-page read real, and which byte does it take? One bounded run answers it.
2. Can the 23 unpictured types be spawned for a picture (not $2C-$2F)? Priority: $5C, $65, $75, $B1, $B2, $B4, $CE, $CF.
3. E:$DADE, nine bytes: does anything read them? A read watch in normal play would help.
4. E:$DABC and $DACD: nothing found selects these two Japanese sprite lists.
5. Are character banks $63-$64 selected when the other two bombs are used?
