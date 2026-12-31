# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 • Street Cop (NES, likely US, revision unknown)

Local English Bandai title includes Power Pad branding. The [manual, pp. 4–5](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Street-Cop-Game-Manual.pdf) describes side B mat controls, alternating steps, two-button items and Select/Start on the continue menu. [Take On The NES Library's playthrough notes](https://takeontheneslibrary.com/finished/115-street-cop/) describe wanted posters, six stages, clearing cohorts, items, shop searches, the subway and a key before the final hideout. Use these as hypotheses. No password or version-specific shortcut assumed.

Locally Start after the title animation entered Snatcher Joe. Select toggles the post-loss choice at $E49A and Start accepts it. Ordinary A/B input reaches the item handler checks. Controller 2 serial lines 3/4 are separately read at $F30F. The debugger has standard controllers, so movement via actual mat was unavailable. See [scenarios](scenarios.json) for input-latch test, later-stage selection before Start, actor parade and loss route. The last stage's poster and street and the crossed-out Don poster were confirmed, without claiming natural pursuit, key collection, subway or combat success.

## US edition metadata

[MobyGames releases](https://www.mobygames.com/game/16925/street-cop/releases/) and [VGCollect's US listing](https://www.vgcollect.com/item/5592) place Street Cop on the US NES in 1989. [MobyGames](https://www.mobygames.com/game/16925/street-cop/) identifies the action genre and describes how stepping speed on the Power Pad controls the chase. These are edition and gameplay references for the public description. The individual dump revision remains unspecified.
