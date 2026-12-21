# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 001

The padded KID NIKI tag and [licensed English title](p1/choose.png) identify Kid Niki Radical Ninja, NES, 1987 Irem/Data East. Revision unconfirmed. [English NES manual](https://www.digitpress.com/library/manuals/nes/Kid%20Niki%20-%20Radical%20Ninja.pdf#page=4) predicts sword attacks, jumping, time bonus, boss scrolls, seven rounds including mountain, shrine, cliffs and Stone Wizard. This image also displays Round 8. Start during opening did not immediately launch play. Wait through title then Start on 1 Player. Also shows 2 Players and Continue. Right with B and A exercises movement and jumping, combined attacks tested, no isolated button mapping study. See scenarios.json for exact recipes. Scroll collection, timer expiration and two-player switching unconfirmed. No password needed for RAM shortcuts.

$87D7 checks bit 6 of $D0, increments $D1 and $D3 modulo eight then initializes screen. Set both to desired HUD round minus two on clean new snapshot, then set $D0=$40. $960D sets $D0 and $0359 to $80 for boss entry. Use both for full contract. $C619 in physical 16 KiB page 9 sets $B2=$80, activating $82DE then page 1 $CF2C ending. See [victory](p1/victory.png). Patches establish artificial scenarios only.

The US release and title punctuation for Kid Niki: Radical Ninja agree across [NesCartDB](https://nescartdb.com/profile/view/406/kid-niki-radical-ninja) and [GameFAQs](https://gamefaqs.gamespot.com/nes/587383-kid-niki-radical-ninja/data). Both give 1987. The [manual](https://www.world-of-nintendo.com/manuals/nes/kid_niki.shtml) describes jumping with the sword spinning and losing it during boss fights.
