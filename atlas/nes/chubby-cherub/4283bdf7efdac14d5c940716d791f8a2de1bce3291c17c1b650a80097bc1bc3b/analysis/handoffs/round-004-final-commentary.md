# Round 4 - final acceptance commentary handoff

Status: COMPLETE. Final editorial review done; `commentary.py audit` passes. Classification
unchanged at 100% (Code 15837 = Observed 14877 + Static 960; Data 16164; Padding 783; CHR 8192).

## Scope
- Checkpoint pass-003: maps/current.json = maps/pass-003.json = analysis/state.json (sha256
  7e3ef8bf...8c0b), equal to the round-3 commentary baseline -> existing commentary resumed, no new
  baseline prepared. All edits via commentary/tools/spec/*.txt -> annotate.py -> review_update.py.
- Prior review credit reused (456/456 scaffold entries, 643 units); no whole-source reread.
  Revisited material only for concrete inconsistencies found by targeted scans (address-based names,
  thin summaries, single-consumer variables, uncertainty coverage).

## Edits
1. L-012 applied (analysis/leads.json status applied): notes at GetItemLayout, ItemPageLists and
   @bonus_b_frame ($844F) - bonus-B overflow item records are never drawn or touched (no
   UpdateItems/CollectItem in that handler set; runtime r3-a1), StageRestart reloads Items; DrawLives
   and StatusRow2 - icon count = Lives (runtime 2 and patched 4).
2. Misleading name fixed: LoopStageOffset ($5C) -> ProjectileLifetime. Its only consumer is
   MoveProjectile; initial value 12 from InitPlayerVarsTemplate (+13), +8 per completed 12-stage loop.
3. Address-based names with established roles: ObjectAux5F8 -> BoxUsedFlags; ObjType13Logic /
   ObjHandler_Type13 -> ObjVerticalHomer / ObjHandler_VerticalHomer; @clear_380 / @clear_5f8 /
   @find_aux -> @clear_boss_shots / @clear_box_flags / @find_free_box.
4. Text tables decoded with the font fixed by PauseText (blank + "PAUSE"): TitleMenuWord(2) =
   " PLAYER" / " GAME" (title menu "1/2 PLAYER GAME"), StageGroupTiles0-3 = "FOOD", "TIME", "GAU",
   "JEWEL" (intermission captions for stage groups 0-2/3-5/6-8/9-11; "GAU" meaning unknown).
5. In-source uncertainty for every uncertainties.md "Still open" item (ScrollStatus RAM note,
   MoveProjectile/ProjectileLifetime, ObjHandler_* block header, sound starter header).
6. commentary/uncertainties.md: "Resolved in round 4" section (L-012 items); life-icon item removed
   from "Still open"; rename cross-references added.

## Audit result
`python3 /root/romatlas/scripts/commentary.py audit <workspace>`: ok - reviewed_regions 456,
reviewed_units 643, editorial_audit true, byte_identical true (commentary/audit.json).
editorial_audit in commentary/review.json = reviewed, with findings notes.

## Verification
- Fresh `commentary.py verify`: ok, byte_identical=true, game.asm sha256
  62cc7191ab50a0d6f5d870158e93b27887c422b251a81df2f0888c9798088059 (commentary/verification.json).
- Reading copy refreshed: commentary/reading-after.asm (sha256 83fbbcfd...3db6).
- `romatlas map validate --rom input/game.nes maps/current.json`: {"ok":true}. input/game.nes
  sha256 unchanged (4283bdf7...bc3b).

## Residual uncertainties (commentary/uncertainties.md "Still open"; mechanics exact in source)
ScrollStatus intent (only bit0 tested); projectile lifetime growth as difficulty scaling
(interpretation); enemy identity per object type; music/SFX identities (names by caller); "GAU"
caption meaning; game identity hypothesis not used for naming. Unreachable code (SceneScript*,
ObjWanderOrJump/ObjProbeAbove, SfxUnusedCE81/CE8C, SoundUpdateIfDemo, LivesEnabled=0 arms) is
documented as such; 960 Static code bytes remain Static (provenance only).

## Readability assessment
All classified source has descriptive routine/branch/RAM/field/constant names (330 global, 589
local labels; no Sub_/Mid_ fallbacks; only raw operand is the documented `ldy $18a2` skip trick),
routine headers, data-format notes and tentative prose where meaning is inferred. Minor style
residual: 41 RAM/field equate comments exceed 110 characters on one line (dense but accurate; kept).
The audit checks inventory/rebuild only; prose quality is this reviewer's judgement.

## Toolkit
No new issues; toolkit not modified. Not archived/published (out of scope).
