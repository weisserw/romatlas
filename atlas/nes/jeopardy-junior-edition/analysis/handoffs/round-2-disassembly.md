# Handoff: round 2 disassembly

Checkpoint pass-002: 131088 / 131088 bytes classified, map valid, rebuild byte-identical. 685 regions (was 639).
Map label and region changes come from `analysis/tools/apply_round2.py`. It checks the claims against the ROM, starts from `maps/pass-001.json` and can be rerun (`list` prints the table below, `commit` writes the map). Do not run `commit` again after another phase has edited the map. `annotate.py commit` is now blocked, because it would lose these corrections.

## Leads
| Lead | Result |
|---|---|
| R1-L01 | accepted: 0:$A4F4-$A4F7 is Data `AnimFourStepPoses` |
| R1-L02 | accepted: $FA7B belongs to `GlobeLines`; `StripCenterOffsets` is 9 bytes from $FA7C |
| R1-L03 | accepted: `SetInputDelay` / `CheckDirectionRelease`; the second part is Observed (6 of 6 instructions fetched) |
| R1-L04 | accepted: `UnusedJumpShowClue` / `PlayDailyDouble`, both Static |
| R1-L05 | accepted: `DrawResponseAndWait` / `FinishRevealFrame`, both Static |
| R1-L06 | accepted for 145 of 153 names. Rejected for the eight tile-count bytes: `Character0Tiles` to `Character7Tiles` already name the picture regions one byte later, so the bytes keep `CharacterNBaseCount` |
| R1-L07 | accepted as a note in the evidence of `CheckResponse`; no split, no kind change |

Nine regions from R1-L06 were also split at the blocks of the source, because the new name fits only their first part: palettes, tile lists, podium and board tiles, both attribute table groups and four text blocks (42 new regions). Pointer tables, caller offsets, tile list entries or string ends confirm every boundary.
Not split: the other 71 inner blocks of `label-sync.json`. Those region names still fit the whole region.

## For commentary
- Carry the reviews over using the two tables below. Region ids are kept for a region that keeps its start, and for `StripCenterOffsets`; new regions have ids from 640. Source bytes and labels do not change.
- Expect `audit` to fail until then; it was not run here.
- Remove the notes about the phase 1 map at `AnimFourStepPoses` and `StripCenterOffsets`/`GlobeLines`.
- The corrections listed in `round-1-redirect.md` ("Corrections for the next commentary pass") are still to be done, including the padding comments in the source.
- `VecUnused`, `UnusedVectorTarget`, `UnusedReturn`, `UnusedJumpShowClue` and `TxtUnusedMustWager` say more than the evidence. The map comments or evidence say "no reference found" or "no caller found".
- The lower-case rule in `CheckResponse`: a lower-case letter in the response matches any typed letter or digit, not only letters.

## Boundary, kind, provenance (61 regions)
"Before" gives the pass-001 region with offset/length.

