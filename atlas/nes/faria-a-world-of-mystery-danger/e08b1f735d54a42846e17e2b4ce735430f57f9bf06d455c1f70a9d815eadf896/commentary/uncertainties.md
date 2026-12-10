# Commentary uncertainties (rounds 1-3 and final acceptance)

- Assumed window banks for fixed-bank code (no runtime proof): $D462-$D6F0 bank 2, $F724-$FE9B bank 4,
  $FE9B-$FF47 bank 5 (annotations `W`). Operands are labelled with a "window bank assumed" comment.
- Bank-1 "cave" engine: identified from the flashlight item/charge logic and sprite-drawn terrain; not visited in play.
- Bank-3 tower floors (8x8 rooms, stairs, doors) and bank-6 boss routines are static interpretations (low observed coverage).
- GameFlags1-3 ($695B-$695D) bit meanings only partly known; EventState ($718E) values partly known.
- Cheat-name routines (CheckCheatNameA/B) untested; SoundTestScreen (was TextPromptScene) is a sound test but how it is reached is unknown.
- Shared scratch bytes (Temp90/Temp92/Temp94, StripPadFlag, DoorIndex, ScratchLo/Hi, ZpContext, AreaWidthVar in the NMI)
  carry routine-local alias names; the base name only describes the dominant role.
- Unknown ranges (round 1): superseded in round 2 - pass-002 classified all of them except five lone bytes (below).

## Session B additions
- Several session-A routine names were misreadings and were renamed (list in commentary/progress.md); the old
  names may still appear in older analysis records (handoffs, leads) and refer to the same addresses.
- Story meanings: escort scene (TownNpcEscort), special area $0C, area $0A gate (EnterArea10FromField), the companion
  sprite conditions (DrawCompanion), GameFlags4 bits and ScriptMode7203 are mechanical readings only.
- Unread consumers: ScriptMode7203, UseItem2FFlag, RoomFlagShift, TowerHeaderByte, PortraitArgA/B, CaveUnusedD1,
  BattleUnused7157, ActionTmp7207, NmiScratchF6 have no reader in the classified code (RoomFlagShift is read only by its
  own shift update). Since pass-003 no unknown ranges remain, so they are write-only unless read through indirect
  addressing that static reading did not resolve.
- Quirks noted in source (not bugs fixed): EnemyTryShoot reads the code byte at $8006 as a "random" value;
  ComputeDirectionToTarget always sets the up-left diagonal when no other diagonal matched.
- UpdateSplitMarker's map-tile swap ($99 <-> $FF): resolved in round 2 (keeps an opaque tile under the sprite-0 marker). The role of BattleResult ($29) in non-battle callers is unresolved.
- Enemy stat field order (HP/attack/defence) is inferred from EnemyHitCheck and ComputeEnemyDamage, not from a trace.

## Round 2 (pass-002)
- (Superseded in round 3.) Five lone $60 bytes were left unknown in round 2; pass-003 classifies them as Static code
  (see the round-3 section).
