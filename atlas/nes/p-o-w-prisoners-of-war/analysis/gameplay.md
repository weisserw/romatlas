# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## D1 • P.O.W. Prisoners of War

Title at frame 419 shows SNK Corp of America 1989, Nintendo of America. Likely US NES, exact revision unverified. [StrategyWiki](https://strategywiki.org/wiki/P.O.W.%3A_Prisoners_of_War) mixes arcade and NES. Its NES notes suggest A+B jump kick and grenades during the helicopter and tank encounters. Treat these as input and encounter hypotheses. Local Start enters Game Start, Select mask $20 toggles Continue via $0604, Start mask $10 commits. Right plus A then B and A+B produced movement, combat and score change. No claim to have isolated each move or collected weapons.

See scenarios.json. $39 selects the scene when $28 is zero. $47 indexes stage settings. Loading $39=1 reinitializes them. Forest, sunset city, fenced road and an opponent near the helicopter were seen. $079F controls encounter dispatch, whose six slots need matching scene state. The first forced encounter showed a helicopter with graphics corruption. Setting $39=4 and clearing $28 and $0780 starts the ending. Credits data present, helicopter and mission complete observed. No natural victory claim.

## US cartridge identification

Local CRC32 values for PRG A7B0BC87, CHR EB19CF1F and combined payload 75255F88 match [NesCartDB's licensed NES-EW-USA entry](https://nescartdb.com/profile/view/412/pow-prisoners-of-war). It lists P.O.W.: Prisoners of War for September 1989. [VGCollect](https://www.vgcollect.com/item/5552) corroborates the US year and genre. [NostalgiaBit](https://www.nostalgiabit.com/nintendo-entertainment-system/p-o-w-prisoners-of-war) describes taking guards' weapons. This last mechanic is sourced separately from local play.

R1 assisted helicopter comparison identified the stage-zero event at index 85. Approaching across the preceding page after a position edit improved the background, with stray tiles still visible. [Evidence and recipes](redirect/r1/review.md). No natural late-stage route inferred.
