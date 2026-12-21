# Gameplay research

At initialization — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

Title identifies The Karate Kid, LJN 1987, likely US NES. Revision unverified. [Controller and mode overview](https://www.digitpress.com/library/manuals/nes/Karate%20Kid.pdf#page=3) and [bonus stage instructions](https://www.digitpress.com/library/manuals/nes/Karate%20Kid.pdf#page=6) suggest four regular stages, three bonuses and versus play, with a timed ice challenge. [Walkthrough index](https://www.youtube.com/watch?v=Cg_pDU3JdUQ) suggests a distinct ending. These informed tests only.

[Scenarios](scenarios.json) confirm Start, wait for menu, Start again for tournament. Right plus face buttons and Up exercise combat. Mode defaults $EC48, stage $81, lives $35, player life $85. Stages 2/3/4 use scrolling combat. Inject $37 = 5/6/7 during regular gameplay to enter fly, ice and hammer challenges with working setup. Direct stage selection without this flag instead shows results. Boss flag $0B bit 5, active $90 bit 7 and enemy defeat $8B=FF on stage 4 can expose the ending. These are artificial shortcuts. No password tested or natural full playthrough claimed.

## US release

[GameFAQs release data](https://gamefaqs.gamespot.com/nes/587378-the-karate-kid/data) and [MobyGames](https://www.mobygames.com/game/14111/the-karate-kid/) agree on the English title, genre and 1987 NES release. The month varies across listings. The fly-catching challenge matches the local bonus scenario.