| Id | CPU | Offset | Length | Kind | Before | Label now | Change |
|---|---|---|---|---|---|---|---|
| 24 | 0:$86BE | 1742 | 33 | Text | TxtSetupPrompts (1742/130) | TxtPlayerCount | boundary, label |
| 640 | 0:$86DF | 1775 | 42 | Text | TxtSetupPrompts (1742/130) | TxtSkillLevel | new, label |
| 641 | 0:$8709 | 1817 | 55 | Text | TxtSetupPrompts (1742/130) | TxtVersusComputer | new, label |
| 65 | 0:$907D | 4237 | 5 | Code | SetInputDelay (4237/17) | SetInputDelay | boundary |
| 642 | 0:$9082 | 4242 | 12 | Code | SetInputDelay (4237/17) | CheckDirectionRelease | new, label, provenance |
| 67 | 0:$90CE | 4318 | 16 | Data | Palettes (4318/96) | PalTitle | boundary, label |
| 643 | 0:$90DE | 4334 | 16 | Data | Palettes (4318/96) | PalPodium | new, label |
| 644 | 0:$90EE | 4350 | 16 | Data | Palettes (4318/96) | PalSprites | new, label |
| 645 | 0:$90FE | 4366 | 16 | Data | Palettes (4318/96) | PalBoard | new, label |
| 646 | 0:$910E | 4382 | 16 | Data | Palettes (4318/96) | PalClue | new, label |
| 647 | 0:$911E | 4398 | 16 | Data | Palettes (4318/96) | PalCredits | new, label |
| 141 | 0:$A4E8 | 9464 | 12 | Code | AnimFourStep (9464/16) | AnimFourStep | boundary |
| 648 | 0:$A4F4 | 9476 | 4 | Data | AnimFourStep (9464/16) | AnimFourStepPoses | new, kind, label |
| 165 | 0:$AAFC | 11020 | 32 | Text | TxtFinal (11020/539) | TxtFinalPrompt | boundary, label |
| 649 | 0:$AB1C | 11052 | 24 | Text | TxtFinal (11020/539) | BlankFinalPrompt | new, label |
| 650 | 0:$AB34 | 11076 | 181 | Text | TxtFinal (11020/539) | TxtFinalRules | new, label |
| 651 | 0:$ABE9 | 11257 | 120 | Text | TxtFinal (11020/539) | TxtFinalRulesRest | new, label |
| 652 | 0:$AC61 | 11377 | 182 | Text | TxtFinal (11020/539) | TxtFinalThanks | new, label |
| 170 | 0:$B0F1 | 12545 | 3 | Code | UnusedJumpShowClue (12545/55) | UnusedJumpShowClue | boundary |
| 653 | 0:$B0F4 | 12548 | 52 | Code | UnusedJumpShowClue (12545/55) | PlayDailyDouble | new, label |
| 173 | 0:$B1A6 | 12726 | 29 | Text | TxtWager (12726/289) | TxtWagerBlank | boundary, label |
| 654 | 0:$B1C3 | 12755 | 22 | Text | TxtWager (12726/289) | TxtWagerTooHigh | new, label |
| 655 | 0:$B1D9 | 12777 | 79 | Text | TxtWager (12726/289) | TxtWagerKeys | new, label |
| 656 | 0:$B228 | 12856 | 27 | Text | TxtWager (12726/289) | TxtWagerKeysBlank | new, label |
| 657 | 0:$B243 | 12883 | 68 | Text | TxtWager (12726/289) | TxtUnusedMustWager | new, label |
| 658 | 0:$B287 | 12951 | 64 | Text | TxtWager (12726/289) | TxtNoWinnings | new, label |
| 205 | 0:$B932 | 14658 | 3 | Code | RevealResponseCentered (14658/41) | DrawResponseAndWait | boundary, label |
| 659 | 0:$B935 | 14661 | 38 | Code | RevealResponseCentered (14658/41) | FinishRevealFrame | new, label |
| 211 | 0:$BA26 | 14902 | 8 | Text | TxtResponsePrefixes (14902/111) | TxtWhoIs | boundary, label |
| 660 | 0:$BA2E | 14910 | 12 | Text | TxtResponsePrefixes (14902/111) | TxtWhoIsThe | new, label |
| 661 | 0:$BA3A | 14922 | 9 | Text | TxtResponsePrefixes (14902/111) | TxtWhoAre | new, label |
| 662 | 0:$BA43 | 14931 | 13 | Text | TxtResponsePrefixes (14902/111) | TxtWhoAreThe | new, label |
| 663 | 0:$BA50 | 14944 | 9 | Text | TxtResponsePrefixes (14902/111) | TxtWhatIs | new, label |
| 664 | 0:$BA59 | 14953 | 13 | Text | TxtResponsePrefixes (14902/111) | TxtWhatIsThe | new, label |
| 665 | 0:$BA66 | 14966 | 11 | Text | TxtResponsePrefixes (14902/111) | TxtWhatIsA | new, label |
| 666 | 0:$BA71 | 14977 | 12 | Text | TxtResponsePrefixes (14902/111) | TxtWhatIsAn | new, label |
| 667 | 0:$BA7D | 14989 | 10 | Text | TxtResponsePrefixes (14902/111) | TxtWhatAre | new, label |
| 668 | 0:$BA87 | 14999 | 14 | Text | TxtResponsePrefixes (14902/111) | TxtWhatAreThe | new, label |
| 320 | 1:$820B | 33307 | 13 | Data | TileLists (33307/91) | TileListTitle | boundary, label |
| 669 | 1:$8218 | 33320 | 7 | Data | TileLists (33307/91) | TileListCursorSprites | new, label |
| 670 | 1:$821F | 33327 | 7 | Data | TileLists (33307/91) | TileListWagerSprites | new, label |
| 671 | 1:$8226 | 33334 | 7 | Data | TileLists (33307/91) | TileListPodium | new, label |
| 672 | 1:$822D | 33341 | 28 | Data | TileLists (33307/91) | TileListBoard | new, label |
| 673 | 1:$8249 | 33369 | 19 | Data | TileLists (33307/91) | TileListClue | new, label |
| 674 | 1:$825C | 33388 | 10 | Data | TileLists (33307/91) | TileListCredits | new, label |
| 326 | 1:$8CB6 | 36038 | 688 | Image | ScreenTiles2 (36038/1888) | PodiumScreenTiles | boundary, label |
| 675 | 1:$8F66 | 36726 | 144 | Image | ScreenTiles2 (36038/1888) | BoardBottomTiles | new, label |
| 676 | 1:$8FF6 | 36870 | 256 | Image | ScreenTiles2 (36038/1888) | DollarValueTiles | new, label |
| 677 | 1:$90F6 | 37126 | 144 | Image | ScreenTiles2 (36038/1888) | CursorSpriteTiles | new, label |
| 678 | 1:$9186 | 37270 | 368 | Image | ScreenTiles2 (36038/1888) | BoardSurfaceTiles | new, label |
| 679 | 1:$92F6 | 37638 | 288 | Image | ScreenTiles2 (36038/1888) | BoardLogoBaseTiles | new, label |
| 336 | 1:$9DD3 | 40419 | 64 | Data | AttributeLayoutsA (40419/256) | AttrTitle | boundary, label |
| 680 | 1:$9E13 | 40483 | 64 | Data | AttributeLayoutsA (40419/256) | AttrClue | new, label |
| 681 | 1:$9E53 | 40547 | 64 | Data | AttributeLayoutsA (40419/256) | AttrPodium | new, label |
| 682 | 1:$9E93 | 40611 | 64 | Data | AttributeLayoutsA (40419/256) | AttrBoard | new, label |
| 338 | 1:$9EEC | 40700 | 64 | Data | AttributeLayoutsB (40700/256) | AttrAnswerEntry | boundary, label |
| 683 | 1:$9F2C | 40764 | 64 | Data | AttributeLayoutsB (40700/256) | AttrFinalText | new, label |
| 684 | 1:$9F6C | 40828 | 64 | Data | AttributeLayoutsB (40700/256) | AttrWagerEntry | new, label |
| 685 | 1:$9FAC | 40892 | 64 | Data | AttributeLayoutsB (40700/256) | AttrFinalThanks | new, label |
| 393 | 1:$F9E8 | 63992 | 148 | Data | GlobeArcs (63992/147) | GlobeLines | boundary, label |
| 394 | 1:$FA7C | 64140 | 9 | Data | StripCenterOffsets (64139/10) | StripCenterOffsets | boundary (start moved from 64139) |

