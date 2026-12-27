# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • River City Ransom

The worker identified English signs, Cyndi and the Alex/Ryan selection in the local game. This matches the US NES localization. Exact revision unconfirmed. The [release listing](https://gamefaqs.gamespot.com/nes/563453-river-city-ransom/data) and [Nintendo Life review](https://www.nintendolife.com/reviews/nes/river_city_ransom) support the 1990 US release and the beat 'em up economy. Fights yield money for moves sold in malls.

### Route hypotheses from US NES references

Check [scenarios.json](scenarios.json) for actual inputs, artificial edits and local observations. These guide routes alone establish no execution.

- [US manual](https://www.world-of-nintendo.com/manuals/nes/river_city_ransom.shtml) and [controls](https://strategywiki.org/wiki/River_City_Ransom/Controls_and_Moves) suggest trying solo and paired play, adjusting speed/difficulty, double tapping horizontally to sprint, A for punch, B for kick, both to jump and either near a weapon to pick it up. Try Select to switch the status display and Start for inventory/password.
- [Walkthrough](https://shrines.rpgclassics.com/nes/rcr/walkthrough.shtml) and [FAQ](https://gamefaqs.gamespot.com/nes/563453-river-city-ransom/faqs/3081) suggest going right then up to Grotto Mall for shops. Check Rocko then backtrack to Sherman Park. Try factory traversal and compare school access with boss flags before and after Ivan. Visit Otis in the gym and Tex upstairs. Check the outer white doors for a scene, fight Randy and Andy on the third floor, then take their door to the roof and beat Slick to test the ending.
- [Password list](https://retromaggedon.com/index.php/river-city-ransom-nes-passwords/) gives three test states. Pause in play, select Password, use the left field for player one, then confirm with Start. Compare resulting location, inventory and gates. Do not assume a direct teleport.

| Intended progress | Case-sensitive groups |
|---|---|
| School approach | mubsoiWsugi SL8qcQgFQ3S eTWXnedgbYM |
| Ivan cleared | t1izvpdOZnZ JxNkJp7Cpub XMPQgXErSMF |
| Slick remaining | XfMdZTHwiR3 jaj6jfRUDEt tilm2tWRo8b |

## Local pass 001

Title in [t2](pass1/t2.png) confirms English River City Ransom, ©1989 Technos Japan, licensed for America. Revision uncertain. [Scenario recipes](scenarios.json) use held arrays. Repeated Start edges enter default Alex, normal message speed and novice mode. Right scrolls Cross Town, Start opens the sliding pause menu, and Down, Right, A brought up password entry. No external password tested. Debugger entry at Grotto Mall and X alignment followed by Up reached Rise and Shine Cafe. Confirming coffee with A produced $19.05 from $20 and WILL POWER 2 Up. Benny and Simon dialogue and post-Simon narration are artificial routes, with the latter triggered directly by the end flag. See [investigation](investigation.md).

## Local pass 002

Reused the [last credits page](redirect/r1-width/final.png) and [trace](redirect/r1-width/credits.log) from redirect. The artificial [page edits](scenarios.json) from end2 reached THE END and the $B999 hold in [12,13,14,15]. Intermediate pages were skipped and a natural Simon victory remains unconfirmed.
