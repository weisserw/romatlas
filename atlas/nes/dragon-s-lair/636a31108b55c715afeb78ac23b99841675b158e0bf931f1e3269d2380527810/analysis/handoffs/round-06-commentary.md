# Round 6 — commentary handoff

Status: **done.** All currently classified source is commented with consistent symbols. The final editorial
audit is still reserved for acceptance.

Map: pass-006, 100.00% classified (131088 / 131088 bytes), 0 unknown. Commentary made no classification change.

## Baseline and carry-over
- The map changed since commentary-006 (pass-005 → pass-006). The round-5 commentary tree was copied to
  analysis/round-5/commentary/ and checked with `diff -r` (identical) before the old tree was removed.
- Fresh baseline from pass-006 (`commentary.py prepare`, 1062 scaffold entries). tools/, progress.md and
  uncertainties.md were restored from the preserved copy.
- The first regeneration differed from round 5 only in the split/upgraded region headers: $D631/$D642,
  $DC8E/$DC98/$DCA5, $DCFF and $DD15. Evidence-text-only changes do not reach the source. The carried labels
  inside the split regions were re-checked and are unchanged.
- To regenerate everything (generators in order, then annotate.py and gen_review.py): run
  `commentary/tools/regen.sh`. Then run `commentary.py verify .` and `read .`.

## Changes (notes 76_round6.txt, generators gen_bganim_desc.py, gen_state_graph.py, gen_frames.py)
- **L-035 (source side).** The MapRecordsL5 doc now describes the $A245 finding:
  - The scan reaches $A245 once CameraX is past 624.
  - It tests the bytes as a type-$FF record. X is $81FF because the high byte is borrowed from MapRecordsL6.
    Width is $F0 and height 0.
  - That record never matches, and it also stops SeekMapRecords.
  - The reads were seen only in an artificial run (rw_l5boss.json).
  - uncertainties.md is updated to match.
- **L-036 provenance.** Region notes now cover the seven new or upgraded regions:
  - The natural R05A-S2 two-player and music-toggle fetches.
  - Why $D642-$D649 (the swap-back tail) and $DC98-$DCA4 (the music-on path) remain Static.
- **Optional notes from the disassembly handoff, all applied:**
  - LiftStepsLvl2 ($F51E): new label and doc, with symbolic immediates in Lvl2Event_0310. Its first pair overlaps
    LiftSounds entries 3-4. That pair is skipped, because StartLiftMechanism sets LiftState to $FF.
  - HubExitLo/Hi: new doc. Entries 4-7 point at code at $F5B3. The stored index values make it probable that
    those entries are never used.
  - The $FEC9-$FF3C tail is now labelled CheckpointsL1/L2/L3/L5.
- **Corrections.**
  - LoadLevel checkpoint records are 9 bytes, not 8.
  - The ActorStateGraph doc wrongly said a pointer follows an animation list's $FF; it now says the list ends with
    a single $FF.
  - The $FF4D region note now names the CHR block lists ChrBlockListL0-L7 (new labels).
- **Backlog.**
  - Actor state graph: 260 states and 157 animation lists, walked from 57 roots, are labelled
    (ActorState_xxxx / ActorAnim_xxxx). Each has a one-line structure note: its animation, end successor and
    transitions. Lists that are later entry points into a longer list are marked as such.
  - Frame records: all 268 are labelled (DirkFrame_xx / EnemyFrame_xx) with frame ids, flags, hitbox ids and piece
    count. Eight records have a second $FF that is never read.
  - BgAnim lists: the 4 lists placed only by level descriptors are labelled.
  - Local labels: 13 renamed. The `_AddSignedOffset` labels were the non-negative side of the add and are now
    `_AddPositiveX/Y/...`. HighScoreScreen_NormalColor was actually the highlight branch.

## Verification
- `commentary.py verify .`: ok, byte_identical=true. game.asm sha256
  ab6efd4577171161ca4eb5960803a595d702048d55ad0c26a4bc2910b2802ec8.
- `commentary.py read .`: ok. reading-after.asm refreshed (27033 lines).
- `python3 run.py checkpoint commentary-007`: ok, byte_identical=true. Map sha256 cc21b124..., identical to
  pass-006 and analysis/state.json.
- input/game.nes unchanged (sha256 636a3110...).
- review.json: 1062 scaffold entries reviewed (Code 851, Data 211); 1799 units reviewed; editorial_audit pending.

## Scope and readability assessment
Covered: **yes.** All classified source is commented with consistent symbols; the pass-006 changes are applied.

Remaining editorial items for the final audit (none block the handoff):
1. About 200 local labels keep exact-mechanics names (_HiByteDone, _Return, _WaitNmi, _CompareDone, single _Loop).
   This is a documented convention (file header).
2. Documented by range only: SpritePieceGfx bitmaps/tile lists, BgAnimData frame records and tile bytes, and CHR
   stream internals.
3. Two raw RAM operands remain, both commented.

## Questions for redirect
None new. Still open from earlier rounds: the StepList_8742 loader, and natural entry for the unreferenced Static
routines.

Toolkit: no toolkit issues found (analysis/toolkit-issues.md unchanged).
