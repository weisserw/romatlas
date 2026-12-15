# Gameplay research

### Initial state before round 1

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Mendel Palace

USA title and Hudson Soft licensing confirmed on the [title screen](pass1/p0.png). Exact revision unconfirmed. The [NES manual](https://manuals.plus/m/208110d230207443fd95d3eee500dc63bf08aa59c5790085e3eb8d858d744f88.pdf) and [gameplay account](https://takeontheneslibrary.com/finished/56-mendel-palace/) suggest house selection by direction, flipping panels to push enemies into walls, special bonus panels, cooperative life sharing, Continue and an alternate Extra campaign. The reported Start+Select power-on shortcut remains untested. These are experiment ideas, not classification evidence.

[Scenarios](scenarios.json) confirm the player menu, Start to house map, directions and A into a room, movement/flip inputs with enemy updates, and artificially induced later boards, castle and Game Over. The game reads controllers twice at 4:A192, records held buttons at 88/89 and new presses at 8A/8B. 4:AA83 derives room index from house and packed progress nibbles, 10:BD43 adds 102 to select Extra. Force mode 2 in RAM 011F while the main loop waits, set room 0107/0108 little endian and within-house 0102. Start from nat3.sav to preserve initialized player state. Incorrect progress flags can lead to empty rooms or immediate loss. Ending, full boss victory, bonus panels and co-op not established.

### US release identification

The headerless PRG and CHR checksum (CRC32 12078AFD) matches [NES Directory](https://nesdir.github.io/) entry NES-6H-USA. [GameFAQs release data](https://gamefaqs.gamespot.com/nes/587446-mendel-palace/data) dates the US Hudson Soft release to October 1990. [Nintendo Life](https://www.nintendolife.com/games/nes/mendel_palace) also describes the panel-flipping action and 1990 NES release. The README uses the US year.

### Pass 002 • credits update

[Redirect 1](redirect/r1/handoff.md) reached the first staff page and THE END through artificial initialization of actor $22, slot 3, with the $03D1 gate and final page index 23. See the [scenario ledger](scenarios.json). Natural victory and the transition from the boss remain unconfirmed.

### Redirect 2 · house 6

From nat0, wait 69 frames and use two down presses 24 neutral frames apart to select house 6. [Room 61](redirect/r2/natural.log) reached with no patches, see [route](redirect/r2/natural.py). Initial palette RAM briefly reflects PRG 4 instruction bytes before actor colors replace it.
