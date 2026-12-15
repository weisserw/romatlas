# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Magic Johnson's Fast Break

US English NES identification from [title](../traces/r1/0.ppm), English menu, Tradewest 1989 and Nintendo of America license text in PRG. Exact revision unconfirmed. [Manual transcription](https://www.world-of-nintendo.com/manuals/nes/magic_johnsons_fast_break.shtml) describes Select for player count and difficulty, Start for start/pause, direction for movement, A for shot/steal/jump and B for pass/swap. Either face button advances quarter breaks. Four regulation quarters lead to a salary calculation. No passwords needed. One, two and four player options and Rookie through Professional locally visible. Hardware coverage limited to ordinary ports.

[Recipes](scenarios.json) confirmed Start through menus, face buttons through intermissions, moving court, pause and resume, 3-minute regulation and 2-minute fifth quarter. Offensive/defensive effects of individual face presses were not isolated. The $8747 routine folds $0506..$050B decimal digits into $0600..$0603. Patching the latter alone lost the score when the quarter ended. Changing the source units digit instead enabled both championship and loss. Postgame salary, initials and title return captured. No distinct campaign, boss or separately selectable levels evident. Credit text exists in the title resources and repeated ROM patterns, which alone do not prove a separate credit roll.

### US release and description sources

The [NES-JF-USA cartridge record](https://nescartdb.com/profile/view/499/magic-johnsons-fast-break) and [Nintendo release list, page 50](https://www.digitpress.com/lists/nintendo_oldgames.pdf#page=50) date the US NES release to March 1990. The 1989 title copyright is distinct from the release year. [NESguide](https://nesguide.com/games/magic-johnsons-fast-break/) describes two-on-two play. The US manual's salary section says that defeating a higher difficulty computer team pays a larger bonus. The local experiments confirm the salary screen, without comparing bonus amounts between skill levels.

## Redirect 1 • attract sequence

The prior absence of a separate campaign does not preclude credits. [Leave the player count menu idle](redirect/r1-contracts/attract.py) after skipping the opening with Start. No RAM edits. The [biography](redirect/r1-contracts/1600.ppm), [earnings](redirect/r1-contracts/2001.ppm), [credits](redirect/r1-contracts/2402.ppm) and [automatic match](redirect/r1-contracts/2803.ppm) appeared in that order. The [credit routine](../commentary/source/game.asm#L14715) uses its own script at CPU $D4A8 and shared title art. This does not establish display of the separate repeated credit motifs. See [scenarios](scenarios.json) for input and [log](redirect/r1-contracts/attract.log) for sample limits.
