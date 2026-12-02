# Final editorial audit — Days of Thunder (NES), checkpoint pass-005

Date: 2026-12-02. Scope: commentary/source/game.asm (generated from commentary/before/game.asm +
commentary/notes.txt by tools/cmt.py build), review.json, uncertainties.md. Classification unchanged:
100.00% (393232 / 393232 bytes classified; 0 bytes unknown). Map not edited.

## Method
Valid round-1..5 review credit was reused (824/824 entries, 658/658 units reviewed at entry); no
whole-source reread. Bounded mechanical scans over notes.txt and the built source:
1. raw absolute/zero-page operands, placeholder names (sub_/loc_/ram_), bare/numbered labels (`cmt.py todo` + grep);
2. RAM operands that resolve to a different symbol's address or beyond a symbol's declared size;
3. CamelCase symbol references in comments that are not defined anywhere (dangling/renamed names);
4. raw `$XXXX` addresses in comments where a label exists in the same bank, and raw RAM addresses in comments;
5. raw immediate X/Y pointer pairs (ldx #lo / ldy #hi) whose value is a label, RAM symbol or data start;
6. race-only RAM names used in module banks / the bank-14 menu VRAM system;
7. stale wording ("unknown/unclassified/unreachable/never runs/no static caller"), checked against callers;
8. uncertainties.md items open vs closed.
Spot reads per code bank: 2 StartMusicChannel/StartSfxChannel; 7 PitInitCrew/PitDrawAllCrew/PitRefuelStep;
10 CheckSecretCode/RunEnding/DrawTitleLogoText; 12 InterpolateActor; 13 ComputeRacePoints, preview dot OAM
writer; 14 SortRaceOrder, SortDrawOrder, BuildDashSprites, FarCall_A000, DrawDashboard, DrawRleScreenPair,
DecodeRleToPpu, menu VRAM ring (RunVramRequest, PushVramRequest, request handlers); 15 ProjectCar,
ProjectPlayerCar, LaneToScreen, InitDashSprites, InitRaceView, RaceIrqPaletteSplit.

## Findings and fixes (all via notes.txt + rebuild)
- F1 Wrong RAM symbol: DamageBlink ($0471, 2 B) overlapped DamageLevel+5 (engine). Replaced by DamageLight6Level
  ($0472): BuildDashSprites copies the engine level there for the 7th damage light.
- F2 Aliased sort operands: OrderPosHi+7,x / CarSpriteAttr+7,x (first-match resolution) now RaceOrder,x /
  DrawOrder,x (1-based arrays) in SortRaceOrder/SortDrawOrder (8 op lines).
- F3 Swapped data names: InitDashSprites writes OAM bytes Y,tile,attr,X from $F4A0,$F492,$F4A7,$F499, so
  $F492 = DashSpriteTile and $F4A0 = DashSpriteY (names were swapped).
- F4 Generic work area: ProjTemp+25..+30 split into ViewRecordPtr ($CB), ShapeTablePtr ($CD), ShapeRowNear
  ($CF), ShapeRowFar ($D0); ProjTemp now $B2-$CA with its per-offset users documented.
- F5 Race names in the menu VRAM system: ring fields were ScrollPos,x / ViewTiles+4,x / ViewTiles+20,x and
  AttrShadow was ViewTiles+108. Added bank-14 aliases VramReqType, VramReqArgHi, VramReqArgLo, AttrShadow.
- F6 Dangling names in comments (10): ProjectCarSprite, TrackStartPos, DashPaletteTable (x2), TrackLapCounts,
  TrackMapTables, CurveRanges, TachometerNeedle, NotePeriods, ScenePcm tables, TrackMapPtr -> real symbols.
- F7 45 raw ROM addresses in routine/data comments replaced by their labels (e.g. $B156 -> SceneChrBanks).
- F8 Raw immediate pointers: far-call targets RaceMain (bank 2 x4) and DrawRleScreenAndClear; PaletteBuffer (x6),
  AttrShadow; new data labels with consumers: TitlePalette, TitleTextStream, TitleScreen, PitScreen,
  Bank10_DashboardScreen, Bank12_MessageBackdrop (RLE screens; each decodes to exactly 1024 bytes),
  VramZeroFill, CockpitAttributes, RaceSpritePaletteB/C/D, and seven bank-11 ticker messages (MsgFinalLap etc.).
- F9 Stale reachability text: "no static caller" removed for Mul16x8/Div16 (called from banks 12/13), QueueBlank3
  (bank 13) and DrawRleScreenAndClear (FarCall_A000 from DrawDashboard; region is Observed).
- F10 Misleading names: DrawTitleBackdrop -> DrawMessageBackdrop (only caller InitMessageScreen);
  @clear_scroll_loop -> @clear_work_ram_loop (loops clear $048B-$058A).
Scans with no remaining issues: raw operands 0; placeholder names 0; RAM symbol conflicts 0; dangling names 0
(except intentional "renamed from" notes); stale reachability wording consistent with uncertainties.md.

## Residual uncertainties (not defects)
Listed in commentary/uncertainties.md: lone RTS bytes 7:$B912 and 12:$A253 (Static, conf 0.5); 15:$F3A9-$F3BA
purpose; caller-less MapBankA000Direct/MapBankA000Direct10; crew/auto-walk game roles; inferred post-race scene
meanings; AttractCaptionText wording; content of Bank10_DashboardScreen/Bank12_MessageBackdrop; QueueBlank3's
purpose; VramReqAttrRow's $A1ED source bank; whether RaceSpritePalettes has a 10th entry. Remaining raw
ldx/ldy immediates are PPU/CHR addresses, coordinates or counters, not ROM/RAM pointers.

## Result
review.json: 824/824 entries reviewed; 676/676 named units reviewed (18 new data units; audit counts 934 unit records incl. continuation units); editorial_audit reviewed.
`commentary.py verify` byte_identical=true after the final rebuild; `commentary.py audit` result in
commentary/audit.json.