Kind changed only for `AnimFourStepPoses` (Code to Data). Provenance changed only for `CheckDirectionRelease` (Static to Observed).

## Label only (134 regions)
| Id | CPU | Offset | Length | Kind | Before | Label now | Change |
|---|---|---|---|---|---|---|---|
| 20 | 0:$85FE | 1550 | 16 | Data | SetupExtraTile (1550/16) | ExclamationMarkTile | label |
| 41 | 0:$8B36 | 2886 | 45 | Code | ShowNameError (2886/45) | UpdateNameEntry | label |
| 42 | 0:$8B63 | 2931 | 5 | Code | EndSetup (2931/5) | SkipToOutro | label |
| 79 | 0:$922E | 4670 | 32 | Code | DrawStringColor2 (4670/32) | DrawStringHighFont | label |
| 90 | 0:$947F | 5263 | 7 | Code | FoundDailyDouble1 (5263/7) | FoundDailyDoubleFirst | label |
| 91 | 0:$9486 | 5270 | 7 | Code | FoundDailyDouble2 (5270/7) | FoundDailyDoubleSecond | label |
| 103 | 0:$9A4C | 6748 | 20 | Code | DrawNameColor2 (6748/20) | DrawNameHighFont | label |
| 116 | 0:$A073 | 8323 | 62 | Data | BoardLogoTiles (8323/62) | CategoryHeadingTiles | label |
| 120 | 0:$A1E7 | 8695 | 29 | Code | MarkCellOpaque (8695/29) | DrawStripEdges | label |
| 132 | 0:$A48C | 9372 | 15 | Code | AnimBlink (9372/15) | AnimLoopPoses | label |
| 133 | 0:$A49B | 9387 | 8 | Data | AnimBlinkNext (9387/8) | AnimLoopNext | label |
| 134 | 0:$A4A3 | 9395 | 14 | Code | AnimHold (9395/14) | AnimToggleNeutral | label |
| 135 | 0:$A4B1 | 9409 | 14 | Code | AnimStep (9409/14) | AnimTogglePoses | label |
| 136 | 0:$A4BF | 9423 | 13 | Code | AnimCycle (9423/13) | AnimAdvanceAndHold | label |
| 137 | 0:$A4CC | 9436 | 8 | Data | AnimCycleNext (9436/8) | AnimHoldNext | label |
| 138 | 0:$A4D4 | 9444 | 4 | Code | AnimSetPose9 (9444/4) | AnimToggleLastPoses | label |
| 139 | 0:$A4D8 | 9448 | 5 | Code | AnimFlipFast (9448/5) | AnimFlipSlow | label |
| 142 | 0:$A4F8 | 9480 | 16 | Code | AnimNod (9480/16) | AnimToggleNeutralSlow | label |
| 169 | 0:$B001 | 12305 | 240 | Code | WagerKeys (12305/240) | CheckWagerDone | label |
| 196 | 0:$B880 | 14480 | 9 | Code | FarBank1_33 (14480/9) | DrawTitleLogoFar | label |
| 199 | 0:$B8B2 | 14530 | 9 | Code | DrawGlobeSprites (14530/9) | DrawGlobeSpritesFar | label |
| 221 | 0:$C4B6 | 17606 | 25 | Code | CountWords (17606/25) | CountMarks | label |
| 222 | 0:$C4CF | 17631 | 2 | Code | MatchWords (17631/2) | FindPhrase | label |
| 223 | 0:$C4D1 | 17633 | 73 | Code | MatchWordsFrom (17633/73) | FindPhraseFrom | label |
| 224 | 0:$C51A | 17706 | 19 | Code | SkipWords (17706/19) | SkipMarks | label |
| 239 | 0:$C946 | 18774 | 63 | Code | LoadCharacterSprites (18774/63) | LoadCharacterTiles | label |
| 240 | 0:$C985 | 18837 | 24 | Data | CharacterSpriteLists (18837/24) | CharacterTileSources | label |
| 250 | 0:$E18E | 24990 | 8 | Data | PortraitLo (24990/8) | ContestantTilesLo | label |
| 251 | 0:$E196 | 24998 | 16 | Data | PortraitAltLo (24998/16) | ReactionTilesLo | label |
| 252 | 0:$E1A6 | 25014 | 8 | Data | PortraitHi (25014/8) | ContestantTilesHi | label |
| 253 | 0:$E1AE | 25022 | 16 | Data | PortraitAltHi (25022/16) | ReactionTilesHi | label |
| 279 | 1:$8003 | 32787 | 3 | Code | Vec1_LoadTileListBg (32787/3) | VecLoadTilesTable0 | label |
| 280 | 1:$8006 | 32790 | 3 | Code | Vec1_LoadTileListSprites (32790/3) | VecLoadTilesTable1 | label |
| 281 | 1:$8009 | 32793 | 3 | Code | Vec1_LoadTileListsBoth (32793/3) | VecLoadTilesBothTables | label |
| 282 | 1:$800C | 32796 | 3 | Code | Vec1_LoadFont43 (32796/3) | VecLoadFont43 | label |
| 283 | 1:$800F | 32799 | 3 | Code | Vec1_LoadBorderTiles (32799/3) | VecLoadGlobeTiles | label |
| 284 | 1:$8012 | 32802 | 3 | Code | Vec1_LoadFont52 (32802/3) | VecLoadFont52 | label |
| 285 | 1:$8015 | 32805 | 3 | Code | Vec1_LoadTmTiles (32805/3) | VecLoadBoardLogoTiles | label |
| 286 | 1:$8018 | 32808 | 3 | Code | Vec1_LoadFontPlane0 (32808/3) | VecLoadFontOnColor2 | label |
| 287 | 1:$801B | 32811 | 3 | Code | Vec1_VectorNop (32811/3) | VecUnused | label |
| 288 | 1:$801E | 32814 | 3 | Code | Vec1_LoadTickerTiles (32814/3) | VecLoadTimerDigitTiles | label |
| 289 | 1:$8021 | 32817 | 3 | Code | Vec1_LoadFontPlane1Only (32817/3) | VecLoadHighFont | label |
| 290 | 1:$8024 | 32820 | 3 | Code | Vec1_LoadTitleFonts (32820/3) | VecLoadWagerFonts | label |
| 291 | 1:$8027 | 32823 | 3 | Code | Vec1_LoadFont55 (32823/3) | VecLoadFont55 | label |
| 292 | 1:$802A | 32826 | 3 | Code | Vec1_DrawGlobeSprites (32826/3) | VecDrawGlobeSprites | label |
| 293 | 1:$802D | 32829 | 3 | Code | Vec1_RenderStripStart (32829/3) | VecRenderStripStart | label |
| 294 | 1:$8030 | 32832 | 3 | Code | Vec1_RenderStripNext (32832/3) | VecRenderStripNext | label |
| 295 | 1:$8033 | 32835 | 3 | Code | Vec1_DrawTitleLogo (32835/3) | VecDrawTitleLogo | label |
| 296 | 1:$8036 | 32838 | 3 | Code | Vec1_LoadAttributeLayoutA (32838/3) | VecLoadAttributeLayoutA | label |
| 297 | 1:$8039 | 32841 | 3 | Code | Vec1_LoadAttributeLayoutB (32841/3) | VecLoadAttributeLayoutB | label |
| 298 | 1:$803C | 32844 | 3 | Code | Vec1_LoadHuffmanTrees (32844/3) | VecLoadHuffmanTrees | label |
| 299 | 1:$803F | 32847 | 23 | Code | LoadTmTiles (32847/23) | LoadBoardLogoTiles | label |
| 301 | 1:$805A | 32874 | 39 | Code | LoadTitleFonts (32874/39) | LoadWagerFonts | label |
| 304 | 1:$8087 | 32919 | 6 | Code | LoadFontCommon (32919/6) | LoadFontTiles | label |
| 310 | 1:$80FC | 33036 | 18 | Code | LoadFontPlane0 (33036/18) | LoadFontOnColor2 | label |
| 311 | 1:$810E | 33054 | 36 | Code | Expand1bppPlane1Solid (33054/36) | Expand1bppOnColor2 | label |
| 312 | 1:$8132 | 33090 | 23 | Code | LoadBorderTiles (33090/23) | LoadGlobeTiles | label |
| 313 | 1:$8149 | 33113 | 23 | Code | LoadTickerTiles (33113/23) | LoadTimerDigitTiles | label |
| 314 | 1:$8160 | 33136 | 51 | Code | LoadFontPlane1Only (33136/51) | LoadHighFont | label |
| 315 | 1:$8193 | 33187 | 3 | Code | LoadTileListsBoth (33187/3) | LoadTilesBothTables | label |
| 316 | 1:$8196 | 33190 | 13 | Code | LoadTileListBg (33190/13) | LoadTilesTable0 | label |
| 317 | 1:$81A3 | 33203 | 12 | Code | LoadTileListSprites (33203/12) | LoadTilesTable1 | label |
| 321 | 1:$8266 | 33398 | 160 | Image | TickerTiles (33398/160) | TimerDigitTiles | label |
| 324 | 1:$8506 | 34070 | 1696 | Image | ScreenTiles1 (34070/1696) | TitleScreenTiles | label |
| 325 | 1:$8BA6 | 35766 | 272 | Image | BorderGlyphTiles (35766/272) | GlobeLineTiles | label |
| 327 | 1:$9416 | 37926 | 168 | Image | TmTiles (37926/168) | BoardLogoGlyphs | label |
| 328 | 1:$94BE | 38094 | 1728 | Image | TitleTiles (38094/1728) | ClueScreenTiles | label |
| 329 | 1:$9B7E | 39822 | 1 | Code | B1_VectorNop (39822/1) | UnusedVectorTarget | label |
| 342 | 1:$A190 | 41376 | 3 | Data | CategoryBase (41376/3) | B1_CategoryBase | label |
| 343 | 1:$A193 | 41379 | 3 | Data | ClueBase (41379/3) | B1_ClueBase | label |
| 344 | 1:$A196 | 41382 | 16 | Code | SeekClue (41382/16) | B1_SeekClue | label |
| 345 | 1:$A1A6 | 41398 | 75 | Code | SeekString (41398/75) | B1_SeekString | label |
| 346 | 1:$A1F1 | 41473 | 71 | Code | SeekResponse (41473/71) | B1_SeekResponse | label |
| 347 | 1:$A238 | 41544 | 57 | Code | DecodeClueChar (41544/57) | B1_DecodeClueChar | label |
| 348 | 1:$A271 | 41601 | 57 | Code | DecodeResponseChar (41601/57) | B1_DecodeResponseChar | label |
| 389 | 1:$F422 | 62514 | 1328 | Image | BoardTiles (62514/1328) | CreditsLogoTiles | label |
| 390 | 1:$F952 | 63842 | 66 | Code | DrawGlobeSpritesImpl (63842/66) | DrawGlobeSprites | label |
| 489 | 3:$8003 | 98323 | 3 | Code | Vec3_SfxPulse1 (98323/3) | VecSfxPulse1 | label |
| 490 | 3:$8006 | 98326 | 3 | Code | Vec3_SfxPulse2 (98326/3) | VecSfxPulse2 | label |
| 491 | 3:$8009 | 98329 | 3 | Code | Vec3_SfxTriangle (98329/3) | VecSfxTriangle | label |
| 492 | 3:$800C | 98332 | 3 | Code | Vec3_SfxNoise (98332/3) | VecSfxNoise | label |
| 493 | 3:$800F | 98335 | 3 | Code | Vec3_SoundUpdate (98335/3) | VecSoundUpdate | label |
| 494 | 3:$8012 | 98338 | 3 | Code | Vec3_PlaySong (98338/3) | VecPlaySong | label |
| 503 | 3:$80F3 | 98563 | 3 | Code | MusicVoiceSkip (98563/3) | VoiceIdle | label |
| 507 | 3:$8368 | 99192 | 9 | Code | SfxWritePitchAlt (99192/9) | WriteSweptPeriod | label |
| 511 | 3:$8399 | 99241 | 12 | Code | CmdSfxKeepGate (99241/12) | CmdRetrigger | label |
| 517 | 3:$841F | 99375 | 8 | Code | CmdPerNoteLength (99375/8) | CmdLengthPerNote | label |
| 534 | 3:$863F | 99919 | 4 | Data | Sfx00 (99919/4) | SilentStream | label |
| 535 | 3:$8643 | 99923 | 18 | Data | Sfx14 (99923/18) | SfxCorrect | label |
| 536 | 3:$8655 | 99941 | 18 | Data | Sfx15 (99941/18) | SfxWrong | label |
| 537 | 3:$8667 | 99959 | 24 | Data | Sfx06 (99959/24) | SfxTimeUp | label |
| 538 | 3:$867F | 99983 | 10 | Data | Sfx07 (99983/10) | SfxComputerTypes | label |
| 539 | 3:$8689 | 99993 | 8 | Data | Sfx08 (99993/8) | SfxLetter | label |
| 540 | 3:$8691 | 100001 | 10 | Data | Sfx09 (100001/10) | SfxBackspace | label |
| 541 | 3:$869B | 100011 | 12 | Data | Sfx10 (100011/12) | SfxEndKey | label |
| 542 | 3:$86A7 | 100023 | 11 | Data | Sfx11 (100023/11) | SfxChoose | label |
| 543 | 3:$86B2 | 100034 | 13 | Data | Sfx12 (100034/13) | SfxBoardCursor | label |
| 544 | 3:$86BF | 100047 | 6 | Data | Sfx13 (100047/6) | SfxCursor | label |
| 545 | 3:$86C5 | 100053 | 28 | Data | Sfx01 (100053/28) | SfxBuzz | label |
| 546 | 3:$86E1 | 100081 | 12 | Data | Sfx02 (100081/12) | SfxRefused | label |
| 547 | 3:$86ED | 100093 | 20 | Data | Sfx03 (100093/20) | SfxTickOdd | label |
| 548 | 3:$8701 | 100113 | 20 | Data | Sfx04 (100113/20) | SfxTickEven | label |
| 549 | 3:$8715 | 100133 | 20 | Data | Sfx05 (100133/20) | SfxDailyDouble | label |
| 551 | 3:$8781 | 100241 | 42 | Data | Song00Channel3 (100241/42) | ThemeNoise | label |
| 552 | 3:$87AB | 100283 | 148 | Data | Song00Channel0 (100283/148) | ThemePulse1 | label |
| 553 | 3:$883F | 100431 | 92 | Data | Song00Channel1 (100431/92) | ThemePulse2 | label |
| 554 | 3:$889B | 100523 | 331 | Data | Song00Channel2 (100523/331) | ThemeTriangle | label |
| 555 | 3:$89E6 | 100854 | 43 | Data | Song01Channel0 (100854/43) | FinalWagerPulse1 | label |
| 556 | 3:$8A11 | 100897 | 97 | Data | Song01Channel1 (100897/97) | FinalWagerPulse2 | label |
| 557 | 3:$8A72 | 100994 | 87 | Data | Song01Channel2 (100994/87) | FinalWagerTriangle | label |
| 558 | 3:$8AC9 | 101081 | 27 | Data | Song01Channel3 (101081/27) | FinalWagerNoise | label |
| 559 | 3:$8AE4 | 101108 | 38 | Data | Song02Channel0 (101108/38) | BoardRevealPulse1 | label |
| 560 | 3:$8B0A | 101146 | 38 | Data | Song02Channel1 (101146/38) | BoardRevealPulse2 | label |
| 561 | 3:$8B30 | 101184 | 38 | Data | Song02Channel2 (101184/38) | BoardRevealTriangle | label |
| 562 | 3:$8B56 | 101222 | 4 | Data | Song02Channel3 (101222/4) | BoardRevealNoise | label |
| 563 | 3:$8B5A | 101226 | 40 | Data | Song03Channel0 (101226/40) | TitlePulse1 | label |
| 564 | 3:$8B82 | 101266 | 42 | Data | Song03Channel1 (101266/42) | TitlePulse2 | label |
| 565 | 3:$8BAC | 101308 | 28 | Data | Song03Channel2 (101308/28) | TitleTriangle | label |
| 566 | 3:$8BC8 | 101336 | 40 | Data | Song03Channel3 (101336/40) | TitleNoise | label |
| 567 | 3:$8BF0 | 101376 | 22 | Data | Song05Channel0 (101376/22) | StandingsPulse1 | label |
| 568 | 3:$8C06 | 101398 | 36 | Data | Song05Channel1 (101398/36) | StandingsPulse2 | label |
| 569 | 3:$8C2A | 101434 | 40 | Data | Song05Channel2 (101434/40) | StandingsTriangle | label |
| 570 | 3:$8C52 | 101474 | 4 | Data | Song05Channel3 (101474/4) | SilentChannel | label |
| 571 | 3:$8C56 | 101478 | 20 | Data | Song07Channel0 (101478/20) | CluePulse1 | label |
| 572 | 3:$8C6A | 101498 | 20 | Data | Song07Channel1 (101498/20) | CluePulse2 | label |
| 573 | 3:$8C7E | 101518 | 20 | Data | Song07Channel2 (101518/20) | ClueTriangle | label |
| 574 | 3:$8C92 | 101538 | 10 | Data | Song08Channel0 (101538/10) | CorrectPulse1 | label |
| 575 | 3:$8C9C | 101548 | 10 | Data | Song08Channel1 (101548/10) | CorrectPulse2 | label |
| 576 | 3:$8CA6 | 101558 | 10 | Data | Song08Channel2 (101558/10) | CorrectTriangle | label |
| 577 | 3:$8CB0 | 101568 | 14 | Data | Song09Channel1 (101568/14) | WrongPulse2 | label |
| 578 | 3:$8CBE | 101582 | 14 | Data | Song09Channel2 (101582/14) | WrongTriangle | label |
| 579 | 3:$8CCC | 101596 | 20 | Data | Song10Channel1 (101596/20) | BuzzedInPulse2 | label |
| 580 | 3:$8CE0 | 101616 | 14 | Data | Song10Channel0 (101616/14) | BuzzedInPulse1 | label |
| 581 | 3:$8CEE | 101630 | 62 | Data | Sfx16 (101630/62) | SfxStart | label |

