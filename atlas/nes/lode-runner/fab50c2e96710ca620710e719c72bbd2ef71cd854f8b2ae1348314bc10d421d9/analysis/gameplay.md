# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 • Lode Runner

The [title frame](pass1/title.ppm.png) identifies Lode Runner, HUDSON SOFT 1984 and Nintendo of America licensing. NES North American presentation is likely. Exact dump revision is unconfirmed. The [NES instructions](https://www.retrogames.cz/manualy/NES/Lode_Runner_-_NES.pdf#page=3) describe the directional pad and left/right drilling with B/A. The [NES gameplay account](https://takeontheneslibrary.com/finished/161-lode-runner/) describes 50 boards and the Select shortcut. These guided tests only. [Routes](scenarios.json) and [decoded stages](pass1/stages.json) supply local checks.

Select cycles the three title modes, Start enters, and releasing held inputs matters. During the stage intro or play, Select leads to a selector where B at 1 wraps to 50 and A increments. Start accepts. Select with A/B changes the delay at $E5 per C4EA and C50B, untested. The initial stage intro and pan consume hundreds of frames before movement works. Move, dig beside the runner, collect gold, avoid guards and exit the top once the remaining gold counter permits it. Normal play reached stages 1 and 50, collected gold and opened a hole. Edited progression reached 26, Game Over and the final tally. No boss or separate credits route surfaced. The stage number wraps after 50 and increments a difficulty lap. External editor save/load was not tested.

### US publication

The [licensed NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=8) and [US cartridge record](https://nescartdb.com/profile/view/300/lode-runner) date the US NES release of Lode Runner to September 1987. The earlier title-screen copyright refers to earlier work. The public description uses the US release year and the temporary holes described in the [manual](https://www.retrogames.cz/manualy/NES/Lode_Runner_-_NES.pdf).

## Round 1 redirect

[Stage 1 ladder and demo checks](redirect/r1-ladder/handoff.md) confirmed a natural ascent without an active runner marker and an artificial demo reaching the last scripted input. Eighteen remaining Up actions exactly match the distance to the centered exit. The final return is inferred.
