# Final acceptance (round 2, commentary editorial audit)

**Status: COMPLETE.** `commentary.py audit` passed.

## Scope
- Checkpoint: pass-002 (maps/pass-002.json, sha256 0255081..., 100.00% classified, 0 unknown).
  The map was not changed and the baseline was not re-prepared.
- The existing round-2 commentary was reused, along with all its review credit
  (analysis/handoffs/round-2-commentary.md). Only these were revisited:
  - material touched by lead L018;
  - concrete editorial findings.
- Not edited:
  - input/game.nes (sha256 70da1ab5... unchanged);
  - maps;
  - analysis/progress.md;
  - the toolkit.

## L018 items applied (C1-C10)

| Item | Change | Where |
|---|---|---|
| C1 | stageIndex 6 is written by the cave ending (Cave_PlayerEndingWait). | ram.inc `stageIndex`; bank00 `MENU_STAGE_ENDING`; notes/menu.md; uncertainties.md |
| C2 | Start ends the NEWS FLASH crawl (runtime-confirmed). The round-1 note was a TK-005 artifact. | bank00 Menu_TypeNewsFlash header; notes/menu.md; uncertainties.md |
| C3 | Charger hover is 256 frames via $0258=$78 (runtime, edited snapshot). The goal init has the same pattern, static only. | bank08 Space_ChargerStateInit / Space_GoalStateInit; notes/space.md |
| C4 | Only DPCM notes 1/2/3/5 are played. Records 0/4/6 are never selected; record 6 overlaps code at $D000. | bank14 DpcmSampleRecords; notes/fixed.md |
| C5 | Music ids 7, 9 and 13-19 have no starter (all 64 call sites use immediates). | bank14 MusicStreamTable; notes/fixed.md |
| C6 | Added the SFX starter inventory by stage. Type 9 is never started; slots 0 and 2 never get a type. | bank15 SfxScriptTable and SfxType9Script; notes/fixed.md |
| C7 | Layouts $AAF6 and $AAE3 are referenced; 11 records remain unreferenced. This records the CAVE-83 correction; the r1-a proposals file is unchanged. | bank11 Cave_SpriteLayouts; notes/cave.md |
| C8 | The nudge first happens on the 256th strike, then on every strike. The defeat is the post-strike slide past world X $C0. Removed "probably effectively unused". | bank10 cavePushDelay, Cave_PushBossHit, Cave_PushBossStunned; notes/cave.md |
| C9 | Maze_CtrlWaitClear is the level link. Recorded the level-$1E item cells and the final-key path (observed from an edited start). Noted under Maze_LinkToNextLevel that the link actually used is Maze_CtrlWaitClear. | bank06; notes/maze.md |
| C10 | unreadParamA/B and nmiFlags bits 4/5 have no reader in any addressing mode. | ram.inc; hardware.inc (after NMI_FRAME_DONE); notes/fixed.md, car.md, river.md, menu.md; uncertainties.md |

- I grepped notes/, uncertainties.md, the source and review.json summaries for stale statements. Patterns: "no writer", "did not skip", "256 hits", "effectively unused/dead", "12 left", "not checked at runtime", "computed Y". None remain.
- analysis/handoffs/round-2-commentary.md keeps its original wording as a historical record.
- L018 is marked `consumed` in analysis/leads.json, with an attempt record.

## Editorial review findings and fixes

**Symbol names**
- Scanned every symbol definition that contains a digit. All remaining digits are meaningful:
  - stream, type, bank and entry numbers;
  - sprite-0 and slot numbers, square 1/2;
  - the generic per-stage `stageVarN` frame documented in ram.inc.
- **Fixed:** `carStageFlag5`, a name derived from the stageVar5 offset, was renamed to `carUnreadStartFlag` in bank04.asm and notes/car.md.

**Inconsistent operands**
- **Fixed:** Maze_CtrlWaitClear used a raw `cmp #$1e`; it now uses MAZE_FINAL_LEVEL.
- No other raw final-level or stageIndex immediates were found.

**Mechanism explanations**
- I listed code units of 60 bytes or more whose summary is under 70 characters. Only Space_LaunchPlayerShot qualified.
- **Fixed:** its header now explains the +4/+4 start and the direction index (objWorkC & 7).
- check.py reports 0 placeholders, 0 address-like names, 0 uncommented routines and 0 unnoted incbins.

**review.json**
- Source line references were refreshed after the edits (1,008 refs).
- Summaries of the edited units were regenerated from the source comments.
- Hand-written summaries were used where the source comment is over the 400-character extract, or sits on a sibling label: DpcmSampleRecords, Cave_SpriteLayouts, SfxScriptTable and InitUnreadParams.
- Tools: commentary/tools/refresh_review_final.py and final_summaries.py.
- The scaffold (1,426 entries), units (1,722), statuses and review_round values are unchanged.
- editorial_audit is recorded as reviewed, with these findings.

## Audit result
`python3 /root/romatlas/scripts/commentary.py audit <workspace>` passed on the first run:
- ok=true, byte_identical=true
- reviewed_regions 1426, reviewed_units 1722
- editorial_audit true

## Verification
- The audit ran a fresh build. commentary/verification.json shows byte_identical=true and ROM sha256 70da1ab5..., identical to input/game.nes.
- commentary/reading-after.asm was refreshed by the audit at 02:30:48 and contains the new text.

## Remaining gaps
None for classification (100%) or current-source readability.

## Outstanding non-structural questions
These are reachability only; no claim depends on them:
- **Boss strikes:** the push-boss and final-boss strikes have not been seen in unedited play. The push-boss defeat was observed only after a forced strike ($0233=8).
- **Maze final level and space chargers:** both were reached only through edited starts.
- **Space goal init:** the misplaced timer store is inferred statically.
- **Read-watches not done:** the maze/space no-reader generic blocks and the maze level-record layout offsets (notes/maze.md, notes/space.md).
- **Hardware effects and leftovers:**
  - The effect of the SfxType12/13 `INC SQ2_HI` on hardware.
  - Space_GoalJitterPosition writing $0410.
  - Space slot 15 staying at type 0.
- **L019** (provenance refinement) remains deferred.
