# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 commentary (2026-12-18)

Mechanics are documented from static reading of the code; game meanings below are tentative.

- Player forms (PlayerForm high nibble 1-7): treated as animal mounts/power forms by behaviour
  (separate attack handlers, speed limits, hit boxes). Which form is which creature is not
  established; names use form numbers only.
- PlayerForm low nibble 1 (swim mode, area $19 and floor attribute 1): the mechanics are certain (slow rise
  while A is held, slow sink on release, lower top speed; redirect r003-a L-014). That it is underwater
  swimming is the probable reading (area $0B return point lies on seabed scenery).
- EnergyMeter ($0390): decrements every 180 frames, refilled by fruit, tallied into score; zero
  sets PlayerDeathPending. "Energy" is the probable game meaning.
- FruitCountBcd ($0395): counter incremented by fruit pickups, a life per 100; the HUD shows it.
- Metatile attribute bits (MetatileAttributes): floor/ceiling/wall bits are clear from the tests;
  the low-bit special codes (1 swim, 2 end swim, 3 timed up/down bob, 4 hazard except for form 3, 5 hazard,
  6/7 behind/in front of the background, $10+ slopes) are mechanical readings.
- Object contact codes in ObjHitPoints ($F0+, $8x): described mechanically in PlayerTouchesObject.
- Script command names in bank 12 describe each handler's mechanics; the game-level purpose of
  several (e.g. command 93 CutscenePhase writer, command 48 flight to a point beside the player) is inferred.
- Boss handlers in AreaScrollHandlers (BossAreaSplitScrollA/B/C, PaletteSwap A/B/C) are named by
  mechanism; which boss uses which is not mapped.
- DebugFlags ($07DA) and demo recording to $7000 appear to be unused developer features (lead L-008).
- Main mode 12 points into a data table (lead L-009). Round 2: no store produces mode 11 or 12, so
  both slots are unused templates (redirect r001-a).
- No RAM operand is left numeric any more (resume pass). Mode-dependent bytes have mechanical
  shared names with per-mode notes in their symbol comments: ModeVarA/ModeVarB/ModeVarC ($D9-$DB),
  TextBoxRow ($2F, also the bonus-room choice), SharedEventCounter ($03D1), PalettePtr ($28/$29,
  also terrain attribute / text-box delay), AttributeShadow ($0400 page, also preview and
  read-back buffer), PauseAllowed ($0731, slot 1's ObjScriptTimer byte).
- Bytes that are only written (no reader found) are named by that fact: ItemSelectClearedByte,
  ClearedAfterReadback, ModeVarC, ClearedOnLifeEvents, ResetInitByte, SoundMarkerByte,
  ProbeOffsetXHigh/YHigh, SecondSplitScrollY. ProgressResetFlag and CursorSpriteX/Y are read but
  never set nonzero in this ROM (probable leftovers).
- Bank-header bank-number bytes are read through LowBankNumber ($8002) and HighBankNumber ($A002)
  to remember the mapped banks; the older "not read by code" header notes were corrected.
- $0320/$0330 are shared: metatile logging during map drawing and cheat-code history on the
  title menu (comment at TitleMenuInput).
- Data banks 0-9: consumers and pointer heads are documented in block notes; sub-tables are not
  split here (leads L-003/L-004/L-007; split later, see rounds 4-5). The six isolated $60 bytes of lead L-002 were
  unclassified at this point; rounds 2 and 6 below give their current status.

## Round 2 commentary (checkpoint pass-002)

- 12:$A016, 14:$C08A, 15:$FFDB are now Code (null export RTS stubs) and 14:$CBCE is Code (orphan
  no-op handler after AreaScrollHandlers). All four are unreferenced; reachability is unknown.
- 15:$FFDC and 15:$F65E: no reference decides between a stray RTS and a data byte (L-002b/d). They were
  unclassified through pass-005; see Round 6 for their current status.
- Modes 6 and 8 renamed from play evidence (L-010): mode 6 = boss-skip offer room (area $2A,
  NO = left exit, YES = right exit -> MapProgressEvent 2), mode 8 = stage-skip room (areas $2B/$2C,
  EXIT/SKIP signs, SKIP -> MapProgressEvent 1). The objects placed by PlaceStageSkipRoomObjects and
  the PlayerForm increment when leaving to area $0B are not identified.

## Round 3 commentary (checkpoint pass-003)

- 15:$E2C5 is now Code (ApplyChrBankRegisters, L-012): CHR-only entry into ApplyBankRegisters' loop.
  No caller or pointer is known; reachability is unknown.
- L-011 resolved by play: EXIT from the stage-skip room increments PlayerForm only when the saved area
  is $0B (observed 0 -> 1). The reason for this area-specific form change, and the placed-object roles,
  remain unidentified.
- L-013: $FFE0-$FFF9 labelled as the Nintendo internal header. The checksums are verified; the size,
  board and licensee code meanings follow the usual header layout and are tentative.

- Bank 6-9 sub-blocks (pass-004, L-007): each block runs from its header-pointer head to the next head.
  Formats in the notes come from the consumers (pointer table at the head, then records); exact table
  ends, record boundaries and the object-script/sound-stream bytecode are not decoded.
- Round 5 (pass-005, L-016/L-017): HitReactionScriptPointers (was SavingStateObjectScriptPointers) is
  reached only by types $70-$77 under the static definitions (redirect r004-a), so indices 8-15 do not
  occur. The bank 8 script area is split at proved heads; TitleLogoObjectScript's end ($9EA8) is assumed
  from the next pointer target. VramScripts entry 6 ($0300 = TitleMenuRecord) has no static selector and
  holds VramBuffer-format bytes; it is described as a probable leftover, not proved unused.
- Banks 0-5 (L-003): split only at header-referenced heads. Tileset and block-set extents are exact
  (palette n bytes + 16n tile bytes; block sets end at the highest used block). Screen-map sizes come
  from area records and are not split; bank 4 maps 3/4 and bank 5 bytes $9669/$9680 have no known reader.

## Round 6 commentary (checkpoint pass-006)

- 15:$F65E (physical 128622, between DeathWaitForSound and MovePlayerSpriteDown) and 15:$FFDC (physical 131052,
  after FixedBankNull) are each a single $60 byte with no known reference. The map marks them generic Data with
  Manual provenance because the user authorized that fallback; it is not structural proof. Their meaning is
  unknown, and whether each is a stray RTS opcode or data is still unresolved (L-002d/L-002b,
  analysis/residual-fallback.md).
- PrizeFruit (11:$BC6A) overwrites the low byte of the prize-list pointer before reading through it, so the energy
  amount comes from $BD01,Y and not from the list entry. The mechanics are certain from the code; that it is a
  programming slip is only probable.
- Accuracy pass (banks 10-15 code read in full): remaining doubts are about meaning, not mechanics. Not identified: the
  objects in StageSkipRoomFixedObjects ($AD, $C1, $C2), the scene behind ScriptedEventShakeScreen, what the attribute-3 bobbing
  tiles and the BossAreaCentrePush strip depict, and why ScriptCollectTenFruit (command 102) leaves energy unchanged.
