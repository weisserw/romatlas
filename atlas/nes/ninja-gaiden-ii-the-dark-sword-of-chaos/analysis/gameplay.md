# Gameplay research

Ninja Gaiden II: The Dark Sword of Chaos. See the US release evidence and tested routes below.

Initial status — No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Ninja Gaiden II, The Dark Sword of Chaos

US NES May 1990 per [GameFAQs](https://gamefaqs.gamespot.com/nes/587489-ninja-gaiden-ii-the-dark-sword-of-chaos/data). Title confirmed in ../traces/pad.png. Payload CRC32 B780521C matches [GameHacking US entry](https://gamehacking.org/game/30422), no separate revision established. Game Genie menu edits were not used. Boss HP $060F there is untested.

[Speed Demos Archive mechanics](https://kb.speeddemosarchive.com/Ninja_Gaiden_II%3A_The_Dark_Sword_of_Chaos/Game_Mechanics) and [Nintendo Life](https://www.nintendolife.com/reviews/nes/ninja_gaiden_ii_the_dark_sword_of_chaos) informed the rightward movement, A jump, B slash, Up+B ninjutsu, wall climb and shadow double hypotheses. Start skips opening, starts play from title and advances prologue. Street combat, ninjutsu depletion and wall grab seen, doubles not confirmed. See [exact routes](scenarios.json). Early no-input waits include ignored attempts documented in toolkit-issues.md.

[RetroRGB conversion notes](https://retrorgb.com/ninja-gaiden-trilogy-nes-to-snes-conversion.html) identify $7E and $28–2C for 7-2. US code $D0E7 confirms comparisons. Stage transition $CED2 indexes stage fields via $7E. Restore new.sav then edit RAM $7E before Start. $08 reached 2-3, $19 reached 5-1, $28 reached 7-2, $2D showed 7-3 transition and $2F reached 7-5 boss. Artificial $C74E with $2F uses clear-stage lookup $C925 and paired scene ID $0F at $C933+13, loading bank 5 scene interpreter. Resulting figure and continuing cinematic in ending.png and epilogue.png, no credits confirmed. No level completion inferred. Use snapshots for follow-up.

## Redirect r1a

[Additional artificial routes](scenarios.json) confirmed 3-2, 4-1 and 6-1 from $7E values $0D/$12/$20. Credits opening [captured](redirect/r1a/credit2.png) via scene 15 script and text pointer substitution. Script and caption advance, visual prerequisites may be missing. A slower delay-only test reached the sailing scene and stopped before credits. No ordinary completion claim.

## Round 3 metadata check

The [Nintendo Life NES listing](https://www.nintendolife.com/games/nes/ninja_gaiden_ii_the_dark_sword_of_chaos) confirms the English title, 1990 US release and shadow clones that repeat Ryu’s actions. The clone description in the public game summary comes from published gameplay information. The recorded routes do not establish that ability independently.
