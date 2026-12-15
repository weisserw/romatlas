# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Mappy-Land, NES Taxan release

[US manual, controls](https://www.gamingalexandria.com/highquality/NES/Mappy-Land/Mappy-Land%20-%20Manual.pdf#page=5) describes D-pad menu selection and odd-numbered entry stages. [Regional comparison](https://mappy.fandom.com/wiki/Mappy-Land) identifies Continue and Stage Select as North American additions. These were gameplay hypotheses. The title, licensing text, menu and Stage Select match locally. Revision unresolved. Start at the title, Up from New Game and Start again opens selection. Down changed the stage to 7. $063C is the selection field and $063D/E are zero-based stage/story. $A3DD copies these to $55/$56. Four story variants, eight stages each, also reflected by the 5-bit $A4B6 index. This permits entry to stage 8 without playing through 7.

[Routes](scenarios.json) include movement, A/B input, train and trampoline area, balloon/church, ship, town, castle, forced stage-clear birthday exchange, Game Over and a separate attract cast sequence. Input sampling is not proof of collecting every gift, triggering each trap or finishing normally. The cast loop is called after demos at $A087. The story scene follows the $4D bit 6 clear path. No distinct boss confirmed.

### Release metadata

[GameFAQs US record](https://gamefaqs.gamespot.com/nes/587437-mappy-land/data) and [MobyGames NES releases](https://www.mobygames.com/game/33384/mappy-land/releases/nes/) agree on the 1989 US release of Mappy-Land. [Nintendo's description](https://www.nintendo.com/us/whatsnew/new-update-find-out-which-super-nes-and-nes-games-were-added-for-nintendo-switch-online-members/) describes traps and collecting six matching presents. This describes the platform game's rules independently of the patched progression experiments.

### R1 redirect

Using the previously established selection fields, visited story four stages 2–4. [Checklist](scenarios.json) links HUD captures and observed instruction contexts for the western town, village and jungle. All eight layouts have representative visits across the stories. StageClear advances from the successful castle exchange into NextStage. No separate boss or further credits milestone identified. These three visits use RAM edits.
