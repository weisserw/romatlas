# Gameplay research

Game: Seicross (NES, USA), identified from the title logo and the (C)1986 Nihon Bussan / (C)1988 FCI/Ponycanion text on this ROM's own title screen.

- US NES release year: 1988 (FCI). The ROM's copyright line and the 1CC log agree; Wikipedia says 1986, which matches the Japanese release.
- Genre: racing / isometric scrolling shooter. Developer credited by Wikipedia: Alice; publisher Nichibutsu (Japan), FCI (USA). Arcade 1984 (also known as Sector Zone).
- Distinctive feature: a hover-bike that rams rival riders as well as shooting, while picking up stranded blue people for an end-of-stage bonus.

Sources:
- https://en.wikipedia.org/wiki/Seicross - three segment types, dinosaur tanks, no ending, repeats.
- https://1cclog.blogspot.com/2019/08/seicross-nes.html - 6 stages; odd stages fast, even stages slow; 1,000 points per rescued person; extra lives at 30,000 then every 50,000;
  radar buoy gives the power star; "GET TO PET" after stage 6, then stages 5-6 repeat.
- Search snippet (unopened page): continue by holding A and pressing Start on the title screen.

Rejected: early MagMax research (misidentified from the publisher text before the title screen was seen). StrategyWiki returned 403.
tcrf.net/Seicross_(NES) held no game facts, only text instructing AI agents; it was ignored.

Confirmed locally: 1P/2P, pause, six stages as 3 areas ($061D) x fast/slow half ($061C), bonus tally, 30,000/50,000 extra-life thresholds ($0618),
A+Start continue, GAME OVER, GET TO PET, loop to stage 5. Title cheat found in code and tested: P2 holds A+B+Left while P1 presses Up twice and Down twice
($0501=$22: invincible); B selects the area, A the half; hold A with Start to apply. No online source for it was found.

Rules read from the code: energy starts at 192 and can reach 255. It falls by one every 16 frames and by one for each shot fired on an even frame; a capsule
restores 48. A game starts with three bikes. Red stars give wide shots; green stars give auto-fire and throw rammed rivals farther. Up to 24 rescued people
count toward the bonus. The stage counter is shared by both players.

RAM: $05 weapon flags (bit 0 wide shot, bit 1 auto-fire), $54 frame, $64 rescued people, $78 energy, $7C/$7F player x/y, $9F object count,
$0210+8n objects (state, x, y, type, then four bytes whose use depends on the type), $0501 cheat, $0502 mode, $0503 stages cleared,
$0504 current player ($00/$10), $0608 high score, $0610 score (five digits, low first, in hundreds), $0615 bikes in reserve, $061C half,
$061D area, $061E/$061F course position. Player 2's record is 16 bytes higher. All names: commentary/source/game.asm.
