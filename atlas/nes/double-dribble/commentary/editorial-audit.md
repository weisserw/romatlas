# Final editorial audit (2026-12-06)

Scope: final editorial acceptance of commentary/source for maps/pass-002.json (unchanged,
sha256 312151d5...a1). This was a targeted review, not a whole-source reread. Round-2 review
credit was reused (576/576 scaffold entries, 610 units). All edits went through
commentary/tools/annotations.txt -> apply.py -> review.py. The round-2 annotations before
this pass are kept at analysis/round-2/commentary-pre-final/annotations.txt.

## Round-2 redirect findings applied
- MainModeTable / Mode6_ReturnToTitle: entries 6 and 7 both dispatch to $C258. No code
  stores 6 or 7 to GameMode, so these modes have no natural entry. The handler ran only in
  artificial GameMode patches (r2-a1).
- Mode8_GameSet / PlayState_PeriodEndCheck: there is no overtime. A tie after period 4
  returns to the title.
- SetupFreeThrowLineup body and the dunk-cutscene start ran only in artificial runs. The
  branch target 0:$B1B4 was renamed ShotRelease_SetNonCourtScreen ->
  ShotRelease_StartDunkCutscene and given a header (PictureSet 0-2 / 3-5, falls into
  ShotRelease_Normal). The mechanical label 0:$8534 is now SetupFreeThrowLineup_Place.
- Unknown ranges: the L-010 rationale is at Unk_8FA2 (all $60, not the $FF fill; the only
  RTS-after-terminator bytes without a table entry; no reference form or fetch found;
  code and data would be byte-identical). Other L-010 sites refer to it. 7:$C689 notes the
  stream-0 read trace. 7:$C261 (L-011) notes that mode 7 is not an entry. The bytes stay
  Unknown.

## Concrete inconsistencies fixed
- Stale or non-existent names in prose: ApplyVelocity/UpdateBallFollow (UpdatePlayers),
  TryBlock (-> TryCatchBall), PlayerState_SetPlay ($82C6 -> PlayerState_ZoneRouteWait),
  ZoneToCell (ArgZone is a shared zone/cell argument byte), MenuRow (-> ObjWork480).
- Wrong headers: FinishPlayerMove ("step animation $8491" -> SetInboundPositions,
  MovePlayer, SelectAnimFrame, ProjectToScreen); PlayState_LivePlay (the helper is
  StreamCourtEdge); ShotRelease ("picture $3A" was a raw RAM address, not a picture id).
- About 60 raw RAM/ROM addresses in header prose were replaced by existing symbols:
  sound-driver arrays, PossessionFlags, Paused/PauseLock, NonCourtScreen, PictureSet,
  FormationCells, DirCellOffsets, StartPass, BoxOverlap, SineTables, ArctanTable and others.
  Addresses kept where they give table sub-offsets next to a name.

## Checked, no change
- Old round-1 names (TeamShortNames, RankTiles, Sprite0Init, Block_AE70,
  MarkIfOpponentIdle, ChaseBallCarrier) no longer appear in source.
- Comment identifiers otherwise resolve to defined symbols, or to bracketed generic data
  names such as VramStream_NN, Metasprite*, DpcmSampleN and BankId_N.
- uncertainties.md: added a final-acceptance section; earlier items are still valid.

## Remaining limitations (not editorial defects)
- Classification incomplete: 13 Unknown bytes (L-010 11 B, L-011 2 B), explained and not
  classified.
- Tentative meanings (states $2C/$2D/$33-$35/$08-$0B, ball states, sound byte-code L-007,
  zones, PossessionFlags bits) are unchanged. Many auto-derived branch labels describe the
  first instruction (e.g. *_CallX, *_CheckY); they are accurate but not always semantic.
- The audit checks inventory and fidelity only. It cannot judge prose quality.

## Result
`commentary.py audit` -> ok=true, byte_identical=true, reviewed_regions 576, reviewed_units
610, editorial_audit true (commentary/audit-result.json). Reading copy refreshed.
