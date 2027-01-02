# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Pass 1 — Toki, US NES

1991 Taito/TAD English title in [title](pass1/title.png). Payload CRC32 7FB74A43 matches [GameHacking's NES US listing](https://gamehacking.org/game/31190). The listing suggests Rune's level modifier $0116, VisitntX's invincibility $011F=0 and CRACKdown's boss HP $0572=0. The first is confirmed in this ROM by $F5D5 and by changed stage art and play. The other two were tried as single writes on latefight. They do not establish persistent invulnerability or a kill. No ROM codes used. No password or controller shortcut needed.

Use [scenario records](scenarios.json) and [ordered route log](pass1/play.jsonl). Start after the title settles, wait 130 frames for player choice, Select toggles two players, then Start. The first card times out or accepts A/B. A/B advances the illustrated interlude. Right, A and B gave movement, jumping and projectiles. The later routes show different terrain including a flooded room and ice. Stage 6 Golden Palace has a late wizard encounter. A/B and Down control the continue prompt. The ending shows the rescued couple then a closing text screen. No independent credits confirmed. Natural confirmation ends in the first stage and two-player start. All shortcuts are explicitly artificial.

Bank 15 $F71F/$F75C transfer per-player records to and from $0114..1C. In the active game loop with $19=0, $18=1 advances, $18=80 takes the loss path. $0116 is zero-based, $0117 checkpoint. Bank 14 $DE71 uses stage descriptor word 3 to index screen pairs, bank 13 $B61A reads spawn triplets. Comparing the starts of following data gives checkpoint counts 14/8/16/12/12/6. The loss path preserves both fields while advancing resets checkpoint. $0114=0 forces continue handling on loss. $18=1 at stage index 5 enters ending, and again in the reunion advances to the text. Restore more before each alternative. These are reproducible shortcuts, not evidence of completing a normal playthrough.

## Release identification for the public description

[NesCartDB](https://nescartdb.com/profile/view/1924/toki) lists Toki, NES-5J-USA, December 1991 and combined checksum 7FB74A43, matching the headerless payload. [Games Database](https://www.gamesdatabase.org/game/nintendo-nes/toki) describes the platform gameplay and fireball upgrade. The route above confirms projectile play. The specific upgrade is sourced externally.
