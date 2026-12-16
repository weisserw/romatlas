# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

- (Resolved in pass-003) IRQ vector target $C2E4 is now the 1-byte code IrqHandler (RTI);
  the 3-byte jmp slivers are code, commented as unreachable (DEAD_SLIVERS in names_r2.py).
- EnemiesLeft ($AB), PlayerHealth ($AC), EventStage 7 finale, clock 4:00 countdown and
  LevelIndex floors were confirmed in the round-1 redirect runs (artificial states, lead
  L1-008).  Meanings of most individual story flag bits ($78-$7D, $0779) remain unresolved
  beyond the ending selection (StoryFlags7A bit3 / StoryFlags78 bit5).
- Tile scripts: interpreter A = player collision, B = attributes/shot hits, C = draw-time
  tile substitution; special cell type codes (4-9, $0A, $80) are unnamed.
- MainState 2/3 = elevator menus, 4-7 area exits, $0D/$0E blasts, $0F game over/ending,
  $10 cut-scene: confirmed in play; $0B death and $11 resume remain code-derived.
- $0300-$03BF is sound-driver RAM; PauseFlag ($0303) semantics are a guess.
- $03C0 is used both as an attribute shadow and as the source of text rows.

## Added in round 1 part 2 (banks 2-6 body review)
- WeaponMode ($B1, formerly "ClockMode"): 0 SMG / 1 pistol established from ammunition use;
  mode 2 (PickupFlags bit2 item, type-3 shot) and 3 (type-4 close attack, "unarmed") are
  inferred.  Enemies use point-blank attacks only in modes 2/3 and bursts only in 0/1.
- PlayerMode ($B2) B-actions: 0/1 throw $52/$53 (flash / explosive by their effects), 2 run,
  3 turn mode around a pivot cell ($80) - the purpose of turn mode and of the "flash aimed at
  the marker" sequence (UpdateFlashTimer, SpawnFromOverlayTable) is not identified.
- Item identities are named by effect only (PickupRadio = bit4 item enabling story texts,
  PickupMap = bit7 item drawing a marker); pickups $5E, $62, $65, $68, $6A keep neutral names.
- Score ($A9/$AA) is incremented per defeated enemy but no reader was found in the reviewed
  screens.  DefeatTimer ($071F/$0720) and RecordKeepOpen ($0735) roles are tentative.
- Alternate rooms (AltLevelFlag 1-8): one-axis rooms with dodge poses; their story role
  (e.g. ducts or shafts) is not established.  AltRoomDodge makes enemy shots miss.
- HUD/status values: AmmoLoaded max 15, clips of 40, max 6 clips - from code; the meaning of
  item counters ItemCountA/ItemCountB as throwables follows from ThrowPlayerObject.
- Sound/music constant names describe the observed trigger, not the audible content; ids
  $01, $0D, $14 and $24+ are left numeric.
- BlinkObject/DrawObjectAlt per-object counters (EnemyRouteIdx+6,y, EnemyRouteNum bit4,
  ThrowParam+2,y) index beyond the 7-slot arrays; their purpose is unresolved.
- Data tables: formats are derived from readers; bank 0/1 map, metatile and tile-script
  bodies, song/effect stream contents and screen text streams are not decoded byte by byte.

## Added in round 2 (pass-003)
- $C7D0 (file 0x1C7E0): single unknown $60 byte; unreachable rts or padding cannot be told
  apart without a reference (none exists) - kept unknown with a boundary note.
- UnusedLevelCellPointer ($EF32): no caller; its strides (LevelSize, LevelRowBytes) do not fit
  the LevelScriptBase block it indexes, so its original purpose is unknown.
- SndNoiseSkipArgs / SndCmdSkip1 (bank 6): unused handlers; which command they once served
  is unknown.
- Level blocks: the 32 bytes $8B70-$8B8F in bank 2 (after the 2x2-screen Lvl7Map) and the
  inner formats of tile scripts and trigger lists are only described through their readers.
- Bank-tail fill (bank 4 $BE5D-$BFEF, bank 7 $FEF6-$FFEF, bank 4 $8E6F, bank 2 $BFE4) has no
  reader; "unused fill" is an inference from bit patterns.

## Round 3 (pass-004, same map as pass-003)
- $C7D0: lead L2-001 (Code Static, unreachable rts) was rejected by the round-3 disassembly.
  Bounds, missing consumer and missing fill rule out alternatives equally for both readings;
  the rts;rts precedents rest on jump-table references and the sliver precedent on 16-bit
  operands, neither of which a lone $60 byte can provide.  Unreachable rts vs stray byte is
  undecidable without a reference or fetch; the boundary note says so.  Terminal unknown (1 byte).
- Elevator stop mask/direction ($0788/$0789) are now confirmed in play (floor-30 run) and
  documented on the RAM symbols and TransitionStateA; elevator B (MainState 3) is read by
  symmetry with A and not separately exercised.

## Final pass (pass-005 rebase)
- $C7D0 (file 0x1C7E0, physical 116704, fixed bank 7, 1 byte): pass-005 classifies it as generic
  Data (region 1056, provenance Manual) with unknown meaning. This is a USER-DIRECTED MANUAL
  FALLBACK explicitly authorized for the residual unclassified bytes; it is not an observed or
  statically proven data role. The evidence above is unchanged: unreachable rts vs stray byte is
  still unresolved, no consumer, format or label meaning is known, and none is assigned. The round-1
  and round-3 "kept unknown" entries above describe the pre-pass-005 state.
- Local @LXXXX labels: loop heads and shared rts/rti exits now carry structural names
  (@Loop/@Return); the remaining @LXXXX forward skip/merge targets have no separate role names.
