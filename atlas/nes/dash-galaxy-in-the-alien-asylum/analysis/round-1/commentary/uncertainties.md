# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 commentary (checkpoint pass-001)

Unclassified bytes (phase-1 unknown, explained in source, not reclassified here):
- $93d7 (1): almost certainly the final button byte of DemoInputScript. ReadJoypad reads the
  script as (frames, buttons) pairs starting at index 2; the 61-byte table ends on a frames
  byte ($ff), so the pair needs this byte ($20 = Select). Redirect can reclassify (L-002).
- $964f, $9bf3-$9bf4 (RTS values), $e7c0 (INY value): unreachable bytes after jmp/rts; probably
  dead padding/code. $b345-$b347 and $b495-$b497: duplicate `jmp RoomFrameTail` not targeted by
  PlayerStateTable (L-003).

Tentative names (mechanics are established, game meaning is not):
- KeyCount ($0565, pickup $48): consumed when walking into type-$0c floor tiles (chain blast);
  without one the player is hurt (OxygenFastDrain). "Key" is a guess.
- PowerPieceCount ($0568) / InvincibleTimer ($0569): every 10th pickup $4e starts a timer that
  suppresses enemy contact; the item's in-game name is unknown.
- SpecialMode0584 / RoomTimer0585: set by activating a type-$0e room tile; changes controls and
  animations $13-$16 until the timer expires (maybe a lift/teleport/jetpack).
- CheckRoomExit branch sense: door (type 7) returns to the floor only once RoomPickupsLeft is 0;
  while pickups remain a type-$10 tile completes the floor. Coded behaviour; not verified in play.
- JumpHeight0581, JumpFlag0582/0583, Flag055A, BombAux0579/057A, FloorCounters ($05ec),
  ObjF_0664, ProbeBase05A4 (no writer found): roles only partly or not identified.
- Screen descriptor 3: no LoadScreenDescriptor caller with A=3 was found.
- Sound request values are listed by context only; sounds were not auditioned.

Generic data left unsplit (format partly known, documented at the block head):
- $83d2-$84ad and the stream data after SoundInstruments ($851e-$90ab).
- $baed block (palette pointers/palettes, room palettes $bba1, room metatile tables $be84/$bf0b).
- $c5ac-$c6c8 (before FloorMetatilePtrLo; consumer not identified).
- $cec4 MetatileTypeIndex / $cf93 TileTypeTable extents.
- $df9f-$e560 animation pointer tables and 5-byte animation steps.
- $ed18-$fff9 spawn templates, frame geometry tables, graphics-set metasprites and RLE nametables.
