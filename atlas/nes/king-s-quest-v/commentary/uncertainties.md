# Commentary uncertainties

PRG offsets exclude the 16-byte header. The map was not changed. Round-2 text: `analysis/round-2/commentary/uncertainties.md`.

## Closed in round 3 (from the round-2 redirect)
- **S1 Tool numbers.** Tool byte and `$70B1`/`$70B2` hold byte 1 of the item record. Tool 1 is either wand.
- **S7 Castle exits.** The cell values of these exits do not occur in the rooms' walk maps, so they cannot be taken by walking. Same for cell 4 of MordackBedroom.
- **S8 CastleRoomPositionWords.** Four x,y tables: Mordack, chaser's entry, chaser's waiting point, and the point for the beast, which only three rooms need.
- **S10 Picture symbols.** The packs hold 774 symbols; the 775th is read from whatever follows.
- **S11 Message starts.** `$665B`, `$6669` and `$6678` are starts. `$665B` has no end mark, runs into `$6669`, and has no reference.
- **PickObjectAt and MaskSpriteBehindScenery.** Both bugs were shown by running the routines from artificial states (chosen pointer positions, an edited mask buffer). In 145 sampled calls of normal play the second did not occur.

## Structural questions still open
- **S2** Room header byte 7, low nibble.
- **S3** The word after the tool byte of a response group, `$FFFF` in all 246 groups.
- **S4** Motion record byte 3 and the last four bytes of a region shape.
- **S5** GlobalResponses byte 3 and PasswordRoomListUnread: no reader found.
- **S6** PasswordFieldTail and UnreadTextTail (`00 FF 00 00`).
- **S9** Labyrinth cells: only exit bits, two view values and neighbour numbers are understood. `$1F`, `$3D`, `$14` and `$E0` are compared directly.
- **S12** Two actor definitions (0xE811, 0xFAB4) and one script (0xF9ED, UnusedTakeRopeScript) have no reference.
- UnresolvedHeaderForm (0x3FFBC): the address word fits no segment.
- UnresolvedPairBeforeBootScript (0x1226C), UnresolvedTableGap (0x3B098), UnresolvedSetRecords (0x3CA1E), UnresolvedBlankRecords (0x3CA4E), UnreachedNotes1-4, UnplayedWaveform (0x3FD71).
- 19 6502 routines and six bytecode routines (0x20C3, 0x50FF, 0x674C, 0x7A8C, 0x7C24, 0x8DB3) have no caller. 0x8DB3 is a script command that no script uses.

## New in round 3, for redirect
Read from the code only; none was run. None changes a byte's kind or bounds.
- **N1 SearchFromBottom (0x0604).** The stop address lies `$550` below the start, not a multiple of the 28-byte row (map size `$5B0`). An empty column would not end the scan, which would run on below the map.
- **N2 Articulation 20 (EffectSilence).** SoundFrameUpdate accepts 1-19 only, yet eleven notes ask for 20.
- **N3 StopSfx.** It clears the frame count, after which SfxTick skips the channel. The channel is not given back to the music until a later effect on it runs out or a song is stopped. The same holds for effects of length `$FFFF`.

## Unresolved meanings
- NativeCallTag (`$E7`), SaveRamMark (`$7FF0`) and ChrBankWritten (`$68AE`): written, no reader found.
- Event flags have names taken from the scripts and routines that set or test them, not from the original source. Room flags 0-3 change meaning from room to room.
- `$7640.0-.2`, `$7643.4` and `$7647.2` keep addresses: their part in the opening and in Cedric's arrivals is only partly clear.
- GrahamOnWater serves both the boat and walking in water, by direction table (`$74`, `$7C` boat, `$84` water). This is inferred from where each table is used; the frames were not viewed.
