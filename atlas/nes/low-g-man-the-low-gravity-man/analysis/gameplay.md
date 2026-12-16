# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Low G Man · round 1
The $1FFF7 PRG trailer and titleA frame agree on Low G Man, Taxan, NES. NTSC setup. Password matches suggest US version, revision unverified. [RetroMaggedon](https://retromaggedon.com/index.php/low-g-man-the-low-gravity-man-nes-passwords/) describes Start, Select, Start for passwords, directional letter rotation, A to accept, B to erase, Start to submit. [GameFAQs](https://gamefaqs.gamespot.com/nes/587423-low-g-man-the-low-gravity-man/cheats) search preview cautions that European passwords differ. Full walkthrough could not be fetched.

Confirmed title Start and Select navigation, pause/resume, horizontal motion, jump and combat inputs (Right, A, B, Down+B) in [scenarios](scenarios.json). Password wheel shown, character insertion through RAM bypassed manual typing. Confirmed MICH, ELLE, ISAC for chapters 2–4, AMAN train, SONG sound test and YES plus heart ($7D) ending. The local 36-key table also gives ISHI for scene 14 (chapter 5-2 Final Encounter). It reached a flying opponent and combat, without a confirmed defeat. BILL for 5-1, NAKA transport, TERU and MARU loops are plausible additional routes, untested. See r1/pw.py, late.py and boss.py for replay. Password entry via debug write marks subsequent observations artificial. Full credits, loop changes and alternate ending routes unverified.

## Cartridge identification and README evidence

The separate CRC32 values for PRG ($41243492) and CHR ($0C1BFD4E), and their concatenation without the header ($93991433), all match [NesCartDB's NES-L7-USA cartridge](https://nescartdb.com/profile/view/498/low-g-man-the-low-gravity-man). This resolves the earlier regional uncertainty. The catalog identifies Low G Man: The Low Gravity Man as a licensed US release in September 1990, consistent with [MobyGames](https://www.mobygames.com/game/8056/low-g-man-the-low-gravity-man/releases/nes/). The [manual, controller functions](https://www.digitpress.com/library/manuals/nes/Low%20G%20Man.pdf#page=4) describes jumping about 1.75 screens with three AGM capsules. This is a published mechanic, not a height measurement from the traces.

## Redirect 1 progression

NAKA confirmed in the US image as scene 18, with movement and jump on the transport. YES-heart with RAM $73 changed to $0E during the opening wait advanced through the normal panel loader to FINISHED THE GAME. [Evidence and replay limits](redirect/r1-terminals/handoff.md). Both used artificial state. Full credit roll and subsequent loop unverified.
