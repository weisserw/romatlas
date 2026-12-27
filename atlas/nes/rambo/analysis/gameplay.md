# Gameplay research

At initialization — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Rambo

English title and 1988 Acclaim copyright [screen](d1/title.png) indicate the US NES release. Revision uncertain. [StrategyWiki walkthrough](https://strategywiki.org/wiki/Rambo_%28NES%29/Walkthrough) describes sequential story gates, checkpoint NPCs and password resume. [GameFAQs NES codes](https://gamefaqs.gamespot.com/nes/587556-rambo/cheats) lists a final battle code and an ending code. These were useful route hypotheses, tested below. No outside source determined byte classification.

Title accepts Select, then Start for Continue. A enters a character or confirms END. In this ROM a scene interpreter on UxROM page 5 controls the profile, mission keyboard, dialogue, and ending. The opening profile scrolls before A can continue. Scene input waits for release before a new press. The keyboard uses rows $04 and columns $03. The [cursor shortcut](d1/password.py) moves these only and uses the game's own input processing. Published final battle code reached [helicopter fire](d1/boss.png), movement and jump under bombardment. The ending code led to [rescue dialogue](d1/end.png) and after A to the base with helicopter. The separate $0100=$B1, $0117=1 transition there showed [closing dialogue](d1/ending.png) and [THE END](d1/end2.png). A separate room $40 loading test reached [water and enemies](d1/stage5.png). See [scenarios](scenarios.json) for exact routes and evidence. Ordinary traversal from the start through all events, alternative Co outcome and hidden tricks remain unverified.

Natural continuation confirmed. The profile finished scrolling, A advanced to the [prison briefing](d1/R0.png), repeated releases and A accepted the mission. A helicopter [landed](d1/land.png) and movement to the right reached [the base](d1/dash2.png). Continue and Start routes are distinct.

## Release and manual cross-check

[GameFAQs release data](https://gamefaqs.gamespot.com/nes/587556-rambo/data) identifies Rambo (NES-RV-USA) as a 1988 US release by Acclaim. The [Video Game Music Preservation Foundation](https://www.vgmpf.com/Wiki/index.php/Rambo_%28NES%29) describes the side-view action-adventure. The [US manual](https://www.gamingalexandria.com/highquality/NES/Rambo/Rambo%20Manual%20-%20Original.pdf#page=8) explains the combat experience threshold and gives throwing knives as an example of improved strength. This describes the published mechanic. No controlled knife-damage comparison was performed for this metadata check.
