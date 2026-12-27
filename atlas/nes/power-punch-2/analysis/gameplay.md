# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Power Punch II

Local ASG title and copyright confirm Power Punch II, English NES build, likely US. Revision unresolved. The title string in the PRG tail retains alternate Tyson branding. The [NES manual, workout](https://www.digitpress.com/library/manuals/nes/Power%20Punch%20II.pdf#page=6) recommends directional A/B punches and Select for leaving the workout. The [password instructions](https://www.digitpress.com/library/manuals/nes/Power%20Punch%20II.pdf#page=12) suggest Continue Old and league passwords. These were hypotheses only. Title Start, A on New Game, Start through transitions and Down then A on the training ship to skip were confirmed locally. Short Select attempts during practice showed no immediate exit. The second title option is Continue Old. No password strings were necessary.

See [scenario checklist](scenarios.json). One-based $02D1 thresholds 4,8,13,14 govern successive leagues and championship. $043E gates workout. In the match, $02D0 holds matchup identity and $02D1 temporarily becomes 14 to load the entrance actor before the actual opponent. $F831 and $F84D are parallel opponent pointers and banks. This differs from entering progression 14 before league selection, which invokes the belt ending. Sampled inputs and actual banks are in scenarios. No claim of ordinary victory or exhaustion of individual opponents.

Redirect r1 followed the [championship and loss paths](redirect/r1/milestones.md) from the League checkpoint. Closing art leads into a final record then scrolling credits. Start after delay returns to title. Setting two prior round falls and zero player health before fighting produced TKO. Both routes artificial.

## Release identification

The local title and publisher agree with the US NES listing in [MobyGames releases](https://www.mobygames.com/game/27982/power-punch-ii/releases/), dated June 1992. The [game overview](https://www.mobygames.com/game/27982/power-punch-ii/) describes the alien opponents and gym upgrades. The release year refers to the published game. Local workout visits do not independently verify every upgrade formula.
