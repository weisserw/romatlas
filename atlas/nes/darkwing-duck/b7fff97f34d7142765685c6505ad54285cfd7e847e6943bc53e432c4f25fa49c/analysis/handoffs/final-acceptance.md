# Final acceptance - editorial audit (2026-12-01)

Input checkpoint: pass-003 (maps/pass-003.json = maps/current.json, map sha256 c1cc0a49...2a18).
ROM classification: 100.00% (262160 / 262160 bytes classified; 0 bytes unknown).

## Audit result
- `python3 /root/romatlas/scripts/commentary.py audit <workspace>`: ok=true, byte_identical=true,
  editorial_audit=true, reviewed_regions=922, reviewed_units=939
  (commentary/audit.json; source game.asm sha256 2773f9b6...b6f9).
- First audit attempt failed with "code region lacks reviewed units: region-11": code scaffold
  entries covered only by a unit that started in an earlier entry had no unit record.  Fixed in
  the local review generator (commentary/tools/render.py `review`): such units are now split
  across scaffold entries as "<name> (continued)" records (582 hand units + 357 split parts).
  No scaffold entry was changed.
- review.json editorial_audit = reviewed, with notes and findings.

## Verification
- commentary.py verify: byte_identical=true (commentary/verification.json); reading copy
  commentary/reading-after.asm refreshed by the audit.
- `romatlas map validate maps/current.json --rom input/game.nes`: {"ok":true}.
- `romatlas store validate input/game.nes --store analysis/state.json`: {"ok":true}.
- analysis/pass-003-verification.json: ok=true, byte_identical=true.
- input/game.nes sha256 b7fff97f...a49c unchanged; maps/state and toolkit untouched.

## Corrections applied (round-3 redirect, via commentary/tools/notes.py)
1. SndReadByte / SndReadByte_HighWindow: the $8000/$8001 path is never selected by this ROM's
   sound data (headers <= $B3DD, music <= $AF10, traced 64-id sweep); structurally code,
   natural use absent; MMC1 serial-write remark kept.
2. Boss route: ScreenFlagsPtr, UpdateCamera_ScreenFlags, ProbeTileCollision_SectionWarp and
   LoadSection now describe the class-5 warp (flags low 5 bits -> SectionWarp/SectionId), odd
   mid-stage sections and even boss sections $02 + 2 x stage (stage 3 only $08).
3. HUD frames: TimerHud, HudSprites ($05B0) and $05C2 documented as RAM metasprite frames
   (count-1, layout id, tile/attr pairs).  Templates named HudFrameTemplate ($C8CF),
   TimerHudTemplate ($C91C), HudScoreFrameTemplate ($C936), replacing two generic phase-1 notes.
4. EndingScene: tentative visual actor descriptions.
5. Renames: SectionWarpTbl_E593 -> SectionSpritePalTbl.  The same auto-naming defect (load,
   JSR, later unrelated store) also produced PalAnimTimerTbl_DF22 -> StageSpritePalTbl,
   ObjHitboxTbl_CF32/CF36 -> ShotAnimTbl/ShotSoundTbl, ObjTimerTbl_9F6F_B1 -> ObjAnimTbl_9F6F_B1,
   ObjTypeTbl_87A2_B6 -> ObjAnimTbl_87A2_B6.  Raw operands $DF04/$E569 named StageBgPalTbl /
   SectionBgPalTbl; $DF70/$DF80 named ScreenFlagsPtrLo/Hi.
- commentary/uncertainties.md gained a "Final acceptance" section.

## Per-bank classification (8 KiB PRG banks; pass-003 = pass-002 counts, analysis/progress.md)

| bank | code obs | code static | data | padding | unknown |
|---|---|---|---|---|---|
| header | 0 | 0 | 16 | 0 | 0 |
| 0 | 0 | 0 | 8192 | 0 | 0 |
| 1 | 0 | 8 | 8184 | 0 | 0 |
| 2 | 67 | 5500 | 2625 | 0 | 0 |
| 3 | 0 | 4837 | 3355 | 0 | 0 |
| 4 | 1236 | 1131 | 5761 | 64 | 0 |
| 5 | 1299 | 925 | 5952 | 16 | 0 |
| 6 | 1907 | 332 | 5953 | 0 | 0 |
| 7 | 0 | 8 | 8184 | 0 | 0 |
| 8 | 875 | 705 | 6612 | 0 | 0 |
| 9 | 0 | 8 | 8184 | 0 | 0 |
| 10 | 488 | 16 | 7688 | 0 | 0 |
| 11 | 0 | 8 | 8184 | 0 | 0 |
| 12 | 2787 | 4924 | 481 | 0 | 0 |
| 13 | 697 | 4644 | 2851 | 0 | 0 |
| 14 | 4620 | 2506 | 1066 | 0 | 0 |
| 15 | 3519 | 1835 | 2838 | 0 | 0 |
| CHR | - | - | 131072 (Image) | 0 | 0 |

Totals: code 44882 (Observed 17495, Static 27387), data 86126, padding 80, CHR 131072, unknown 0.

## Confidence caveats
- $F68F-$F694 (6 B, Static code 0.6): weakest claim; carry contract only, no caller/fetch.
- L-018 routines (about 220 B, Static code 0.7): complete contracts, no caller found in two
  independent scans; reachability unknown.
- Record-run / generic data 0.75 (L-015 tail $8A0A-$8AB2 region, $8DFB-$8EFF probable fill).
- SndReadByte_HighWindow: structurally code, never selected by the data (reachability only).
- Driver commands $F3-$F7: classified handlers, never requested by the game.
- L-008 generic data blocks: no code evidence; formats not established.
- Much of the late-game/boss/ending behaviour was observed only in artificial (RAM-shortcut)
  runs; mid-stage odd sections and most boss entries are static readings.

## Remaining semantic uncertainties (commentary/uncertainties.md)
- Ending actor identities (visual, tentative); meaning of $41/$42 screen flags on
  vertical-scroll screens; sound-effect script jump targets not statically walked.
- Player state names, tile-collision class meanings, many object-type game roles and
  tentative RAM roles; mechanical <Field>Tbl names and ~74 raw ROM operands with explained use.
- None of these affects code/data classification.

Statement: ROM classification is 100.00% with 0 unknown bytes; final editorial audit passed
with byte-identical verification.
