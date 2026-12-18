# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 | Godzilla 2 — War of the Monsters

The US license notice, 1991 Toho copyright and title art identify the English NES release. Revision unknown. A [manual transcription](https://manuals.plus/toho/godzilla-2-war-of-the-monsters-manual) describes two pages of six scenarios, a movable cursor and alternating sides. The [walkthrough](https://gamefaqs.gamespot.com/nes/587310-godzilla-2-war-of-the-monsters/faqs/81289) is a secondary lead for later encounters. These sources informed experiments only.

The ROM accepts Start at the title and **A** at scenario selection. $F668 checks code 8, which $FBF1 returns for A. At least two consecutive samples are required by $FBAF. Directions move the scenario cursor. $07C5 is its zero-based row and $079C is the page. $F6B5 and $F706 form 1 + row + 6 × page in $06D8. A dismisses the briefing. Normal inputs reached deployment in Resurrection of Godzilla, the Turn 1 menu, unit list, End Turn and enemy movement. With page/row patched, the last mission showed The Conclusive Battle, different terrain and different enemy deployment. The terminal handler showed both YOU WON and YOU LOST with forced result state, returning to selection after A. No independent credits path established. See [routes and linked frames](scenarios.json). No assertion of natural completion.

## Release identification

The title art in [the intro](../traces/intro11.png) and the English scenario screens match Godzilla 2: War of the Monsters. [GameFAQs US release listing](https://gamefaqs.gamespot.com/nes/587310-godzilla-2-war-of-the-monsters/data) and [MobyGames](https://www.mobygames.com/game/10210/godzilla-2-war-of-the-monsters/) support the 1992 US NES release and turn-based strategy description. The 1991 notice is a copyright date. The [encounter experiment](redirect/r1-bridge/review.md) confirms the action menu and battle reels in this image.
