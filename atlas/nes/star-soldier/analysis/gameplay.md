# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001 · Star Soldier

Title [capture](pass1/title.png) shows Hudson Soft 1988, Taxan and Nintendo of America. Likely US NES, internal tag V4/11A, precise revision unverified. [English manual](https://www.thegameisafootarcade.com/wp-content/uploads/2017/03/Star-Soldier-Game-Manual.pdf#page=4) indicates regular Starbrain encounters and Big Starbrain every fourth stage through final stage 16. [NES game review](https://www.nintendolife.com/reviews/3ds-eshop/star_soldier_nes) describes directional movement, A or B shooting, directional upgrades and timed bosses. These motivated testing both sprite layouts and stage 16. No built-in shortcut needed.

[Input routes](scenarios.json) confirm Start, scrolling, movement, firing and scoring on stage 1. The game checks $36 against 16 at $836D and $83A5 and uses low two bits at $9813. After Start, changing $36 before $84CD selects a stage with its own map and event pointers. $3C/$3D are power parameters (demo initial values 3 and 5), $37 counts reserve ships. $22=12 hex skips to the boss condition. $6F=01 mimics touching tile A1 at $87D1, resulting in stage +3. $51=00 during the boss loop triggers completion, with the flight state and music wait gates at $8397. Observed both boss variants, warp to stage 4 and the completion screen using patches. No proof of unassisted late progression, credits beyond the congratulations message, or specific scoring exploits. Attract mode, pause and game over are evident from code/text, not separate verified plays.

### US release

The [NES release list](https://www.nesworld.com/nes/files/rarity/nes_games.pdf#page=12) lists Star Soldier under Taxan in January 1989. The [US cartridge listing](https://www.arcade-history.com/game/55588/) explicitly distinguishes that date from the 1988 copyright visible on the title screen.
