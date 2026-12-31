# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 • Zoda's Revenge – StarTropics II

Title and 1994 Nintendo credit captured in menu.png. English NES, likely US, exact revision unconfirmed. The English manual at https://www.nesfiles.com/NES/Zodas_Revenge_Star_Tropics_2/Zodas_Revenge_Star_Tropics_2.pdf (pp. 10–11) suggests Start, Select to register, A to choose a letter and Select to End, Start to save. Travel versus battle and chapter review controls are also described at https://startropics.com/media/scans/manuals/zodas_revenge_box_and_manual.pdf#page=9 . Select Review Mode then Up/Down and Start to revisit completed chapters. No reliable external RAM shortcut found.

See scenarios.json for tested buttons. In this configuration the file screen shows #F even after registration. Review Mode Up increments FF to 00 then 01,02, enabling chapter 2 travel without an edit. This is controller-only evidence under the configured emulator, not a guarantee on hardware. A advances dialogue. Bank 30 at 9893–98B5 changes the active selector at $0342 bounded by $0341. Writing 09 before Start successfully opens chapter 9. Scene records selected through bank 0 lead to a terminal sequence with the beach and return to title. Battle RAM is unreliable in this configuration, see toolkit-issues.md.

## Redirect 1

Artificial tests in [scenarios](scenarios.json) under redirect/r1 demonstrate a battle workaround on both chapter 2 and chapter 9. [Recipe](redirect/r1/README.md) explains E065 and room adjustment. Room 36 has five enemies. E5 has a large moving enemy and rocks, boss identity unconfirmed. Left and B then A/left and further attacks changed positions and slot state. Scene 18 gives Hirocon's rescue dialogue, A presses advance it. Chapter 9 scene 20 reached the shore and title in pass 001. No independent staff roll observed.

## Pass 002

The [pause2](scenarios.json) Start and directional input test from redirect/r1/attack ended in ongoing E5 combat with rocks visible. No pause menu or defeat confirmed by the terminal frame.

## Redirect 2

[Artificial E5 defeat](redirect/r2/README.md#progression-review-and-stopping-decision) clears the type 5 slot. Boss identity unconfirmed. From upper, $00=$85, $0192=0 and $20=1 led to an illustrated [staff roll](redirect/r2/book.png). Shortening the remaining script loop and waits then reached [THE END](redirect/r2/hold.png) and the terminal frame loop. This supersedes the earlier unresolved staff-roll note. See [routes](scenarios.json).

## Public title and release

The English [Nintendo listing](https://www.nintendo.com/en-gb/News/2009/New-releases-in-the-Wii-Shop-Channel-and-Nintendo-DSi-Shop-251485.html) supplies the punctuation of Zoda's Revenge: StarTropics II. The [Nintendo Life NES review](https://www.nintendolife.com/reviews/nes/zodas_revenge_startropics_ii) and [game listing](https://www.nintendolife.com/games/nes/zodas_revenge_startropics_ii) support the 1994 US NES release and time-travel search for Tetrads. This describes the published game. The observed title and English text are consistent with it, with exact dump revision unresolved.
