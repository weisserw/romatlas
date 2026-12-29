# Commentary uncertainties

Names below are the labels in commentary/source; `bank:address` is the CPU address. Nothing here blocks reading.

## Structural questions for redirect
1. 7:FFFE (IrqVector) is classified as RoomObjectList_7_FFFE. It is the interrupt vector.
2. Three pointer tables are split after their first byte: 7:EFAE/EFAF (room layouts), 7:F156/F157 (metatiles), 7:F202/F203 (attributes). Each pair is one word table; the source writes them as `.byte <X`, `.byte >X`, `.word ...`.
3. 7:F16C and 7:F218 are two-byte pointers (side-view metatiles and attributes), classified as plain tables.
4. 5:8442 is a separate RoomObjectList only because the object bytes $42,$84 at 5:8073 look like a pointer. It is the middle of the list for area 3 (TopObjects_Area03_Rooms23).
5. 5:88EC (PtrTable_RoomObjectsByGroup_07) is one byte, $FE: an empty object list, not a pointer table.
6. 1:BA28 is mirror data (BossMirror). Entry $41 of ObjectTypeTable points at it, so object type $41 has no real state table. Does any object list use type $41? None was found.
7. 3:8000 holds the bank number and then ExtraSpritePositions (Y, X pairs, $FF end) in one region.
8. 6:89A6 (ShaftStrip data, 144 bytes) holds three strips of 48 bytes; a reference was found for only part of them.
9. 4:8885 AreaMapCells has six entries but is read with area numbers up to 10, so higher areas read the first bytes of RoomExits. 4:9B5E FloorOpenPath also reads one step past its end. Confirm in play that the values are harmless.
10. FullScreens entries 4 and 5 point into TransceiverPages, which has another format; no caller with these numbers was found.
11. Screen_Empty (7:D006) has no end code of its own and runs on into Screen_EmptySecond.
12. FloorBlockPointers: entries 0-3 are bank 5 addresses, 4-13 bank 2 addresses inside packed metatile data.
13. One zero byte in the sound data of bank 0 is reached by no sound.

No bytes classified as data were found that look like missed code, and no code region reads like data.

## Code without a found caller
0:8088 and 0:8242 (first instructions only), 3:A3FB (first instructions only), 4:A6E0 UnusedWaitForA, 7:C41C SelectBankSeven, 7:C936 SubFromZpWord, 7:DA27, 7:DD1F, 1:A7CA UnusedAmbushBossStand, 1:A7FD UnusedChaserStand. Data without a found reader: 1:B4C0 (4 bytes), 1:B9AB (2 bytes).

## Behaviour not settled by reading
- $20 (titleChoice) is written once from the title menu; no reader was found.
- 7:E63C WeaponNoise branches into the middle of LimitWeaponAmmo during the countdown. It looks like a slip in the original.
- 6:BB3E stores to objWork3 without ",x"; it hits object 0.
- 4:8F3F: the branch for objWork4 <> 0 (sound without explosion) seems unused.
- Sound numbers $01-$04 and $7C and a few music numbers have no found caller; they keep their number as a name.
- Sounds are named after the event that plays them. None was listened to.
- Object looks were taken from decoded tiles for the hover gunner ($30), the mounted gun ($1F), Snake's poses and the missile launch. Other objects are named from behaviour, messages and data.
- The bank-to-area assignment of pattern tables comes from AreaChrBankPairs; the tile sheets were looked at, single tiles are not catalogued.

## Uniform data families
About 1,770 records (metasprites and their shared layouts, room layouts, metatile groups, patrol routes, envelopes, sound streams, icons) were reviewed by format, decoder and table, not one by one. review.json says so for each of them. Texts, messages, radio talks and scripts were decoded and read.
