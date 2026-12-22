# Gameplay research

### Initial state before round 1

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## R1 Kung-Fu Heroes

Local English NES title and US licensing, revision uncertain. https://gamefaqs.gamespot.com/nes/587398-kung-fu-heroes/faqs/50345 covers US and Japanese versions and suggests A+Start to continue, consistent with A838 vicinity ($04C8 check before clearing continue block). https://gamefaqs.gamespot.com/nes/587398-kung-fu-heroes/faqs/25179 describes fighting to open doors, bonus stairs and warps. These are hypotheses. Confirmed here by title, gameplay and code are one/two player menu, Start entry, directional movement with action buttons, stage label from $28 divided into groups of four (A9E7), eight groups before ABA2 completion check. See scenarios.json for stage and ending shortcuts. Normal door, warp, bonus, continuation and second player routes untested.

### US edition and release
The [NES-CE-USA manual](https://www.digitpress.com/library/manuals/nes/Kung-Fu%20Heroes.pdf) confirms the hyphenated title, rock items and bonus stairways revealed by keys. Test for a temporary staircase on key pickup and five E balls granting a life in the bonus stage. These are manual claims pending runtime confirmation. The manual carries a 1988 copyright. Both the [US cartridge record](https://nescartdb.com/profile/view/923/kung-fu-heroes) and [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=7) date US release to 1989.

### Redirect R1
[Artificial side-room entries](redirect/r1/findings.md) confirm timed bonus, score return and WARP. Movement selected exit $86 (+3 stages). Manual key trigger and extra-life conditions remain untested. Mode 18 timeout leads to RestartField statically. No distinct credits sequence identified.
