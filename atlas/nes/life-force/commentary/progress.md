# Commentary progress

Round 3 finished: baseline pass-003, editorial audit renewed. See editorial-audit.md.

| Range | State |
|---|---|
| iNES header | done |
| Banks 0-6, $8000-$BFFF each | done |
| Bank 7, $C000-$FFFF | done |

Remaining ranges: none. 131086 bytes are classified by evidence and 2 by a user-authorized fallback (5:8220, 7:EF6D). The fallback is not proof; the meaning of both bytes is unknown.

## Round 3
- Baseline prepared afresh from maps/pass-003.json. The round 2 commentary is kept whole in analysis/round-2/commentary.
- The two fallback bytes are now called `UnreferencedByteBank5` and `UnreferencedByteFixedBank`; the old names suggested code.
- 299 routines read again, mostly on timing and ObjDrop. 21 places changed; see editorial-audit.md.
- review.json: 1283 of 1283 entries and 1412 units reviewed. 1390 units are the same as in round 2 and keep their credit; 22 changed and were read again.
- Toolkit verify and audit pass, byte_identical true. The archive recipe reproduces the source exactly (tried without archiving).

## Final editorial audit of round 2
- Whole source read against the code; about 107 findings, about 150 note entries changed. 414 units differ from round 1 and were read again.
- Renamed among others: WalkerTowardsWall/WalkerAwayFromWall (swapped), DrawBlockLowerRows, SkipTopRow, NegateMissileY, QueueTwoMessages, SND_STAGE5_LATE_MUSIC, SPR_DRAGON_NECK.

## Round 2, before that audit
- Baseline prepared afresh from maps/pass-002.json. Round 1 commentary is kept whole in analysis/round-1/commentary.
- review.json: 1283 of 1283 scaffold entries reviewed, 1410 units. 1080 units are the same as in round 1 (bytes, name, comment and rendered source) and keep their credit; 330 changed and were read again.
- Redirect corrections applied. Constants for sprites, shot, missile and option states, items, queue commands, palettes, colour sets, graphics streams and screens; about 200 short mechanism comments in some 110 routines.
- Mistakes of round 1 corrected: see analysis/handoffs/round-2-commentary.md.
- Bare numbers that remain are mostly coordinates, delays, hit points and bit tests on ObjDrop whose meaning differs per object type and is given in the comment of the routine.

## How the source is made
- `notes/bankN.txt` holds every hand-written name and comment, `notes/ram.txt`, `notes/const.txt` and `notes/operands.txt` the symbols; format in `notes/README.txt`.
- `python3 commentary/tools/render.py build` writes `source/*.asm, *.inc` and compares the linked image with input/game.nes. It refuses to overwrite source edited by hand; move such edits into the notes first.
- `render.py gaps [BANK]` lists unnamed targets, uncommented routines, unlabelled data and unnamed RAM. Two entries it still prints ($06FB, $06FF) are written as VramQueue-5 and VramQueue-1.
- `python3 commentary/tools/fill_review.py` copies the notes into review.json after a build. Changed units fall back to pending until they have been read and accepted with `--accept`.
- source/ is complete ca65 source and does not need the notes to assemble.

## Checks in round 2
- Toolkit verify: byte_identical true (verification.json). Reading copy refreshed (reading-after.asm).
- Map and state hashes agree with maps/pass-002.json, maps/current.json, analysis/state.json and manifest.json.
- editorial_audit reviewed; toolkit audit ok (audit.json): 1283 regions, 1412 units. The two unknown bytes are not tested by that command and stay unknown.

## After the round 2 audit
- CartridgeId (7:FFD8) is written as byte values, not strings, because the archive recipe cannot store new string literals. Same bytes. The unit was read again, and verify and audit were rerun. Pre-edit copies: analysis/archive-repair-backups.
