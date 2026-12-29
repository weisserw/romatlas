# Open points in the commentary: Shatterhand (NES, US)

Addresses are 8 KiB bank:CPU address. The commented source and the map agree in bounds, kinds and names, with one intended exception: at $06:82E7 the map names the whole block of 31 text records (EndingTextRecords), the source only its first six (EndingText_CompanyMarkRows).

## Known limits
- Single wrong statements may remain in every bank. All 1709 routines were compared with their comments, and every error found was corrected, but a later check of 149 comments still found two wrong or incomplete ones. The rebuilt ROM is byte-identical; that proves the bytes, not the explanations.
- About 4,000 numbers in the code are still plain: animation, tile, speed and timer values.
- Characters, robots, weapons, sprites and pictures are named by what they look like and do. These are not official names. The introduction, the ending pictures and the entrances of bosses E and F were watched in the emulator; most other sprite names come from still sheets and from the animations that use them.
- Tables in bank pairs $08-$09 and $0C-$0D were compared with their data or readers. Other data regions were read only where their text or name was in doubt, and many have a name but no comment of their own.
- Animation scripts were checked by drawing two or three of their pictures, not by watching each one in play.
- Ranges, speeds and chances in comments come from the code, not from measured play.

## Likely bugs in the game
Read from the code. The first two were also forced in a run by keeping all sixteen shot slots busy, and both hang the game; they were not seen in natural play.
- $02:8699: FallingEmbers pushes a byte and leaves by a branch without pulling it when no shot slot is free. The RTS then goes to a wrong address.
- $06:84D6: with no free shot slot, boss D's flash and arrow write their type at index $FF, which is StageEventCounter ($087F mirrors $7F).
- $0F:FCEA: RestoreActiveScroll writes the horizontal scroll over ActiveScrollY and sends it as the vertical scroll; a load seems to be missing.
- $08:849E: MarkPunchHit seems meant to record the side of a hit in bit 6, but the test before it leaves the same value for every hit.
- $03:BB4C: the wall spark's fourth try repeats the third direction.
- $02:9ED5: while the floor shakes, SwordBoss_LandShort runs on into the next routine and steps its animation twice per frame.
- $0E:CB50: ObjectAlternateCollision has 20 entries; higher behaviours read the code behind it, as happens in every boss fight. ShotTestRates at $08:895C (3 bytes, index up to $2F) is read past its end in the same way.
- $03:BBF4 loads zero page $7F where an immediate looks intended. $0D:B749 stores a Y value that is overwritten before use. $0D:BA5B puts a page carry into the wrong scratch byte, which matters only if the row crosses a page.

## Code without a known caller
"No caller" means no static reference and no execution in the recorded runs. It is not proof.
- Entries: $02:809C, 9D2E, 9FC2, 9FEA; $03:AAD5, AE47, BE60; $0C:8B28 (reached only through the unused slot $0C:800A), 8C42, 8C83; $0D:A45C, A479, B59E, BB1B (with its lists at BB4D); $0E:C006, C111, C1A6, C1D4, C2A6, C3DB, C3E0, CA3A, CAD8, DFBC; $0F:EAA8, F08B, F133. $02:9FF8 is reached only from 9FEA. Behind $02:9D2E and 9FC2, $03:AE47, $0D:B59E and $0F:F08B, the code continues in a routine that is used.
- Four unused service slots jump to $0000: $02:8007, $04:8037, $04:803A and $08:801C.
- Unreached code behind a jump or return: $02:888D, 90DC, 9F7F; $03:B10A, B121, B21E, B258, B905, B92B, BADF; $08:8756, 889C, 8A02; $0C:9D2F, 9FB1; $0D:A002, A178, A836.
- Area A's sky events ($09:A0EF, A0FC) and camera lock ($09:A109) are in its handler table, but no event map entry selects them.

## Data without a known reader
- UnreferencedMusicFragment ($00:9872). The sequence commands $E6 and $E7 have handlers but do not occur in the music or effects.
- Palettes at $0A:8080 and $0A:80A0, and five zero bytes at $0F:E27C.
- Spawn group 26 of the last area, and sprite layouts without a tile list.
- Metasprites $0FA-$12B, the suit on a fence: they name used poses again, but without a CHR bank.
- The standing figure in CHR bank $63.

## Meanings that remain uncertain
- LoadedStageId also counts opened crates; whether that is intended is unknown.
- Entry $08 of the game-state table points at palette data ($D1C9); no code that sets state $08 was found.
- Room maps, block tables and event maps overlap their neighbours. A named start is the address the pointer uses, not a claim about the original source.
