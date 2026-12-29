# Commentary uncertainties

## Corrected in round 1
- Player side. Bit 6 of the player's attribute and of PlayerFacing means LEFT (StepPlayerSideways in bank 17 steps left when it is
  set; RunHeld compares it with pad bit 1, Left). Objects use bit 6 of ObjAttr the other way round (set = right). The zone names
  FacingLeft/FacingRight (238 records) and related comments had been written the wrong way round and were exchanged.
- Phase-1 names that the code disproves: PlaySongFar is SaveRegisters, PlaySoundFar is PlaySong, $FADA is PlaySfx, WaitFrame is
  AdvanceRandom ($D479 is the real WaitFrame), SetObjectVelX/Y are SetObjectHeading/Speed, PlayerStateDispatch is
  PlayerModeHandlers. In the room tables the second metatile table is top right, the third bottom left.

- First byte of a solid box list: any value but 0 makes everything below FloorY solid as well. Earlier comments said the opposite.
- Bit 5 of PlayerFlags stops the camera from following sideways; an earlier note called it "rising". Sound effect $10 writes the
  linear counter of the triangle, not the noise channel.

## Data that looks wrong in the original
- JunkSolidsRow4Page4 has no $FF of its own and runs on into the list of page 5. The wall meant for page 5 therefore stands at the
  right edge of page 4, and page 5 has nothing solid. Probably two lost bytes. The invisible wall was met in the emulator.
- PirateShipSolidsRow4Page10: the mast block ends at row $99 although the mast is drawn further down.
- IceCaveSolidsRow3Page4: the right wall is open between rows $41 and $57 although ice is drawn.
- GraveyardSolidsRow6Page13: the pit has no ledge at its bottom, the same pits on pages 15 and 17 have one.
- Two-column ledges inside masonry on rows 1 to 3 of page 5 of the pyramid; extra lines under water in the junk stage.
- Song 14 names instruments 35 and 36 for the triangle, outside the 35 entries of the tables. The triangle does not use them.

## Corrected in round 2
- AbandonStage was the normal stage exit (LeaveStage). The hidden object of Egypt room 1 is the MAP sign.
- START is the left item of the title menu; PRACTICE opens the menu of bonus games, which is not hidden.
- The hidden names need ten jumps, not pushes.
- The fourth word of a state descriptor repeats the main loop and does not point to a spare RTS.
- The lowest and highest line of the dragon heads, and the leap and dive sounds of the giant fish, had been exchanged.

## Open meanings
- Background pictures and tile grids that no single object uses are described only by size and palette. In the sprite sets, 95 grids
  have only their size: unused with the tile bank of their stage, map icons or title letters.
- The purpose lines of small tables (purpose.py) follow from the reader and the values. Most were not checked in the emulator.
- LaneFrontWidth and LaneMaskWidth have a third value that the height test never selects.
- Song 12 (a short closing phrase) has no caller: not in StageSongTable, not in BonusMenuSongs, not loaded by any PlaySong caller.
- UnusedPhrase: no pattern points to it.
- UnusedWordRecords (03:B66F): four records of three words behind the flyer ranges, no reader found.
- UnusedRowsByFloor (08:84D7): three rows in the form of the table at 08:84F3, no reader found.
- 00:84BB EntryPlayerChr: second group of five bytes, no reader found.
- UnusedBlockScript (00:8C75): first of the five block scripts, no record names it.
- 11:AA89 UnusedOffsets, 1E:C1A6 and 1E:D464: tables without a reader.
- Rooms 16, 17 and 20 draw when they are forced, but no start record or other selector was found; start records with room numbers 10, 12 and 255 look unused. Room table entry 10
  points at 0A:8F93, which is the phrase decoder.
- The solid box C0,00,96,9B,C0 in ValleySolidsRow9Page0 has its row limits in the wrong order and can never match.
- Nine music phrases have no end byte and run on into the following bytes. Eight share the tail of the next phrase or
  continue there; Song14Phrase44 ends on the first byte of SongTempos (0).

## No caller or no effect found
- 06:9A3B result, 11:A4A5 overlap result, the UnusedAnyOrder flag tested at 11:A98A, 07:B28E test of flag bit 4.
- Unreachable instruction pairs: 01:A035, 01:A942, 04:984E, 04:98DB, 06:9D7E. Boss object type $0C at 09:AD69 is never made.
- Seven unused $60 bytes are code (single RTS), by static inference and not executed. 00:9661, 04:936A, 06:902D, 07:AE0A, 08:84D6, 09:A7E8, 1F:E66E.
  08:84D6 is the least certain, because the three bytes behind it have no reader either.
- 14:8EE5 loads zero page $08 where the constant $08 was probably meant.
- Overlays 2 and 3 in bank 1D set up an MMC1 board; drum tables in the fixed bank are copies nobody reads.

Absence of a caller means that no static reference was found; indirect use cannot be excluded.

## Added in round 3
- Zones 00:97AC (zone 0), 00:97F3 (zone 2) and 06:96AA (zone 3) have reversed column limits and can never fire.
- Continue screen: it works when it is forced, but no route to it was found. State 15 clears ContinuesLeft first. This rests on
  reading the code and one played route.
- SpawnStompItem (1F:F0D6) makes an object of type 0 with frame 0. By its picture this is a small jewel-like item. The event itself
  was never seen in the emulator.

## Corrected in round 4
- Names given to sprites from their place in the code were often wrong. The list is in commentary/progress.md. Examples: the "door"
  of the bar is Moe's right arm, the "lamps" of the quiz are Krusty tokens, the "shadow" on the Great Wall is a black cover.
- In the fight with the fan (China), the ball drops when the fan has picture $32 and is thrown back otherwise. The text said the opposite.

## Added in round 4
- No object was found that uses China frames $4C and $4D (fin shapes) and $72, or soundstage frame $38 (a man in flowered clothes).
- What a sprite shows is a reading of small pictures. Unclear ones are described by shape only (for example "small spinning star").
- The evidence text of the map still says "open door" and "closed door" for 10:999A and 10:99A1. They are the serving and the resting arm.
  This is label text only; the bytes are Data either way.
- Eight single RTS bytes count as code by static inference only. The eighth is 08:8F84 (see the list above for the others).