- BossDefeatSequence / LevelUpCheck are static readings (bank context proven statically by redirect r001-a; no kill trace
  yet). Open points: the game meaning of ForcedBattleMode being incremented after bosses $F0-$F4; type $F6 getting a new
  frame pointer and BossSpiralEntrance (probably the final boss's second form); item $60 taken after boss $F1; collected-item
  bit $7E cleared after boss $F4; the $F7 branch (GameFlags4 bit 0) is unreachable from AwardEnemyExperience.
- BossDefeatSequence writes the sprite-palette address into ZpContext instead of PalettePtr before requesting an upload;
  harmless only if PalettePtr still points at SprPaletteBuf (set by SetupBossFormation). Not runtime-checked.
- GameFlags1 bits 0-4 are tower-boss victories (set by BossDefeatSequence, tested through LandmarkFlagBits). Older readings of
  bit 1 (HP regeneration, BattleMain) and bit 4 (encounter ward, RollEncounter) remain in the source; both may be rewards
  of those victories, or the bits may be shared. Unresolved without a progression trace.
- TestLandmarkFlag semantics corrected (EncounterStarted = 1 when the tower's bit is clear = tower not yet cleared), from the
  redirect r001-a trace; the post-tower SavedFlags1/LandmarkVanishShake hand-off is a static reading.
- The 16 pass-002 code fragments are unreferenced (Static); names describe mechanics only (dead JMPs, unused helpers).

## Round 3 (pass-003)
- The five former unknown bytes (phys $0C555, $0DF1A, $18010, $194DA, $1D1CA) are single RTS instructions labelled
  *_ExtraRts / Bank6Start_Rts. Classification only: none is referenced and none executed in any trace; reachability is
  not claimed. Bank6Start_Rts ($18010) is the weakest (no preceding barrier; a 1-byte pad would fit equally well).
- Runtime facts from redirect r002-a are artificial-scenario observations (patched script selector $56, cheat-name flags,
  room patches): ending = RunScript $E0 -> ScriptedTownWalk -> SceneSlideshow; OpeningScroll (was EndingSequence) is the opening scroll;
  final boss $F6 from the $E1 branch; $F5 immune to the sword. Natural trigger locations (elder's door, shop doors) unknown.
- TestConvPage polarity corrected from the code: a story page is used while its GameFlags bit is still clear. Which
  conversation pages correspond to which events is not mapped. ConvPageCondition's GameFlags3 bit 2 test (pages < $B1
  after the $B1 check) can never run.
- SpawnBossParts: the parts of the BossAiThreeParts boss can only be damaged while the player carries item $60; the same
  item is taken away after boss $F1. Which boss uses the three-part pattern, and the item's name, are not confirmed.
- DrawBossSprite: the final boss $F6 is drawn only while item 5 is selected and ItemOwned+5 is nonzero (probably an
  item that reveals it); not checked at runtime (the r002-a $F6 fight did not record the selected item).
- UpdateChannelPitch re-tests SndChannelBase+17 with X already replaced by the period index (probably a harmless slip).
- Music command routines renamed from their handler-table positions (MusicCmd_Marker/RepeatStart/Volume/Vibrato plus new
  labels PlayNote/Length/RepeatEnd/Instrument/Jump/Stop); the command meanings are mechanical readings.
- InitAfterReset runs story event $F7 at start-up; what it shows was not traced.

## Final acceptance (editorial audit, 2026-12-09)
- Renamed for consistency (same addresses; older records keep the old names): EndingSequence -> OpeningScroll ($0FCF9),
  IntroViewPan -> EndingWalkViewPan ($0B148), MenuSetAttrYesNo -> MenuSetAttrCopyTarget ($0786E). The last was also a
  wrong reading: MenuSetAttr group 2 is the copy-target slot list (group 3 is the YES/NO box), and the $95 byte it tests
  is the candidate-slot count from SelectSlotPrompt, now the local alias CopyCandidateCount (the TowerIndex byte).
- Eight generic data blocks previously noted as "no direct absolute references found" have consumers that build the
  pointer with immediate operands: CompanionFrames, PushBlockTiles, WeaponSpriteRecords, ProjectileFrames,
  StoryScreenTiles, MessageRecords, SubPaletteColours/palette sets, the music data (SongHeaderTable, 17 songs) and the
  sound-effect pointers/scripts (SfxScriptPtrs, 33 effects, bank 7 $DF8B-$E22F).
  Their notes now give the role and the extent shown by the consumer; internal field layouts beyond that, the number of
  palette sets/messages actually used and the picture shown by StoryScreenTiles remain unverified.
- Generic data blocks with no consumer found by the absolute-reference scan or an immediate-pointer search (bank 1
  $8000-$86BF and $86C0-$86E3, bank 5 $93C6-$93D9/$98CA-$98DE, bank 7 $FAE6-$FB03 and $FFD7-$FFF9, plus the
  unresolved parts of the larger referenced blocks) keep their phase-1 notes; format and consumer are unresolved
  (possibly reached through computed pointers or unused). The immediate-pair search is loose (its other hits, e.g.
  ConversationScene's CHR bank numbers $9A/$96, were coincidences), so absence of a hit is not proof of no consumer.

