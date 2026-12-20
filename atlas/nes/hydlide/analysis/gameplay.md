# Gameplay research

No research performed yet. Follow workflow.md's Game familiarization section. Record source URLs, version uncertainty, actionable routes and local confirmation separately.

## Hydlide, USA NES, pass 001

PRG/CHR CRCs 47F77A4C/C1F950C6 matched by coordinator against https://nescartdb.com/profile/view/2940/hydlide . Local signature $8560 and 1989 FCI title agree. No further release attribution. https://shrines.rpgclassics.com/nes/hydlide/howtoplay.shtml suggests A attacks, release defends, B selects magic, A+B casts, Select opens menu, Start pauses, directional movement enters enemies. https://shrines.rpgclassics.com/nes/hydlide/walkthrough.shtml suggests burning the tree, breaking a grave to drain rivers, fighting Dragon then a teleporting dungeon boss with projectiles. Its Boralis name differs from local VARALYS. These are planning aids. Local testing in scenarios.json confirmed menu/attack, password entry, room movement, Dragon actor, fairy gate to Varalys, and victory message. Spell success, natural dungeon route, password validity, and full unpatched completion remain unverified. Replay from cold start, use saved route names to reconstruct ephemeral snapshots.

## Round 1 redirect correction

The pass-001 fairy attribution above is superseded. Varalys placement at $CAE6 directly checks jewel, ring and ruby ($60–62). The edited active route also sets $72 to one HP. Fairy flags $64–66 combine into $67 for the separate Dragon damage check with $73. Password validation indirectly links fairies to the ruby through the grave. The retained boss and castle samples omit the placement instructions. [Static evidence and scenario limits](redirect/r01-7816845fff92/findings.md).
