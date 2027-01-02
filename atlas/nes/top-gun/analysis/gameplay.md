# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Round 1 — Top Gun (NES)

The fixed trailer, title and copyright screens identify Konami Top Gun. USA PRG0 is consistent with CRC32 4E22368D listed at [GameHacking](https://gamehacking.org/game/31202). Its $0031 lives, $0036 fuel and $004E health suggestions agree with local consumers. The suggested $03BC boss durability also matches $03AF,X with X=$0D, the display reader at page 5 $8F22 and actual initial values 2C/3C/4C in missions 2/3/4. No ROM changes used.

The [manual](https://www.digitpress.com/library/manuals/nes/Top%20Gun.pdf) and [controls](https://strategywiki.org/wiki/Top_Gun_%28NES%29/Gameplay) suggest A guns, B targeting and missiles, reversed vertical steering, Start for a limited resupply after training, A/B speed changes on approach. Local trials in [scenarios](scenarios.json) found Select toggles title $22, Start advances, Select changes weapon only during state 05/02 and Start accepts. Training takes off automatically. A and B plus steering were exercised together, so individual effects have not all been isolated. Missile inventory dropped during final target engagement. Fuel 02 plus Start reached the tanker. Left+B on carrier approach reduced speed. Manual landing success and fuel coupling were not tested to completion.

Mission index $30 selects training, blue sea, orange terrain and dark-purple/white terrain. State $18 dispatches at C012, $19 controls substeps. State 07 uses $2E for initialization, combat, scripted event, loss, refueling, landing or target encounter. See [investigation](investigation.md) for shortcut contracts. Completing mission four via a simulated landing result led to the carrier jet and pilot sequence, moving restart text and a new loop. Credits-like tile strings coexist with the restart prompt. The sampled ending showed the prompt, no verified staff roll. A separate state 09 test displayed a congratulations medal. No password route was required.

## Release identity and README

[US cartridge record](https://nescartdb.com/profile/view/556/top-gun) and [US release listing](https://gamefaqs.gamespot.com/nes/587715-top-gun/data) agree on Top Gun, Konami, November 1987. The [Konami manual](https://www.retrogames.cz/manualy/NES/Top_Gun_-_NES_-_Manual.pdf#page=9) describes the carrier approach after each combat level, including airspeed and altitude. Local approach and ending tests are distinguished above.
