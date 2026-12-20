# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 • Ice Hockey, 1988 Nintendo

English title screen, PRG title at $FFE0 and NES geometry agree. Exact revision uncertain.
[Console Classix manual excerpt](https://consoleclassix.com/nes/ice_hockey.html) describes three periods followed on ties by penalty shots then goalie-free overtime, six teams and different skater builds. This suggested score and period branches to test. Local [scenarios](scenarios.json) confirmed the mode selection and fourth period banner under edits. No verification of goalie absence over a full overtime period.

Title Start, right for SWE, A then Start to lineup. A changes build, down from top then A on END. Tried directional movement with A/B through goal. The secret screen directs A+B on both controllers with Start at title or selection. Effect untested. The $06FF mask check at $EE42 and update at $A2E1 suggest tracking wins on speed 5. No natural unlock claim.

## Release and lineup references

[US release listing](https://gamefaqs.gamespot.com/nes/563424-ice-hockey/data) identifies Ice Hockey for NES in 1988. [Nintendo Life review](https://www.nintendolife.com/reviews/nes/ice_hockey) describes the three builds and their speed and strength tradeoff. The local lineup route confirms build selection. The release year refers to the US title and does not pin the input revision.
