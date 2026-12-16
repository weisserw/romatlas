# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

- IRQ vector target $C2E4 (file 0x1C2F4) is a single RTI ($40) byte inside a phase-1
  generic data region; the remainder starts InitTable079F_Src.  Structural fix belongs to
  redirect/disassembly (lead L1-007).
- Unknown 3-byte slivers between branches (e.g. $C6C3, $C6CD, $D293, $D36C, $D7E1) decode
  as jmp/jsr to neighbouring code - likely dead code after `bne/jmp` pairs; left unknown.
- EnemiesLeft ($AB): role inferred from initial value 40, DecEnemiesLeft being called when
  overlay blasts hit objects, and story triggers at 19/16/3/1.  Not runtime-verified.
- PlayerHealth ($AC), clock ($AE-$B0), EventStage ($AD): inferred from initialisation and
  arithmetic; meanings of individual story flag bits ($78-$7D, $0779) are unresolved.
- Tile scripts: interpreter A = player collision, B = attributes/shot hits, C = draw-time
  tile substitution; special cell type codes (4-9, $0A, $80) are unnamed.
- MainState 2/3 = "transition" states (probably elevator/stairs selection), 4-8 area exits,
  $0B death sequence, $0F game over/ending: tentative from code only.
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
