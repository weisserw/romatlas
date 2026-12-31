# Commentary uncertainties

Addresses are PRG bank:CPU address. They are given here only; the source uses names.

## Four bytes mapped by a user-authorized fallback, not proven
The map has 262156 evidence-backed bytes, 4 fallback bytes and no unknown range. The 4 bytes are generic data only because the user authorized an exception to structural proof (`analysis/handoff-r2-disassembly.md`). Their meaning is unknown, and code versus data is still open.
Each byte is $60. No caller, branch or pointer table that was found reaches one of them. The redirect investigation (`analysis/handoff-r1-redirect.md`) looked again and found no proof for either reading. Nothing new was found since.
- B:B3EA and E:DAD0 each sit between a `JMP` and a proven entry. An `RTS` left behind the jump is the more likely reading, not an established one: 31 jumps in the ROM are followed by $60, 28 of these bytes are proven `RTS`, but all 28 have a branch or table leading to them. A filler byte remains possible.
- A:8B29-8B2A lie between the end of a sound stream and the first routine. As notes they would be outside every value the sound data uses, so sound data is unlikely. Filler and two `RTS` both remain possible.

## Meanings inferred from pictures or behavior, never named by the game's text
- Items club, claw, bow, knife, dagger and blowgun: named from their icons and use, never by the text.
- Item $23 (two are needed before the final event) is described only by number. It is collected silently. Dialog $2A ("HUM... A LIGHTENING STONE.") fits its picture, but no known code opens that dialog, so the name stays an inference.
- Enemy names are descriptions of the sprites, except where a dialog names the person (Livingston, Alnuk, Mortuk, Amut, Tinok, Chilo, Sir Geoffrey, the Gut).
- Unnamed people such as the masked hermit and the hooded thief are described, not identified.
- Slides 7-12 are described as Livingston's portrait and the temple rising. The game's text does not explain the pictures.
- Music and effects were decoded and read as notes. They were not listened to, so songs are numbered, not titled.
- Player state $15 shares the bow animation and has no known entry.

## Behavior that looks like a slip in the original; described, not proven unintended
Checked by experiment in the redirect phase, mostly with patched RAM. This shows what the code does in that state, not that normal play reaches it.
- ApplyCheckpoint computes mapCell and the last visited cell in 8-pixel units, 32 per row. All other map code uses 16-pixel cells, 16 per row. Its mapCell is never used. The last visited cell is: for checkpoint 0 it is $BB instead of $AD, so the start cell is entered without pressing A. Checkpoints 1-6 showed no difference while idle.
- SpawnPlatforms looks for a free slot; slots 0-7 are only checked for other platforms, not for enemies. A platform can overwrite an enemy in slot 0 and is then created twice. That needs eight live enemies, which was not seen in a platform room.
- The first pass of UpdateGateScroll writes one byte in front of tileChangeData, into enemyPaletteStage + 11. The byte is rewritten before it is used; no visible effect.
- The kelka keeper's gift branch with the Cranis power clears pickupItem indexed by the enemy slot. Only slots 0-3 hit a pickup; slots 4-7 write behind that array.
- captorEnemy uses 0 for "free". An enemy in slot 0 therefore cannot keep the player: confirmed for the crocodile and the plant, not tested for python, spider and moth.

Found by reading the code in the editorial pass; no experiment was run:
- SpawnPlatforms reads projType,x with X = 8-15, which is projTileBase. A projectile slot can count as taken by an old tile base.
- LimitColumn in the gate code would loop forever for columns from $20, but the value is at most $1E there.
- The second probe of EnemyTerrainCollision and the projectile terrain test find the borrow of a negative offset without counting the fine scroll. Near X $80 and just past a page edge the probed page can be one off.
- SpawnEnemies places enemies left of the camera one pixel off, because the fine scroll is counted plus one.
- DrawMetaspriteVFlip does not drop tiles that leave the page at the top or bottom; the other drawers do.
- The gnat swarm calls the damage routine with a contact damage of 0.
- EnemyAimAt treats a target as straight above or below within the enemy's width to the left, but only within 4 pixels to the right. CullPickup removes a pickup two pages away to the right or below, but three to the left or above.
- FetchMetatile starts its override search at the slot that is written next. When the ring is full that is the oldest entry, so a stale entry for the same cell would win. After 129 or more entries in one room only that slot is tested.
- UpdateDynamicTileSlots gives an entry up when the upload queue is full, so a tile that should swap back then stays changed.
- Entries 2-$0D of the Alnuk's script are skipped.
- The summit rift handler has a branch for entries of exactly 4 ticks; its script has none.

## No reader, writer or selector found (static search plus phase 1 traces; not proof of absence)
- mapRevealed is read; only the RAM clear at boot writes it. The same clear is the only source of gameMode 0, which has a handler.
- explored_region 6 and 7 are not selected by any checkpoint; slide_palette_cycle is all zero.
- Small data pieces: 0:8343, 0:9818, 0:985C, 1:B998, 2:8583, 3:A749, 7:BCB5, C:8FB7, D:BB57, F:E669, the $FF bytes behind five effect streams, and the two extra overgrown hall screens. Labels say "unused", "surplus" or "end"; the comments say what was looked for.
- A:8CEC-8CF1 is code that repeats the instructions after it and has no caller.
- CHR pages without a selector: 18, 19, 2F, 5E, 5F, 62, 63, 6C-6F, 7A, 7B (all $FF), 77 (all 0), 56/57 (copies of 54/55), 70-76 (framed scenes that no screen uses).

- These results hold for the code found by the traversal. No value in it selects CHR pages 70-77 or 56/57.

## How deep the review of bulk data went
- Metatile, property and terrain tables and room screens: format proven by the reader. All 151 screens were looked at as rendered pictures, with the first palette of each tileset. The terrain and property bytes were not checked one by one against the pictures.
- Compressed slide screens: decoded and looked at, not read as bytes.
- CHR: every 1 KiB page was looked at as a tile sheet. Tiles are not described singly.