## Comment or evidence only (34 regions)
0:$8003 WaitSprite0Split, 0:$832C DrawTickerBackdrop, 0:$8354 TxtPressStart, 0:$838A TxtTicker, 0:$84DF DrawStarBorder, 0:$8540 BorderTiles, 0:$8BEA TxtNameEntry, 0:$8C7D TxtAlphabet, 0:$8CC4 TxtLetsPlay, 0:$8D03 TxtNewCharacter, 0:$8D8A ComputerNames, 0:$8E60 PickRandomCharacter, 0:$9999 TxtAnswerKeyboard, 0:$9A16 TxtChooseCategory, 0:$9A33 DrawName, 0:$A35F TxtToAnswer, 0:$A374 BuzzInFrame, 0:$A508 JudgeResponse, 0:$A690 TxtNextRound, 0:$A6EA TxtJudgement, 0:$A91B TxtDailyDouble, 0:$B450 TxtGetReady, 0:$C37D CheckResponse, 0:$C6D2 TxtStandings, 0:$C81B TxtCredits, 0:$FD11 padding, 0:$FFA4 padding, 0:$FFEC padding, 1:$FFA4 padding, 1:$FFEC padding, 2:$FFA4 padding, 2:$FFEC padding, 3:$FFA4 padding, 3:$FFEC padding

## Open
No research lead is open. Why the entries without a reference exist, and what the second half of `CheckResponse` was meant to do, cannot be learned from the ROM.
