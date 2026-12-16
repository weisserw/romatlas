# Commentary uncertainties

Carry forward relevant phase-1 ambiguities as their regions are reviewed.

## Round 1 commentary (checkpoint pass-001)

Unclassified bytes (phase-1 unknown, explained in source, not reclassified here):
- $93d7 (1): almost certainly the final button byte of DemoInputScript. ReadJoypad reads the
  script as (frames, buttons) pairs starting at index 2; the 61-byte table ends on a frames
  byte ($ff), so the pair needs this byte ($20 = Select). Redirect can reclassify (L-002).
- $964f, $9bf3-$9bf4 (RTS values), $e7c0 (INY value): unreachable bytes after jmp/rts; probably
  dead padding/code [Superseded by pass-005: $9bf3-$9bf4 are now ResidualBytes_9BF3, generic Data via the user-authorized Manual fallback; meaning still unknown, not evidence-backed. See Round 5.] $b345-$b347 and $b495-$b497: duplicate `jmp RoomFrameTail` not targeted by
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

## Round 2 commentary (checkpoint pass-002) - supersedes items above where noted

Resolved by pass-002 (round-1 notes above are historical):
- $93d7 is now part of DemoInputScript (62 bytes, 31 pairs); last pair ($ff, Select) is a
  probable fail-safe, not observed in the natural demo probe.
- $b345/$b495 are Code/Static (UnreachedFrameTail_B345/_B495); reachability still unresolved.
- Former generic blocks are now labelled sub-regions: palettes/room metatiles ($baed-$bf91),
  FloorMetatiles ($c5ac), MetatileTypeIndex/TileTypeTable, AnimScripts ($e027), graphics-set
  tables Set0..Set4, FloorScripts ($f2aa), three RLE nametables.

Still open:
- $964f, $9bf3-$9bf4, $e7c0 remain unknown (single unreferenced opcode-valued bytes). [Superseded by pass-005: $9bf3-$9bf4 are now ResidualBytes_9BF3, generic Data via the user-authorized Manual fallback; meaning still unknown, not evidence-backed. See Round 5.]
- DataTail_FFB5 ($ffb5-$fff9, 69 bytes, mostly zero): no reader; probably padding.
- BarTiles $d7ab-$d7b7 (13 bytes after the 6 used entries): no reader found; role unknown.
- SoundPeriodTable is 14 words ($83b2-$83cd, word 0 unused for rests); SoundTrackTable0-3
  ($83ce-$84ad) now labelled from SoundTrackTablePtrs.  Note values 14/15 would index into
  SoundTrackTable0; no bound check exists, presumably unused (L-014; stream grammar still partial).
- Screen descriptor 3 points at the same 8 bytes as descriptor 2 (L-009); still no A=3 caller.
- EnemyAI_20 calls ObjectTileProbe with A left over from the ObjAnim compare; only TileDown is
  used, so the stray second offset appears harmless.
- Tentative names listed above (KeyCount, PowerPiece, SpecialMode0584, JumpHeight0581, ...) unchanged.

## Round 3 commentary (checkpoint pass-003) - supersedes items above where noted

Resolved by pass-003:
- Sound block $8394-$90ab is now 15 map regions (SoundDurationTable .. SoundPhrases, plus the
  1-byte SoundDataTail_90AB); stream grammar tiles exactly (108 tracks, 27 phrase-offset tables,
  115 phrases).  The round-2 "grammar partial" note is superseded.
- $e7c0 is Code/Static: orphan INY that would skip a whole 3-byte metasprite piece from its dy
  byte; probably the target of a removed vertical off-screen test (SprBaseYHi written, never read).
  No caller found; reachability unresolved (L-015).  Not called dead code.

Still open:
- $964f (L-016) and $9bf3-$9bf4 (L-001) remain unknown: unreferenced RTS opcode values; leftover
  return vs filler undecided. [Superseded by pass-005: $9bf3-$9bf4 are now ResidualBytes_9BF3, generic Data via the user-authorized Manual fallback; meaning still unknown, not evidence-backed. See Round 5.]
- SoundInstruments records 27-28 ($85f6-$8605): instrument-shaped but never selected.
- SoundDataTail_90AB: extra $ff after the last phrase terminator; no reader.
- Note values 14/15 (SoundPeriodTable overrun) are unused by the ROM's phrases (notes 0-12 only).
- Other round-2 open items (DataTail_FFB5, BarTiles tail, descriptor 3, tentative names) unchanged.

## Round 4 (checkpoint pass-004)

Resolved by pass-004:
- $964f is Code/Static (region 589, L-016): redundant RTS inside DrawHudStatus after the bomb
  path's jmp @oxygenBar, spanned by the routine's own beq @byFrame.  No reference; probably a
  leftover return.  Reachability unresolved (not observed, not proven dead).

Still open:
- $9bf3-$9bf4 remain unknown: L-001 rejected in pass-004 (data roles falsified, but no positive
  code constraint; code vs orphan leftover bytes undecided, precedents $90ab/$ffb5). [Superseded by pass-005: $9bf3-$9bf4 are now ResidualBytes_9BF3, generic Data via the user-authorized Manual fallback; meaning still unknown, not evidence-backed. See Round 5.]
- All other round-3 open items unchanged.

## Final editorial acceptance (pass-004)

No new evidence; the Round 4 list above is the final residual set:
- $9bf3-$9bf4 remain unknown (L-001 rejected; code vs orphan leftover undecided).  Whole-ROM
  classification is therefore incomplete (65550/65552 bytes classified). [Superseded by pass-005: $9bf3-$9bf4 are now ResidualBytes_9BF3, generic Data via the user-authorized Manual fallback; meaning still unknown, not evidence-backed. See Round 5.; classification is now 65552/65552 of which 2 bytes Manual fallback, evidence-backed 65550/65552.]
- Reachability of $964f, $e7c0, UnreachedFrameTail_B345/_B495 unresolved ("probably dead" wording only).
- No-reader blocks: SoundDataTail_90AB, DataTail_FFB5, BarTiles tail, SoundInstruments 27-28.
- Tentative names (KeyCount, PowerPieceCount, SpecialMode0584, JumpHeight0581, JumpFlag0582/0583,
  Flag055A, BombAux0579/057A, FloorCounters, ObjF_0664, ProbeBase05A4) keep their hedged comments.
- Sounds not auditioned; screen descriptor 3 has no known caller.

## Round 5 (checkpoint pass-005, Manual fallback)

- $9bf3-$9bf4 (region 590, ResidualBytes_9BF3) are now generic Data with unknown meaning, marked
  by the user-authorized batch-only Manual fallback (pass-005, confidence 0.0).  This is NOT
  evidence: the bytes are not proven data and were never observed being read or executed.  Both
  hold the RTS opcode value.  L-001 negatives stand (not the HexDigitTiles head, not
  fill/alignment, no reference).  Code (duplicate returns) versus orphan leftover remains
  unresolved by evidence.
- ROM classification 65552/65552 bytes, of which 2 bytes are the Manual fallback;
  evidence-backed 65550/65552.  All other residual items in the list above are unchanged.

## Final editorial acceptance (pass-005)

No new evidence.  Final residual set:
- $9bf3-$9bf4 (ResidualBytes_9BF3): generic Data with unknown meaning, classified only by the
  user-authorized Manual fallback; not evidence-backed (code vs orphan leftover unresolved).
  Classification 65552/65552, of which 2 bytes are fallback; evidence-backed 65550/65552.
- All other items in the pass-004 final list (reachability of $964f/$e7c0/$b345/$b495, no-reader
  blocks, tentative names, sounds not auditioned, screen descriptor 3) are unchanged.
