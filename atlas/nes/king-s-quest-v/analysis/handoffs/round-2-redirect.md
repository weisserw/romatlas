# Round 2 redirect handoff

- Input: pass-003, 524304/524304 classified, 0 unknown. Map, state and commentary were not changed.
- **Result: no lead changes a byte's kind or bounds. Commentary needs corrections.**
- Optional map text updates, ready: L12 (Messages evidence should say 1106 records, one overlapping the next) and L13 (19 regions, 464 bytes, Static to Observed; `observed-upgrades.json`).
- Evidence: `analysis/redirect/r2-a1/`. Findings: last section of `analysis/investigation.md`.

## Commentary corrections (lines in commentary/source/game.asm; edit the notes or render.py)
1. **Messages $665B-$6696**, lines 36081-36090 and 28386. Real starts are $665B, $6669 and $6678.
   - $665B "The man is too busy with his work to notice Graham." has no terminator and shows a stray "de.". No reference found. Probable original data bug.
   - $6669, face 12: "How goes it with you, good fellow?"
   - $6678, no face: "Not well, I'm afraid. This old wagon's always giving me trouble."
   - Remove MsgBeenMpohCastleAsHereSpaypeler. TownStreetScript6 starts with $6669 and $6678.
   - $665B decodes to $666A, so its last two bytes are the first two of $6669.
2. **Message count** 1105 -> 1106: lines 13 and 32016 (notes/overview.txt:6, render.py:610).
3. **Castle exits**, lines 28966, 28968, 29285, 29286, 29385, 29430, 29514-29516, 29599, 29600, 30174, 30176, 30177 (render.py:433). Replace "unlikely as a real link; perhaps a placeholder": the cell value is not in the room's walk map, so the exit cannot be taken by walking. The same holds for cell 4 of MordackBedroom (DungeonCell), line 29427.
4. **CastleRoomPositionWords**, lines 28995-29004 (render.py:544). Four tables of x,y pairs: +0 Mordack, +16 where the chaser enters, +32 where it waits, +48 where the beast takes Graham. The last covers only the three rooms with the beast.
5. **ChrRom**, lines 60424-60426 (notes/bankplain.txt:3), and ShowTextNametable, lines 49044-49046. $FE is blank. $FF holds eight cursor tiles, so the cursor stays visible over a window. $FD is all FF, no known user.
6. **MaskSpriteBehindScenery**, lines 58375-58378. Now run with an edited mask buffer: a column-aligned sprite gets a mask sprite for a cell it does not touch, and can be kept although hidden. Never counts towards a wrong drop.
7. **PickObjectAt**, lines 58660-58663. Now run: a zero test result still returns the object, and zero occurs on opaque pixels.
8. **Tool 1** at lines 17943, 29608 and 30185: PoweredWand or MordackWand.
9. commentary/uncertainties.md: close S1, S7, S8, S10, S11 and both suspected bugs.

## Still open
- S2-S6, S9, S12, the third header's address word, and the small unknown-role regions: no reader or reference found. A build tool or a sister ROM would be needed.
- L6: 19 routines have code form but no caller.
- L15 was not seen in natural play (145 sampled calls).

## Rejection review
No byte is unknown, so no classification was rejected. The strongest doubt was the overlap in Messages; it is inside one Data region and does not move its bounds.
