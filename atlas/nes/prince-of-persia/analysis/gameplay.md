# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1

Local title and licensing frame [intro](pass1/intro.png) identify English NES Prince of Persia, Virgin 1992. Exact region and revision uncertain. [GameFAQs codes](https://gamefaqs.gamespot.com/nes/587527-prince-of-persia/cheats) suggests numeric passwords, a late Jaffar battle and final rooms. Mixed platform entries make exact codes uncertain. Used local stage arrays and advancement instead, no code from the guide tested. Start opens a choice after the title animation, right begins play, left moves, Start pauses during play. Left+A and Up+B combinations tested without isolating action button semantics. Advance increments $70 modulo 14 when $0735 is zero. Artificial stage and ending routes, unconfirmed boss and time-loss paths in [scenarios](scenarios.json). Victory screen directly confirmed after patches, natural late-game selection unresolved.

## Final cross-check

[Nintendo Life](https://www.nintendolife.com/games/nes/prince_of_persia) and [GameFAQs US listing](https://gamefaqs.gamespot.com/nes/587527-prince-of-persia/data) confirm Prince of Persia for the US NES in 1992. This identifies the published edition without assigning an exact cartridge revision. The [NES manual, pages 7 and 9](https://www.retrogames.cz/manualy/NES/Prince_of_Persia_-_NES.pdf#page=7) describes running with a direction and jumping with A, then catching a reachable edge with A or B. These are manual instructions. The [redirect tests](redirect/r1/results.md) confirmed password editing with ordinary input and a sword encounter and time loss with state edits. The Level 13 opponent is consistent with Jaffar, but no independent identity or natural defeat was established.
